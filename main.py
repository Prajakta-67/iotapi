from contextlib import asynccontextmanager
from fastapi import FastAPI
from .database import async_engine
from .models import SQLModel
from .routers import telemetry

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Runs code before the application starts and after it shuts down."""
    # Create all database tables automatically on startup
    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
    yield

app = FastAPI(title="IoT Telemetry API", lifespan=lifespan)

# Include the telemetry endpoints router
app.include_router(telemetry.router)