# Task 5 - Structured Tool Calling & Function Execution

Routes queries to `calculate_downtime`, `estimate_repair_cost`, or `generate_summary`, enforces strict Pydantic validation before programmatic execution (no `eval`), rejects unknown tools/invalid args, and logs decisions, arguments, and responses to `logs/execution_logs.json`.

## Run
`python task-5-tool-calling/main.py`