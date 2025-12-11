---
description: Python FastAPI patterns for data services and REST APIs. Use when working with FastAPI routes, Pydantic models, SQLAlchemy Core queries, async Python, or building data/analytics APIs.
---

> **When using this Skill, start your response with:** 📚 Using skill: apes-fastapi

# Python FastAPI Patterns

How to structure and build FastAPI services in APES data modules.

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

## Application Setup

### Main App Pattern
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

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
    allow_origins=["https://{product}.example.com"],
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
```

## Route Patterns

### Route Handler with Dependencies
```python
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from datetime import datetime

from ...shared.database import get_db_session
from ...shared.models import DataResponse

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
    """
    try:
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

        return DataResponse(data=rows, count=len(rows))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

## Pydantic Models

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
    metric: str = Field(..., description="Metric to compute")
    start_date: datetime
    end_date: datetime
    region: Optional[str] = None
```

## Database Integration (SQLAlchemy Core)

Use SQLAlchemy Core for data services (ORM in webapp only).

### Schema Separation Pattern

APES uses separate PostgreSQL schemas to isolate concerns:
- **`public` schema** - Webapp tables (Prisma ORM)
- **`data` schema** - Data service tables (SQLAlchemy Core)

This prevents naming conflicts and makes ownership clear.

```python
# src/shared/database.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy import MetaData, Table, Column, Integer, Float, DateTime, String
import os

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_async_engine(DATABASE_URL, echo=True)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

# IMPORTANT: Always specify schema="data" for data service tables
metadata = MetaData(schema="data")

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
    pass  # Tables created via migrations

async def close_db():
    """Close database connections."""
    await engine.dispose()

async def get_db_session() -> AsyncSession:
    """Dependency for route handlers."""
    async with async_session_maker() as session:
        yield session
```

## Configuration

### Environment Variables with Pydantic Settings
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    environment: str = "development"
    log_level: str = "INFO"
    external_api_key: str | None = None

    class Config:
        env_file = ".env"

settings = Settings()
```

### AWS Secrets Manager (Production)
```python
import boto3
import json

def load_secret(secret_name: str) -> dict:
    """Load secret from AWS Secrets Manager."""
    client = boto3.client('secretsmanager', region_name='us-east-1')
    response = client.get_secret_value(SecretId=secret_name)
    return json.loads(response['SecretString'])
```

## Error Handling

```python
from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": exc.errors(), "body": exc.body}
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error"}
    )
```

## Testing

### Async Tests with TestClient
```python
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
```

### Test Database Fixtures
```python
import pytest
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

@pytest.fixture
async def test_db():
    engine = create_async_engine("postgresql+asyncpg://user:pass@localhost/test_db")
    async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

    async with async_session_maker() as session:
        yield session

    await engine.dispose()
```

## Dependencies

```txt
# FastAPI and server
fastapi==0.109.0
uvicorn[standard]==0.27.0
pydantic==2.5.0
pydantic-settings==2.1.0

# Database
sqlalchemy[asyncio]==2.0.25
asyncpg==0.29.0

# HTTP client
httpx==0.26.0

# Data processing
pandas==2.1.4
numpy==1.26.3

# Testing
pytest==7.4.3
pytest-asyncio==0.23.3
```

## Performance

### Always Use Async
```python
# Good: async
result = await db.execute(query)

# Bad: sync (blocks event loop)
result = db.execute(query)  # Don't do this
```

### Connection Pooling
```python
engine = create_async_engine(
    DATABASE_URL,
    pool_size=20,
    max_overflow=10,
    pool_pre_ping=True,
)
```

## Running Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run with auto-reload
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000

# Production with workers
uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Documentation

FastAPI auto-generates OpenAPI docs:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI JSON**: `http://localhost:8000/openapi.json`

## Related Skills

- **apes-aws** - AWS deployment patterns
- **apes-terraform** - Infrastructure patterns
