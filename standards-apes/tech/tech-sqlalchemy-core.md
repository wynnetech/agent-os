# Tech Standard: SQLAlchemy Core

How to use SQLAlchemy Core (not ORM) for data services in APES.

## Overview

**Data services use SQLAlchemy Core**, not ORM:
- Direct SQL-like queries with Python
- Better performance for analytics workloads
- Explicit control over queries
- No hidden N+1 queries

**Webapp uses ORM** (Prisma for React Router stack, ActiveRecord for Rails stack).

## Why Core, Not ORM?

### Data Services = Analytics/Computation
- Large dataset queries
- Complex aggregations
- Performance-critical operations
- Explicit query optimization

### Webapp = Application Logic
- CRUD operations
- Relationship management
- Business logic
- Developer productivity (ORM better fit)

## Database Connection

### Async Engine Setup

```python
# src/shared/database.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy import MetaData
import os

DATABASE_URL = os.getenv("DATABASE_URL")  # postgresql+asyncpg://...

engine = create_async_engine(
    DATABASE_URL,
    echo=True,                    # Log SQL (disable in production)
    pool_size=20,                 # Connection pool size
    max_overflow=10,              # Additional connections if pool full
    pool_pre_ping=True,           # Verify connections before use
)

async_session_maker = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def init_db():
    """Initialize database connection pool."""
    async with engine.begin() as conn:
        pass  # Pool initialized automatically

async def close_db():
    """Close all database connections."""
    await engine.dispose()

async def get_db_session() -> AsyncSession:
    """FastAPI dependency for database sessions."""
    async with async_session_maker() as session:
        yield session
```

## Table Definitions

### MetaData and Schema Separation

```python
# src/shared/database.py
from sqlalchemy import MetaData, Table, Column, Integer, Float, DateTime, String, Text, Index

# Schema separation (data services use 'data' schema, webapp uses 'public')
metadata = MetaData(schema="data")

# Define tables
timeseries_table = Table(
    "timeseries",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("timestamp", DateTime, nullable=False, index=True),
    Column("value", Float, nullable=False),
    Column("region", String(50), nullable=False, index=True),
    Column("metric_type", String(100), nullable=False),
    Column("created_at", DateTime, server_default="now()"),

    # Composite index for common queries
    Index("idx_timeseries_region_timestamp", "region", "timestamp"),
)

analytics_jobs_table = Table(
    "analytics_jobs",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("job_type", String(100), nullable=False),
    Column("status", String(50), nullable=False),
    Column("parameters", Text),  # JSON stored as text
    Column("result", Text),      # JSON stored as text
    Column("created_at", DateTime, server_default="now()"),
    Column("completed_at", DateTime),

    Index("idx_jobs_status", "status"),
)
```

See: `standards-apes/tech/tech-postgresql.md` for schema design patterns.

## Queries

### Select Queries

```python
from sqlalchemy import select, and_, or_, func
from ..shared.database import timeseries_table, get_db_session

async def get_timeseries_data(
    start_date,
    end_date,
    region: str | None = None,
    db: AsyncSession = Depends(get_db_session)
):
    """Retrieve timeseries data with optional region filter."""

    # Build query using SQLAlchemy Core
    query = select(timeseries_table).where(
        and_(
            timeseries_table.c.timestamp >= start_date,
            timeseries_table.c.timestamp <= end_date
        )
    )

    if region:
        query = query.where(timeseries_table.c.region == region)

    # Order results
    query = query.order_by(timeseries_table.c.timestamp.asc())

    # Execute async
    result = await db.execute(query)
    rows = result.fetchall()

    return rows
```

### Aggregation Queries

```python
async def get_regional_averages(
    start_date,
    end_date,
    db: AsyncSession
):
    """Compute average values by region."""

    query = select(
        timeseries_table.c.region,
        func.avg(timeseries_table.c.value).label("average"),
        func.count().label("data_points")
    ).where(
        and_(
            timeseries_table.c.timestamp >= start_date,
            timeseries_table.c.timestamp <= end_date
        )
    ).group_by(
        timeseries_table.c.region
    ).order_by(
        func.avg(timeseries_table.c.value).desc()
    )

    result = await db.execute(query)
    return result.fetchall()
```

### Joins

```python
from sqlalchemy import join

# Define second table
regions_table = Table(
    "regions",
    metadata,
    Column("code", String(50), primary_key=True),
    Column("name", String(200), nullable=False),
    Column("timezone", String(50)),
)

async def get_timeseries_with_region_names(db: AsyncSession):
    """Join timeseries with region metadata."""

    # Explicit join
    j = timeseries_table.join(
        regions_table,
        timeseries_table.c.region == regions_table.c.code
    )

    query = select(
        timeseries_table.c.timestamp,
        timeseries_table.c.value,
        regions_table.c.name.label("region_name"),
        regions_table.c.timezone
    ).select_from(j)

    result = await db.execute(query)
    return result.fetchall()
```

## Inserts

### Single Insert

```python
from sqlalchemy import insert

async def create_timeseries_point(
    timestamp,
    value: float,
    region: str,
    metric_type: str,
    db: AsyncSession
):
    """Insert a single timeseries data point."""

    stmt = insert(timeseries_table).values(
        timestamp=timestamp,
        value=value,
        region=region,
        metric_type=metric_type
    )

    await db.execute(stmt)
    await db.commit()
```

### Bulk Insert

