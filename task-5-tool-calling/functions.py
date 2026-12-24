def calculate_downtime(hours: float, cost_per_hour: float) -> dict:
    return {"total_cost": round(hours * cost_per_hour, 2)}

def estimate_repair_cost(parts_cost: float, labor_cost: float) -> dict:
    return {"total_repair_cost": round(parts_cost + labor_cost, 2)}

def generate_summary(report_text: str) -> dict:
    sentences = [s.strip() for s in report_text.replace("\n", " ").split(".") if s.strip()]
    summary = ". ".join(sentences[:2]) + ("." if sentences else "")
    return {"summary": summary}