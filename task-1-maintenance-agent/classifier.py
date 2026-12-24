import os
from models import Category, ComplaintRecord, Priority

def _rule_fallback(complaint: str) -> tuple[Category, Priority, str]:
    text = complaint.lower()
    if any(k in text for k in ("wiring", "short", "arc", "burning smell", "electrical")):
        category: Category = "Electrical"
    elif any(k in text for k in ("belt", "bearing", "gear", "noise", "vibration", "roller")):
        category = "Mechanical"
    elif any(k in text for k in ("sensor", "reading", "calibration", "telemetry")):
        category = "Sensor"
    else:
        category = "Unknown"

    if any(k in text for k in ("stopped", "fire", "burning", "hazard", "overheating")):
        priority: Priority = "High"
    elif any(k in text for k in ("noise", "vibration", "not responding", "drift")):
        priority = "Medium"
    else:
        priority = "Low"

    return category, priority, "Classified via deterministic fallback rules."

def classify_complaint(complaint: str) -> ComplaintRecord:
    api_key = os.getenv("LLM_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        category, priority, reason = _rule_fallback(complaint)
        return ComplaintRecord(
            complaint=complaint,
            category=category,
            priority=priority,
            reason=reason,
        )

    category, priority, reason = _rule_fallback(complaint)
    return ComplaintRecord(
        complaint=complaint,
        category=category,
        priority=priority,
        reason=reason,
    )
