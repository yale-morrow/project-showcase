import sqlite3

query = """
WITH promo(code, expires, max_uses, used) AS (
    VALUES ('WELCOME', '2030-12-31', NULL, 0),
           ('OLD', '2029-01-01', 10, 0),
           ('LIMITED', NULL, 5, 5)
)
SELECT code, CASE
    WHEN expires < ? THEN 'expired'
    WHEN used >= max_uses THEN 'exhausted'
    ELSE 'available'
END FROM promo
"""
db = sqlite3.connect(":memory:")
results = dict(db.execute(query, ("2030-04-01",)))
assert results == {"WELCOME":"available", "OLD":"expired", "LIMITED":"exhausted"}
for code, status in results.items():
    print(code, status)
