import sqlite3

def insert_data(user_text, code):
    conn = sqlite3.connect("data_base/data_base.db")
    cursor = conn.cursor()

    cursor.executemany("INSERT INTO pastebin_tbl(text, link) VALUES(?, ?)", [[user_text, code]])

    conn.commit()
    conn.close()
