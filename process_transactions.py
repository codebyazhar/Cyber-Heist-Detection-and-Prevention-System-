
import csv
from datetime import datetime

from backend.database import get_connection
from backend.fraud_detector import detect_fraud


CSV_FILE = "data/transactions_4000.csv"

# Read transactions
with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
    transactions = list(csv.DictReader(file))

# Sort by date and time
transactions.sort(
    key=lambda row: datetime.strptime(
        row["timestamp"], "%m/%d/%Y %H:%M"
    )
)

conn = get_connection()
cursor = conn.cursor()

previous_by_account = {}
processed = 0
blocked = 0

for transaction in transactions:

    account_id = transaction["account_id"]
    transaction_id = transaction["transaction_id"]

    # Check whether transaction exists in database
    existing = cursor.execute(
        "SELECT transaction_id FROM transactions WHERE transaction_id = ?",
        (transaction_id,)
    ).fetchone()

    if existing is None:
        continue

    previous = previous_by_account.get(account_id)

    result = detect_fraud(transaction, previous)

    previous_by_account[account_id] = transaction

    cursor.execute("""
        INSERT OR REPLACE INTO expected_results
        (transaction_id, detection_reasons, risk_score, risk_level, final_decision)
        VALUES (?, ?, ?, ?, ?)
    """, (
        transaction_id,
        result["detection_reasons"],
        result["risk_score"],
        result["risk_level"],
        result["final_decision"]
    ))

    processed += 1

    if result["final_decision"] == "Block transaction and generate alert":
        blocked += 1

conn.commit()
conn.close()

print("\nDATABASE FRAUD PROCESSING COMPLETED")
print("Transactions Processed:", processed)
print("Blocked Transactions:", blocked)
print("Allowed Transactions:", processed - blocked)
