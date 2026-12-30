from datetime import date

today = date(2030, 4, 1)
classes = {0: ["09:00 Design studio", "13:00 Statistics"], 1: ["10:00 Writing"]}
tasks = [(date(2030, 4, 4), "Sketch review", False),
         (date(2030, 4, 1), "Lab worksheet", False),
         (date(2030, 4, 2), "Reading", True)]

print(today.strftime("%A, %B %d"))
for lesson in classes.get(today.weekday(), ["No classes"]):
    print(lesson)
for due, title, done in sorted(tasks):
    if done:
        continue
    days = (due - today).days
    timing = f"{-days} days overdue" if days < 0 else ("due today" if days == 0 else f"due in {days} days")
    print(f"{title} — {timing}")
