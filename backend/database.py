
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "cyber_heist.db"


def get_connection():
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def init_db():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id TEXT PRIMARY KEY,
                account_id TEXT NOT NULL,
                amount_pkr REAL NOT NULL,
                timestamp TEXT NOT NULL,
                location TEXT,
                status TEXT NOT NULL
                    CHECK(status IN ('Successful', 'Failed', 'Pending'))
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS expected_results (
                transaction_id TEXT PRIMARY KEY,
                detection_reasons TEXT,
                risk_score REAL NOT NULL,
                risk_level TEXT NOT NULL,
                final_decision TEXT NOT NULL,
                FOREIGN KEY (transaction_id)
                    REFERENCES transactions(transaction_id)
            )
        """)

        connection.commit()
        print("Database and tables initialized successfully!")

    except sqlite3.Error as error:
        connection.rollback()
        print(f"Database error: {error}")

    finally:
        connection.close()


def insert_valid_transactions(transactions):
    connection = get_connection()
    inserted_count = 0

    try:
        cursor = connection.cursor()

        for transaction in transactions:
            cursor.execute("""
                INSERT OR IGNORE INTO transactions
                (transaction_id, account_id, amount_pkr,
                 timestamp, location, status)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                transaction["transaction_id"],
                transaction["account_id"],
                float(transaction["amount_pkr"]),
                transaction["timestamp"],
                transaction["location"],
                transaction["status"]
            ))

            inserted_count += cursor.rowcount

        connection.commit()
        return inserted_count

    except sqlite3.Error as error:
        connection.rollback()
        print(f"Database insertion error: {error}")
        return 0

    finally:
        connection.close()


def get_transaction_counts():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM transactions")
        total = cursor.fetchone()[0]

        return total

    finally:
        connection.close()


if __name__ == "__main__":
    init_db()
