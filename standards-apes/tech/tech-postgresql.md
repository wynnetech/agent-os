# Tech Standard: PostgreSQL

How to design and manage PostgreSQL databases in APES projects.

## Overview

All APES projects use **PostgreSQL 15+** for data storage with **schema separation** between webapp and data services.

## Schema Separation

### Two Schemas Per Database

```sql
-- public schema: Webapp application data (managed by ORM migrations)
CREATE SCHEMA IF NOT EXISTS public;

-- data schema: Analytics/timeseries data (managed by data service migrations)
CREATE SCHEMA IF NOT EXISTS data;
```

### Why Schema Separation?

- **Independent migrations**: Webapp and data teams manage their own schemas
- **Clear ownership**: `public` = webapp, `data` = data services
- **Performance isolation**: Different indexing/partitioning strategies
- **Security**: Grant permissions per schema

## Connection Strings

### Webapp (ORM Access)

```
DATABASE_URL=postgresql://webapp_user:password@db-host:5432/product_db?schema=public
```

### Data Services (SQLAlchemy Core)

```
DATABASE_URL=postgresql+asyncpg://data_user:password@db-host:5432/product_db
```

Data services specify schema in table definitions:

```python
metadata = MetaData(schema="data")
```

## Table Design

### Webapp Tables (`public` schema)

Application entities, CRUD operations:

```sql
CREATE TABLE public.users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE public.user_preferences (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES public.users(id) ON DELETE CASCADE,
    preference_key VARCHAR(100) NOT NULL,
    preference_value TEXT,
    updated_at TIMESTAMP DEFAULT NOW(),
    UNIQUE(user_id, preference_key)
);

CREATE INDEX idx_user_preferences_user_id ON public.user_preferences(user_id);
```

### Data Tables (`data` schema)

Timeseries, analytics, large datasets:

```sql
CREATE TABLE data.timeseries (
    id BIGSERIAL PRIMARY KEY,
    timestamp TIMESTAMP NOT NULL,
    value DOUBLE PRECISION NOT NULL,
    region VARCHAR(50) NOT NULL,
    metric_type VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Composite index for common query pattern
CREATE INDEX idx_timeseries_region_timestamp
ON data.timeseries(region, timestamp);

-- Partial index for recent data queries
CREATE INDEX idx_timeseries_recent
ON data.timeseries(timestamp)
WHERE timestamp > NOW() - INTERVAL '30 days';
```

### Partitioning (Large Tables)

Partition timeseries tables by time range:

```sql
CREATE TABLE data.timeseries (
    id BIGSERIAL,
    timestamp TIMESTAMP NOT NULL,
    value DOUBLE PRECISION NOT NULL,
    region VARCHAR(50) NOT NULL,
    PRIMARY KEY (id, timestamp)
) PARTITION BY RANGE (timestamp);

-- Create monthly partitions
CREATE TABLE data.timeseries_2024_01 PARTITION OF data.timeseries
FOR VALUES FROM ('2024-01-01') TO ('2024-02-01');

CREATE TABLE data.timeseries_2024_02 PARTITION OF data.timeseries
FOR VALUES FROM ('2024-02-01') TO ('2024-03-01');

-- Automate partition creation with cron job or pg_partman
```

## Migrations

### Webapp Migrations (Prisma for React Router)

```bash
# Create migration
cd {product}-webapp
npx prisma migrate dev --name add_user_preferences

# Apply to production
npx prisma migrate deploy
```

### Data Service Migrations (Alembic)

```bash
# Create migration
cd {product}-data
alembic revision --autogenerate -m "add timeseries table"

# Apply to production
alembic upgrade head
```

Keep migrations separate per schema.

## Indexes

### When to Index

- Primary keys (automatic)
- Foreign keys
- Columns in WHERE clauses
- Columns in ORDER BY
- Columns in JOIN conditions

### Index Types

```sql
-- B-tree (default, most common)
CREATE INDEX idx_users_email ON public.users(email);

-- Composite index (multi-column queries)
CREATE INDEX idx_timeseries_region_timestamp ON data.timeseries(region, timestamp);

-- Partial index (filtered subset)
CREATE INDEX idx_active_users ON public.users(email) WHERE active = true;

-- BRIN (block range index, for timeseries)
CREATE INDEX idx_timeseries_timestamp_brin ON data.timeseries USING BRIN (timestamp);

-- GiST (for geometric/full-text search)
CREATE INDEX idx_locations_geom ON data.locations USING GiST (geom);
```

## Performance

### Query Optimization

```sql
-- Use EXPLAIN ANALYZE to see query plan
EXPLAIN ANALYZE
SELECT * FROM data.timeseries
WHERE region = 'CISO' AND timestamp > '2024-01-01'
ORDER BY timestamp;

-- Look for:
-- - Index scans (good) vs seq scans (bad for large tables)
-- - Execution time
-- - Rows processed
```

### Connection Pooling

Use connection pooler (pgBouncer) for production:

```
DATABASE_URL=postgresql://user:pass@pgbouncer-host:6432/product_db
```

Configure in infrastructure (see `standards-apes/tech/tech-02-aws.md`).

### Vacuum and Analyze

PostgreSQL maintenance:

```sql
-- Manual vacuum (reclaim storage)
VACUUM ANALYZE data.timeseries;

-- Autovacuum runs automatically, configure thresholds:
ALTER TABLE data.timeseries SET (autovacuum_vacuum_scale_factor = 0.05);
```

## Security

### User Roles

```sql
-- Create webapp user (public schema access)
CREATE USER webapp_user WITH PASSWORD 'secure_password';
GRANT CONNECT ON DATABASE product_db TO webapp_user;
GRANT USAGE ON SCHEMA public TO webapp_user;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO webapp_user;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO webapp_user;

-- Create data service user (data schema access)
CREATE USER data_user WITH PASSWORD 'secure_password';
GRANT CONNECT ON DATABASE product_db TO data_user;
GRANT USAGE ON SCHEMA data TO data_user;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA data TO data_user;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA data TO data_user;
```

### SSL Connections

Always use SSL in production:

```
DATABASE_URL=postgresql://user:pass@host:5432/db?sslmode=require
```

## Backups

### Automated Backups (AWS RDS)

Configured in Terraform (see `standards-apes/tech/tech-02-aws.md`):

```hcl
resource "aws_db_instance" "postgres" {
  backup_retention_period = 7  # Days
  backup_window          = "03:00-04:00"
  maintenance_window     = "Mon:04:00-Mon:05:00"
}
```

### Manual Backup

```bash
# Dump database
pg_dump -h db-host -U postgres -d product_db -F c -f backup.dump

# Restore database
pg_restore -h db-host -U postgres -d product_db backup.dump
```

## Monitoring

### Key Metrics

- Active connections
- Query performance (slow queries > 1s)
- Cache hit ratio (should be > 99%)
- Disk usage
- Replication lag (if using read replicas)

Configure CloudWatch alarms in infrastructure.

## Local Development

### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'
services:
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: product_db
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql

volumes:
  postgres_data:
```

```sql
-- init.sql
CREATE SCHEMA IF NOT EXISTS data;
```

```bash
docker-compose up -d
```

## References

- PostgreSQL docs: https://www.postgresql.org/docs/15/
- Schema design: https://www.postgresql.org/docs/15/ddl-schemas.html
- Partitioning: https://www.postgresql.org/docs/15/ddl-partitioning.html
- Performance tuning: https://wiki.postgresql.org/wiki/Performance_Optimization