```python
async def bulk_insert_timeseries(
    data_points: list[dict],
    db: AsyncSession
):
    """Insert many timeseries points efficiently."""

    # Bulk insert (much faster than loop)
    stmt = insert(timeseries_table)
    await db.execute(stmt, data_points)
    await db.commit()

# Usage
data = [
    {"timestamp": dt1, "value": 123.45, "region": "CISO", "metric_type": "demand"},
    {"timestamp": dt2, "value": 234.56, "region": "CISO", "metric_type": "demand"},
    # ... thousands more
]
await bulk_insert_timeseries(data, db)
```

## Updates

```python
from sqlalchemy import update

async def update_job_status(
    job_id: int,
    status: str,
    result: str | None = None,
    db: AsyncSession = None
):
    """Update analytics job status."""

    stmt = update(analytics_jobs_table).where(
        analytics_jobs_table.c.id == job_id
    ).values(
        status=status,
        completed_at=func.now() if status == "completed" else None
    )

    if result:
        stmt = stmt.values(result=result)

    await db.execute(stmt)
    await db.commit()
```

## Deletes

```python
from sqlalchemy import delete

async def delete_old_timeseries(
    cutoff_date,
    db: AsyncSession
):
    """Delete timeseries data older than cutoff date."""

    stmt = delete(timeseries_table).where(
        timeseries_table.c.timestamp < cutoff_date
    )

    result = await db.execute(stmt)
    await db.commit()

    return result.rowcount  # Number of rows deleted
```

## Transactions

```python
async def process_analytics_job(job_id: int, db: AsyncSession):
    """Process analytics job with transaction rollback on error."""

    try:
        # Start implicit transaction
        async with db.begin():
            # Update job status
            await db.execute(
                update(analytics_jobs_table)
                .where(analytics_jobs_table.c.id == job_id)
                .values(status="processing")
            )

            # Fetch job parameters
            result = await db.execute(
                select(analytics_jobs_table)
                .where(analytics_jobs_table.c.id == job_id)
            )
            job = result.fetchone()

            # Do analytics computation
            analytics_result = await compute_analytics(job.parameters)

            # Update with result
            await db.execute(
                update(analytics_jobs_table)
                .where(analytics_jobs_table.c.id == job_id)
                .values(status="completed", result=analytics_result, completed_at=func.now())
            )

            # Transaction commits automatically if no exception

    except Exception as e:
        # Transaction rolls back automatically on exception
        await db.execute(
            update(analytics_jobs_table)
            .where(analytics_jobs_table.c.id == job_id)
            .values(status="failed", result=str(e))
        )
        await db.commit()
        raise
```

## Raw SQL (When Needed)

For very complex queries, use raw SQL:

```python
from sqlalchemy import text

async def complex_analytics_query(db: AsyncSession):
    """Execute raw SQL for complex analytics."""

    sql = text("""
        WITH hourly_avg AS (
            SELECT
                date_trunc('hour', timestamp) as hour,
                region,
                AVG(value) as avg_value
            FROM data.timeseries
            WHERE timestamp >= :start_date
            GROUP BY 1, 2
        )
        SELECT
            region,
            percentile_cont(0.5) WITHIN GROUP (ORDER BY avg_value) as median,
            percentile_cont(0.95) WITHIN GROUP (ORDER BY avg_value) as p95
        FROM hourly_avg
        GROUP BY region
        ORDER BY median DESC
    """)

    result = await db.execute(
        sql,
        {"start_date": start_date}
    )

    return result.fetchall()
```

## Performance Tips

### Use Async Properly

```python
# Good: await database operations
result = await db.execute(query)
rows = result.fetchall()

# Bad: sync calls block event loop
result = db.execute(query)  # Don't do this in async context
```

### Batch Operations

```python
# Good: bulk insert
await db.execute(insert(table), data_points)

# Bad: loop with individual inserts
for point in data_points:
    await db.execute(insert(table).values(**point))  # Slow
```

### Use Indexes

```python
# Add indexes for frequently queried columns
Index("idx_timeseries_region_timestamp", "region", "timestamp")

# Use indexes in WHERE clauses
query = query.where(timeseries_table.c.region == region)  # Uses index
```

### Fetch Only Needed Columns

```python
# Good: select specific columns
query = select(timeseries_table.c.timestamp, timeseries_table.c.value)

# Bad: select all columns when only need a few
query = select(timeseries_table)  # Fetches all columns
```

## Testing

### Test Database Setup

```python
# tests/conftest.py
import pytest
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

@pytest.fixture
async def test_db():
    """Create test database session."""
    engine = create_async_engine("postgresql+asyncpg://user:pass@localhost/test_db")

    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(metadata.create_all)

    async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

    async with async_session_maker() as session:
        yield session

    # Drop tables
    async with engine.begin() as conn:
        await conn.run_sync(metadata.drop_all)

    await engine.dispose()
```

### Test Queries

```python
# tests/test_database.py
import pytest
from datetime import datetime
from src.shared.database import timeseries_table

@pytest.mark.asyncio
async def test_insert_and_query(test_db):
    """Test inserting and querying timeseries data."""
    from sqlalchemy import insert, select

    # Insert test data
    await test_db.execute(
        insert(timeseries_table).values(
            timestamp=datetime(2024, 1, 1, 12, 0, 0),
            value=123.45,
            region="CISO",
            metric_type="demand"
        )
    )
    await test_db.commit()

    # Query data
    result = await test_db.execute(
        select(timeseries_table).where(timeseries_table.c.region == "CISO")
    )
    rows = result.fetchall()

    assert len(rows) == 1
    assert rows[0].value == 123.45
```

## References

- SQLAlchemy Core tutorial: https://docs.sqlalchemy.org/en/20/core/
- Async SQLAlchemy: https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html
- PostgreSQL with asyncpg: https://magicstack.github.io/asyncpg/
