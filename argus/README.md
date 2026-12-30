# ARGUS

Recover a task after a worker stops. This small simulation records events in SQLite, replays them and retries only unfinished work. The database lives in memory for this run. No model calls or background services are involved.

From the repository root, run `python argus/demo.py`.
