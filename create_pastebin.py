import sqlite3

conn = sqlite3.connect("data_base/data_base.db")
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS pastebin_tbl(id INTEGER PRIMARY KEY, text TEXT NOT NULL, link TEXT NOT NULL)")

conn.close()