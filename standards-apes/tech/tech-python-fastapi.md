# Tech Standard: Python FastAPI

How to structure and build FastAPI services in APES data modules.

## Overview

All data services use **Python 3.11+** with **FastAPI** for:
- RESTful APIs
- Data retrieval services
- Analytics/computation services
- Internal microservice communication

## Project Structure

```
{product}-data/
├── src/
│   ├── retrieval/          # Data ingestion service
│   │   ├── main.py
│   │   ├── models.py
│   │   └── routes.py
│   ├── computation/        # Analytics service
│   │   ├── main.py
│   │   ├── analytics.py
│   │   └── routes.py
│   ├── api/                # Public API service
│   │   ├── main.py
│   │   ├── routes/
│   │   │   ├── data.py
│   │   │   └── analytics.py
│   │   └── dependencies.py
│   └── shared/             # Shared utilities
│       ├── database.py
│       ├── models.py
│       └── config.py
├── requirements.txt
├── Dockerfile
└── README.md
```

## Application Structure

### Main App (`src/api/main.py`)

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import uvicorn

from .routes import data, analytics
from ..shared.database import init_db, close_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    yield
    # Shutdown
    await close_db()

app = FastAPI(
    title="{Product} Data API",
    description="Data retrieval and analytics API",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://{product}.example.com"],  # Configure per environment
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(data.router, prefix="/api/v1/data", tags=["data"])
app.include_router(analytics.router, prefix="/api/v1/analytics", tags=["analytics"])

# Health check
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### Route Handlers (`src/api/routes/data.py`)

```python
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from datetime import datetime

from ...shared.database import get_db_session
from ...shared.models import DataPoint, DataResponse

router = APIRouter()

@router.get("/timeseries", response_model=DataResponse)
async def get_timeseries(
    start_date: datetime = Query(..., description="Start date (ISO 8601)"),
    end_date: datetime = Query(..., description="End date (ISO 8601)"),
    region: Optional[str] = Query(None, description="Filter by region"),
    db = Depends(get_db_session)
):
    """
    Retrieve timeseries data for the specified date range.

    - **start_date**: Start of date range (inclusive)
    - **end_date**: End of date range (inclusive)
    - **region**: Optional region filter
    """
    try:
        # Query data using SQLAlchemy Core
        from sqlalchemy import select, and_
        from ...shared.models import timeseries_table

        query = select(timeseries_table).where(
            and_(
                timeseries_table.c.timestamp >= start_date,
                timeseries_table.c.timestamp <= end_date
            )
        )

        if region:
            query = query.where(timeseries_table.c.region == region)

        result = await db.execute(query)
        rows = result.fetchall()

        data_points = [
            DataPoint(
                timestamp=row.timestamp,
                value=row.value,
                region=row.region
            )
            for row in rows
        ]

        return DataResponse(
            data=data_points,
            count=len(data_points),
            start_date=start_date,
            end_date=end_date
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

### Pydantic Models (`src/shared/models.py`)

```python
from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional

class DataPoint(BaseModel):
    """Single data point in timeseries."""
    timestamp: datetime
    value: float
    region: str

    class Config:
        from_attributes = True  # Pydantic v2

class DataResponse(BaseModel):
    """Response containing timeseries data."""
    data: List[DataPoint]
    count: int
    start_date: datetime
    end_date: datetime

class AnalyticsRequest(BaseModel):
    """Request for analytics computation."""
    metric: str = Field(..., description="Metric to compute (mean, sum, etc.)")
    start_date: datetime
    end_date: datetime
    region: Optional[str] = None
```

## Database Integration

### SQLAlchemy Core (Not ORM)

Use SQLAlchemy Core for data services (ORM in webapp only):

```python
# src/shared/database.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy import MetaData, Table, Column, Integer, Float, DateTime, String
import os

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_async_engine(DATABASE_URL, echo=True)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

metadata = MetaData(schema="data")  # Schema separation

# Define tables using Core
timeseries_table = Table(
    "timeseries",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("timestamp", DateTime, nullable=False),
    Column("value", Float, nullable=False),
    Column("region", String(50), nullable=False),
)

async def init_db():
    """Initialize database connection pool."""
    async with engine.begin() as conn:
        # Create tables if needed (migrations handled separately)
        # await conn.run_sync(metadata.create_all)
        pass

async def close_db():
    """Close database connections."""
    await engine.dispose()

async def get_db_session() -> AsyncSession:
    """Dependency for route handlers."""
    async with async_session_maker() as session:
        yield session
```

See: `standards-apes/tech/tech-sqlalchemy-core.md` and `standards-apes/tech/tech-postgresql.md`

## Dependencies

### requirements.txt

```txt
# FastAPI and server
fastapi==0.109.0
uvicorn[standard]==0.27.0
pydantic==2.5.0
pydantic-settings==2.1.0

# Database
sqlalchemy[asyncio]==2.0.25
asyncpg==0.29.0  # PostgreSQL async driver

# HTTP client (for external APIs)
httpx==0.26.0

# Data processing
pandas==2.1.4
numpy==1.26.3

# Testing
pytest==7.4.3
pytest-asyncio==0.23.3
httpx==0.26.0  # For TestClient
```

## Configuration

### Environment Variables

```python
# src/shared/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    environment: str = "development"
    log_level: str = "INFO"

    # External API credentials
    external_api_key: str | None = None

    class Config:
        env_file = ".env"

settings = Settings()
```

### Loading Secrets

Use AWS Secrets Manager in production (see `standards-apes/security/secrets-management.md`):

```python
import boto3
import json

def load_secret(secret_name: str) -> dict:
    """Load secret from AWS Secrets Manager."""
    client = boto3.client('secretsmanager', region_name='us-east-1')
    response = client.get_secret_value(SecretId=secret_name)
    return json.loads(response['SecretString'])

# In production
if settings.environment == "production":
    secrets = load_secret("{product}-prod/api-keys")
    settings.external_api_key = secrets['external_api_key']
```

## Error Handling

### Custom Exception Handlers

```python
from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle validation errors with detailed messages."""
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "detail": exc.errors(),
            "body": exc.body
        }
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Catch-all exception handler."""
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error"}
    )
