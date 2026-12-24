# OpsFlo AI Developer Intern Assignment

## Overview
Implementation of the OpsFlo AI Developer Intern Technical Assessment using Python and Pydantic v2.

## Selected Tasks
- Task 1: Intelligent Maintenance Agent (Agentic AI + SQLite)
- Task 5: Structured Tool Calling & Function Execution

## Technologies Used
- Python 3.10+
- Pydantic v2
- SQLite (`sqlite3`)
- `python-dotenv`

## Prerequisites
- Python 3.10+
- Git
- Optional LLM API key in `.env` (deterministic fallback runs without one)

## Installation
1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install numpy pandas python-dotenv pydantic`
4. Copy `.env.example` to `.env` and configure `LLM_API_KEY` if desired.

## How to Run
- Task 1: `python task-1-maintenance-agent/main.py "Motor wiring is damaged"`
- Task 5: `python task-5-tool-calling/main.py`

## Sample Inputs and Outputs
- Task 1: `task-1-maintenance-agent/sample_inputs/complaints.json` and `task-1-maintenance-agent/sample_outputs/sample_output.json`
- Task 5: `task-5-tool-calling/outputs/sample_output.json` and `task-5-tool-calling/logs/execution_logs.json`

## Documentation
- `documentation/architecture.md`
- `documentation/assumptions.md`
- `documentation/tradeoffs.md`
- `documentation/production_improvements.md`