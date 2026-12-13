
import csv
from datetime import datetime
from collections import Counter

transactions_file = "data/transactions_4000.csv"
expected_file = "data/expected_results_4000.csv"

with open(transactions_file, "r", encoding="utf-8-sig", newline="") as f:
    transactions = list(csv.DictReader(f))

with open(expected_file, "r", encoding="utf-8-sig", newline="") as f:
    expected = list(csv.DictReader(f))

transaction_map = {
    row["transaction_id"]: row
    for row in transactions
}

suspicious_ids = {
    row["transaction_id"]
    for row in expected
    if row["final_decision"] != "Allow"
}

normal_ids = {
    row["transaction_id"]
    for row in expected
    if row["final_decision"] == "Allow"
}

accounts = {}

for row in transactions:
    account = row["account_id"]
    accounts.setdefault(account, []).append(row)

for account in accounts:
    accounts[account].sort(
        key=lambda row: datetime.strptime(
            row["timestamp"], "%m/%d/%Y %H:%M"
        )
    )

suspicious_amounts = []
normal_amounts = []
time_gaps = Counter()
location_changes = 0
previous_found = 0

for account, history in accounts.items():
    for index, row in enumerate(history):
        amount = float(row["amount_pkr"])

        if row["transaction_id"] in suspicious_ids:
            suspicious_amounts.append(amount)

            if index > 0:
                previous = history[index - 1]

                current_time = datetime.strptime(
                    row["timestamp"], "%m/%d/%Y %H:%M"
                )
                previous_time = datetime.strptime(
                    previous["timestamp"], "%m/%d/%Y %H:%M"
                )

                gap = int(
                    (current_time - previous_time).total_seconds() / 60
                )

                time_gaps[gap] += 1
                previous_found += 1

                if row["location"] != previous["location"]:
                    location_changes += 1

        elif row["transaction_id"] in normal_ids:
            normal_amounts.append(amount)

print("=" * 60)
print("FRAUD PATTERN STATISTICS")
print("=" * 60)

print("\nSUSPICIOUS TRANSACTIONS")
print("Count:", len(suspicious_amounts))
print("Minimum amount:", min(suspicious_amounts))
print("Maximum amount:", max(suspicious_amounts))

print("\nNORMAL TRANSACTIONS")
print("Count:", len(normal_amounts))
print("Minimum amount:", min(normal_amounts))
print("Maximum amount:", max(normal_amounts))

print("\nPREVIOUS TRANSACTION TIME GAPS")
print("Previous transactions found:", previous_found)
print(time_gaps)

print("\nLOCATION CHANGES")
print("Changed locations:", location_changes)

print("\nANALYSIS COMPLETED!")
