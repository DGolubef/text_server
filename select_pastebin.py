import sqlite3

def select_data(input_code):

    conn = sqlite3.connect("data_base/data_base.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM pastebin_tbl WHERE link=?", (input_code,))

    pastebin = cursor.fetchall()
    conn.close()

    print(pastebin[0][1])

    return pastebin[0][1]