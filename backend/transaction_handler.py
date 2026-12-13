
import csv
from pathlib import Path

from backend.database import get_connection, BASE_DIR


DATA_DIR = BASE_DIR / "data"

TRANSACTIONS_FILE = DATA_DIR / "transactions_4000.csv"
RESULTS_FILE = DATA_DIR / "expected_results_4000.csv"


def import_transactions():
    connection = get_connection()

    required_columns = [
        "transaction_id",
        "account_id",
        "amount_pkr",
        "timestamp",
        "location",
        "status"
    ]

    imported = 0

    try:
        if not TRANSACTIONS_FILE.exists():
            raise FileNotFoundError(TRANSACTIONS_FILE)

        with open(TRANSACTIONS_FILE, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != required_columns:
                raise ValueError(
                    f"Unexpected transaction CSV headers: {reader.fieldnames}"
                )

            for row in reader:
                status = row["status"].strip().upper()
                amount = float(row["amount_pkr"])

                if not row["transaction_id"].strip():
                    raise ValueError("Empty transaction_id found")

                if amount < 0:
                    raise ValueError("Negative transaction amount found")

                if status not in ("VALID", "SUSPICIOUS"):
                    raise ValueError(f"Invalid status: {status}")

                cursor = connection.execute("""
                    INSERT OR IGNORE INTO transactions
                    (transaction_id, account_id, amount_pkr,
                     timestamp, location, status)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    row["transaction_id"].strip(),
                    row["account_id"].strip(),
                    amount,
                    row["timestamp"].strip(),
                    row["location"].strip(),
                    status
                ))

                imported += cursor.rowcount

        connection.commit()
        print(f"Transactions imported: {imported}")

    except Exception as error:
        connection.rollback()
        print(f"Transaction import failed: {error}")

    finally:
        connection.close()


def import_expected_results():
    connection = get_connection()

    required_columns = [
        "transaction_id",
        "detection_reasons",
        "risk_score",
        "risk_level",
        "final_decision"
    ]

    imported = 0

    try:
        if not RESULTS_FILE.exists():
            raise FileNotFoundError(RESULTS_FILE)

        with open(RESULTS_FILE, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != required_columns:
                raise ValueError(
                    f"Unexpected results CSV headers: {reader.fieldnames}"
                )

            for row in reader:
                risk_score = float(row["risk_score"])

                if not 0 <= risk_score <= 100:
                    raise ValueError("Risk score must be between 0 and 100")

                cursor = connection.execute("""
                    INSERT OR IGNORE INTO expected_results
                    (transaction_id, detection_reasons, risk_score,
                     risk_level, final_decision)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    row["transaction_id"].strip(),
                    row["detection_reasons"].strip(),
                    risk_score,
                    row["risk_level"].strip(),
                    row["final_decision"].strip()
                ))

                imported += cursor.rowcount

        connection.commit()
        print(f"Expected results imported: {imported}")

    except Exception as error:
        connection.rollback()
        print(f"Expected results import failed: {error}")

    finally:
        connection.close()


def import_all_data():
    import_transactions()
    import_expected_results()


if __name__ == "__main__":
    import_all_data()
