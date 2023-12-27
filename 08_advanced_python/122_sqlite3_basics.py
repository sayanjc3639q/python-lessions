# Topic: SQLite3 Embedded Database

import sqlite3
conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE users (id INT, name TEXT)")
cur.execute("INSERT INTO users VALUES (?, ?)", (1, "Sayan"))
print(cur.execute("SELECT * FROM users").fetchall())
conn.close()

# Logic:
# sqlite3 is built into Python for lightweight SQL storage using parameterized queries.
