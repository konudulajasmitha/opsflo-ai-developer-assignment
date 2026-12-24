import json
from datetime import datetime, timezone
from pathlib import Path

LOG_PATH = Path(__file__).resolve().parent / "logs" / "execution_logs.json"

def append_log(entry: dict) -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    existing = json.loads(LOG_PATH.read_text(encoding="utf-8")) if LOG_PATH.exists() else []
    existing.append({"timestamp": datetime.now(timezone.utc).isoformat(), **entry})
    LOG_PATH.write_text(json.dumps(existing, indent=2), encoding="utf-8")