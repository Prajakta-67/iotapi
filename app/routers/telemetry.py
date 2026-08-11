from datetime import datetime
from typing import List
from fastapi import APIRouter, Depends, status
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from ..database import get_session
from ..models import Metric

router = APIRouter(prefix="/api/v1/telemetry", tags=["telemetry"])

@router.post("/", status_code=status.HTTP_201_CREATED)
async def ingest_metric(
    metric: Metric, 
    session: AsyncSession = Depends(get_session)
):
    """Accepts incoming sensor data and saves it to the database."""
    # Convert string timestamp to a real Python datetime object if needed
    if isinstance(metric.timestamp, str):
        metric.timestamp = datetime.fromisoformat(metric.timestamp)

    session.add(metric)
    await session.commit()
    await session.refresh(metric)
    return metric

@router.get("/", response_model=List[Metric])
async def read_metrics(
    limit: int = 10, 
    session: AsyncSession = Depends(get_session)
):
    """Fetches the latest telemetry readings from the database."""
    statement = select(Metric).order_by(Metric.timestamp.desc()).limit(limit)
    results = await session.exec(statement)
    return results.all()