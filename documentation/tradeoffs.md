# Trade-offs

- SQLite over PostgreSQL: Zero-server local setup for reproducible grading.
- Deterministic fallback plus LLM hook over LLM-only execution: Ensures offline testability and predictable schema compliance.
- Pydantic allow-list executor over dynamic `eval`/imports: Prevents arbitrary execution and surfaces field-level errors.