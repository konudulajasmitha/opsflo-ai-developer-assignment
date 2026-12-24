# Assumptions

- Task 1 uses the four required categories (`Electrical`, `Mechanical`, `Sensor`, `Unknown`) and three priority levels (`Low`, `Medium`, `High`).
- SQLite is sufficient for local single-node demonstration.
- Task 5 executes only allow-listed Python functions after Pydantic validation; no arbitrary code execution is permitted.
- Deterministic fallback logic is used when `LLM_API_KEY` is unset or placeholder.