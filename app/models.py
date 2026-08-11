from datetime import datetime
from typing import Optional
from sqlmodel import Field, SQLModel

class Metric(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    sensor_id: str
    metric_type: str
    value: float
    timestamp: datetime = Field(default_factory=datetime.utcnow)