```

## Testing

### Test Structure

```
{product}-data/
└── tests/
    ├── conftest.py
    ├── test_routes_data.py
    └── test_analytics.py
```

### Async Tests with TestClient

```python
# tests/test_routes_data.py
import pytest
from httpx import AsyncClient
from src.api.main import app

@pytest.mark.asyncio
async def test_get_timeseries():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get(
            "/api/v1/data/timeseries",
            params={
                "start_date": "2024-01-01T00:00:00Z",
                "end_date": "2024-01-31T23:59:59Z",
                "region": "CISO"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert "data" in data
        assert data["count"] >= 0
```

### Test Database Fixtures

```python
# tests/conftest.py
import pytest
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

@pytest.fixture
async def test_db():
    """Create test database session."""
    engine = create_async_engine("postgresql+asyncpg://user:pass@localhost/test_db")
    async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

    async with async_session_maker() as session:
        yield session

    await engine.dispose()
```

## API Documentation

FastAPI auto-generates OpenAPI docs:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI JSON**: `http://localhost:8000/openapi.json`

Customize with docstrings and Pydantic models.

## Running Locally

```bash
cd {product}-data

# Install dependencies
pip install -r requirements.txt

# Run with auto-reload
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000

# Run with custom workers (production)
uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## Deployment

See `standards-apes/tech/tech-docker.md` for containerization and `standards-apes/tech/tech-02-aws.md` for ECS deployment.

## Performance

### Async Database Queries

Always use async/await with asyncpg:

```python
# Good: async
result = await db.execute(query)

# Bad: sync (blocks event loop)
result = db.execute(query)  # Don't do this
```

### Connection Pooling

SQLAlchemy async engine handles connection pooling automatically:

```python
engine = create_async_engine(
    DATABASE_URL,
    pool_size=20,          # Max connections in pool
    max_overflow=10,       # Additional connections if pool full
    pool_pre_ping=True,    # Verify connections before use
)
```

## References

- FastAPI docs: https://fastapi.tiangolo.com/
- SQLAlchemy async: https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html
- Pydantic v2: https://docs.pydantic.dev/latest/
- Uvicorn: https://www.uvicorn.org/
