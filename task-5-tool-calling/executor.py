from pydantic import ValidationError
from functions import calculate_downtime, estimate_repair_cost, generate_summary
from schemas import DowntimeArgs, RepairCostArgs, SummaryArgs

TOOL_MAP = {
    "calculate_downtime": (DowntimeArgs, lambda a: calculate_downtime(**a.model_dump())),
    "estimate_repair_cost": (RepairCostArgs, lambda a: estimate_repair_cost(**a.model_dump())),
    "generate_summary": (SummaryArgs, lambda a: generate_summary(**a.model_dump())),
}

def execute_tool(tool_name: str, arguments: dict) -> dict:
    if tool_name not in TOOL_MAP:
        return {"tool_name": tool_name, "status": "error", "error": f"Unsupported tool '{tool_name}'."}
    schema_cls, fn = TOOL_MAP[tool_name]
    try:
        validated = schema_cls.model_validate(arguments)
    except ValidationError as exc:
        return {"tool_name": tool_name, "status": "validation_error", "error": exc.errors()}
    return {"tool_name": tool_name, "status": "success", "result": fn(validated)}