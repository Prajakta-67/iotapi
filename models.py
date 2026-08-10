from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field

class Metric(SQLModel, table=True):
    """Defines what a single telemetry reading looks like."""
    
    id: Optional[int] = Field(default=None, primary_key=True)
    sensor_id: str = Field(index=True)
    metric_type: str  # e.g., "temperature", "humidity"
    value: float
    timestamp: datetime = Field(default_factory=datetime.utcnow)