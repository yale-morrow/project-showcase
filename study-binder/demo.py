import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE notes(id INTEGER PRIMARY KEY, title TEXT, subject TEXT, content TEXT)")
db.executemany("INSERT INTO notes(title,subject,content) VALUES (?,?,?)", [
    ("Time value", "Finance", "Discount future cash flows."),
    ("Indexes", "Databases", "Speed up lookups.")])
db.execute("UPDATE notes SET content=? WHERE id=?", ("Present value = FV / (1+r)^n", 1))
for title, subject, content in db.execute("SELECT title,subject,content FROM notes ORDER BY id DESC"):
    print(f"{subject} / {title}: {content}")
