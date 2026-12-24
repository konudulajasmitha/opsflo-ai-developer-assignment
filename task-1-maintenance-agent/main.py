import json
import sys
from pathlib import Path
from dotenv import load_dotenv
from classifier import classify_complaint
from database import insert_complaint

def process_complaint(complaint: str) -> dict:
    cleaned = complaint.strip()
    if not cleaned:
        raise ValueError("Complaint cannot be empty.")

    record = classify_complaint(cleaned)
    row_id = insert_complaint(record)
    payload = {"id": row_id, **record.model_dump()}

    out_path = Path(__file__).resolve().parent / "outputs" / "sample_output.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload

def run_cli() -> None:
    load_dotenv()
    complaint = " ".join(sys.argv[1:]).strip() if len(sys.argv) > 1 else input("Enter maintenance complaint: ").strip()
    payload = process_complaint(complaint)
    print(json.dumps(payload, indent=2))

if __name__ == "__main__":
    run_cli()
