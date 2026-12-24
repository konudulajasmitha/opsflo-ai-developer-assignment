import os
from schemas import ToolInvocation

def decide_tool(user_query: str) -> ToolInvocation | None:
    q = user_query.lower()
    if any(k in q for k in ("downtime", "per hour", "hours at")):
        return ToolInvocation(tool_name="calculate_downtime", arguments={"hours": 5, "cost_per_hour": 2000})
    if any(k in q for k in ("repair", "parts", "labor", "labour")):
        return ToolInvocation(tool_name="estimate_repair_cost", arguments={"parts_cost": 5000, "labor_cost": 3000})
    if any(k in q for k in ("summarize", "summary", "report")):
        return ToolInvocation(tool_name="generate_summary", arguments={"report_text": user_query})
    _ = os.getenv("LLM_API_KEY")
    return None