from typing import Literal
from pydantic import BaseModel, Field

class DowntimeArgs(BaseModel):
    hours: float = Field(..., ge=0, le=10000)
    cost_per_hour: float = Field(..., ge=0)

class RepairCostArgs(BaseModel):
    parts_cost: float = Field(..., ge=0)
    labor_cost: float = Field(..., ge=0)

class SummaryArgs(BaseModel):
    report_text: str = Field(..., min_length=5)

class ToolInvocation(BaseModel):
    tool_name: Literal["calculate_downtime", "estimate_repair_cost", "generate_summary"]
    arguments: dict