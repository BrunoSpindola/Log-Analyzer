import sqlite3

connection = sqlite3.connect('Log_Analyzer\logs.db')
cursor = connection.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS registro (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        level TEXT,
        ecu TEXT,
        message TEXT
    )

""")
connection.commit()
connection.close()