import json
from pathlib import Path
from dotenv import load_dotenv
from executor import execute_tool
from llm_handler import decide_tool
from logger import append_log

def handle_query(user_query: str, override_call: tuple[str, dict] | None = None) -> dict:
    decision = decide_tool(user_query) if override_call is None else None
    tool_name = override_call[0] if override_call else (decision.tool_name if decision else None)
    args = override_call[1] if override_call else (decision.arguments if decision else {})

    if not tool_name:
        response = {"status": "no_tool_needed", "message": "No maintenance tool required for this query."}
    else:
        response = execute_tool(tool_name, args)

    log_entry = {
        "user_query": user_query,
        "selected_tool": tool_name,
        "arguments": args,
        "final_response": response,
    }
    append_log(log_entry)
    return log_entry

def main() -> None:
    load_dotenv()
    cases = [
        ("Calculate downtime for 5 hours at 2000 per hour", None),
        ("Estimate repair cost with 5000 parts and 3000 labour", None),
        ("Summarize this report: Bearing replaced. Belt tension checked. Ready.", None),
        ("Who invented the telephone?", None),
        ("Negative downtime edge case", ("calculate_downtime", {"hours": -2, "cost_per_hour": 1000})),
        ("Unknown tool edge case", ("delete_database", {})),
    ]
    outputs = [handle_query(q, ov) for q, ov in cases]
    out_path = Path(__file__).resolve().parent / "outputs" / "sample_output.json"
    out_path.write_text(json.dumps(outputs, indent=2), encoding="utf-8")
    print(json.dumps(outputs, indent=2))

if __name__ == "__main__":
    main()