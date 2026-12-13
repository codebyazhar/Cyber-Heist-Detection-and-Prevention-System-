
import sqlite3
from pathlib import Path

db_path = Path(__file__).parent / "database" / "cyber_heist.db"

conn = sqlite3.connect(db_path)

columns = [
    row[1] for row in
    conn.execute("PRAGMA table_info(bank_transfers)").fetchall()
]

if "location" not in columns:
    conn.execute(
        "ALTER TABLE bank_transfers ADD COLUMN location TEXT"
    )

conn.commit()
conn.close()

print("Location column is ready!")
