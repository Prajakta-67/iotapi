import os
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlmodel.ext.asyncio.session import AsyncSession

# Use SQLite for local development (creates a file called telemetry.db)
DATABASE_URL = "sqlite+aiosqlite:///./telemetry.db"

async_engine = create_async_engine(DATABASE_URL, echo=True)

async_session = sessionmaker(
    async_engine, class_=AsyncSession, expire_on_commit=False
)

async def get_session():
    """Dependency to provide a database session to routes."""
    async with async_session() as session:
        yield session