from datetime import datetime, timezone
from typing import Literal
from pydantic import BaseModel, Field

Category = Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
Priority = Literal["Low", "Medium", "High"]

class ComplaintRecord(BaseModel):
    complaint: str = Field(..., min_length=3)
    category: Category
    priority: Priority
    reason: str = Field(..., min_length=3)
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
