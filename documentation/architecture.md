# Architecture

## Task 1: Intelligent Maintenance Agent
User Complaint -> classifier.py -> Pydantic ComplaintRecord -> JSON Output + SQLite (`maintenance_complaints`)

## Task 5: Structured Tool Calling
User Query -> llm_handler.py -> Tool Check -> Pydantic Validation -> Function Execution / Validation Error -> logger.py