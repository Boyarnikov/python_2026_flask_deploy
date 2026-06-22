import os
import sqlite3

DATABASE = "guestbook.db"

with open("schema.sql", "r", encoding="utf-8") as f:
    schema = f.read()

conn = sqlite3.connect(DATABASE)
conn.executescript(schema)
conn.commit()
conn.close()