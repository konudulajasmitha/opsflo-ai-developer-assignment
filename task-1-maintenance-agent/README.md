# Task 1 - Intelligent Maintenance Agent

Classifies natural-language maintenance complaints into `Electrical`, `Mechanical`, `Sensor`, or `Unknown`, assigns priority (`Low`, `Medium`, `High`), validates with Pydantic, outputs JSON, and stores records in `database/maintenance.db` (`maintenance_complaints`).

## Run
`python task-1-maintenance-agent/main.py "Conveyor belt is making noise"`