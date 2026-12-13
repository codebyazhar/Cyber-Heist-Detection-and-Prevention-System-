
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "database" / "cyber_heist.db"

conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON")

conn.execute("""
CREATE TABLE IF NOT EXISTS bank_accounts (
    account_id TEXT PRIMARY KEY,
    account_holder TEXT NOT NULL,
    balance REAL NOT NULL CHECK(balance >= 0)
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS bank_transfers (
    transfer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sender_account TEXT NOT NULL,
    receiver_account TEXT NOT NULL,
    amount REAL NOT NULL,
    transfer_time TEXT NOT NULL,
    status TEXT NOT NULL,
    risk_score INTEGER,
    FOREIGN KEY(sender_account) REFERENCES bank_accounts(account_id),
    FOREIGN KEY(receiver_account) REFERENCES bank_accounts(account_id)
)
""")

accounts = [
    ("BANK1001", "Azhar", 100000),
    ("BANK1002", "Habiba", 75000),
    ("BANK1003", "Ali", 50000),
    ("BANK1004", "Ahmed", 120000),
    ("BANK1005", "Sara", 90000)
]

conn.executemany("""
INSERT OR IGNORE INTO bank_accounts
(account_id, account_holder, balance)
VALUES (?, ?, ?)
""", accounts)

conn.commit()

print("FAKE BANK DATABASE READY!")

for account in conn.execute(
    "SELECT * FROM bank_accounts"
).fetchall():
    print(account)

conn.close()

