"""Replay a saved sequence of events after a simulated interruption."""
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE events (id INTEGER PRIMARY KEY, task TEXT, status TEXT)")

def record(task, status):
    with db:
        db.execute("INSERT INTO events(task,status) VALUES (?,?)", (task, status))
    print(task, status)

def replay():
    return dict(db.execute("SELECT task,status FROM events ORDER BY id"))

record("collect", "started")
record("collect", "done")
record("summarize", "started")
print("Worker interrupted. Rebuilding task state from events.")
for task, status in replay().items():
    if status != "done":
        record(task, "retrying")
        record(task, "done")
assert replay() == {"collect": "done", "summarize": "done"}
assert db.execute("SELECT count(*) FROM events WHERE task='collect'").fetchone()[0] == 2
