from fastapi import APIRouter, Depends, status
from sqlmodel.ext.asyncio.session import AsyncSession
from ..database import get_session
from ..models import Metric

# Group all endpoints in this file under "/api/v1/telemetry"
router = APIRouter(prefix="/api/v1/telemetry", tags=["telemetry"])

@router.post("/", status_code=status.HTTP_201_CREATED)
async def ingest_metric(
    metric: Metric, 
    session: AsyncSession = Depends(get_session)
):
    """Accepts incoming sensor data and saves it to the database."""
    session.add(metric)
    await session.commit()
    await session.refresh(metric)
    return metric