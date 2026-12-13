
import sqlite3

connection = sqlite3.connect("database/cyber_heist.db")

cursor = connection.cursor()

cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
)

tables = cursor.fetchall()

print("Database Tables:")
print(tables)

connection.close()
