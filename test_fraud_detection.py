
import csv
from datetime import datetime
from collections import Counter

from backend.fraud_detector import detect_fraud


TRANSACTIONS_FILE = "data/transactions_4000.csv"
EXPECTED_FILE = "data/expected_results_4000.csv"


def parse_time(value):
    return datetime.strptime(value, "%m/%d/%Y %H:%M")


# Read transaction dataset
with open(TRANSACTIONS_FILE, "r", newline="", encoding="utf-8") as file:
    transactions = list(csv.DictReader(file))


# Read expected results
with open(EXPECTED_FILE, "r", newline="", encoding="utf-8") as file:
    expected_rows = list(csv.DictReader(file))

expected_data = {
    row["transaction_id"]: row
    for row in expected_rows
}


# Sort transactions chronologically
transactions.sort(key=lambda row: parse_time(row["timestamp"]))

previous_by_account = {}

total_matches = 0
mismatches = []
actual_decisions = Counter()
actual_risk_levels = Counter()

# Test every transaction
for transaction in transactions:

    account_id = transaction["account_id"]

    previous_transaction = previous_by_account.get(account_id)

    actual = detect_fraud(transaction, previous_transaction)

    previous_by_account[account_id] = transaction

    transaction_id = transaction["transaction_id"]
    expected = expected_data.get(transaction_id)

    if expected is None:
        mismatches.append((transaction_id, "Missing expected result"))
        continue

    actual_decisions[actual["final_decision"]] += 1
    actual_risk_levels[actual["risk_level"]] += 1

    # Compare all detection outputs
    if (
        str(actual["risk_score"]) == str(expected["risk_score"])
        and actual["risk_level"] == expected["risk_level"]
        and actual["detection_reasons"] == expected["detection_reasons"]
        and actual["final_decision"] == expected["final_decision"]
    ):
        total_matches += 1
    else:
        mismatches.append({
            "transaction_id": transaction_id,
            "actual": actual,
            "expected": expected
        })


# Analyze mismatch patterns
mismatch_patterns = Counter()
decision_mismatches = []

for item in mismatches:
    if not isinstance(item, dict):
        continue

    expected = item["expected"]
    actual = item["actual"]

    pattern = (
        expected["detection_reasons"] or "No Expected Reason",
        actual["detection_reasons"] or "No Actual Reason",
        str(expected["risk_score"]),
        str(actual["risk_score"])
    )

    mismatch_patterns[pattern] += 1

    if expected["final_decision"] != actual["final_decision"]:
        decision_mismatches.append(item)


print("\nMISMATCH BREAKDOWN")
print("Different decisions:", len(decision_mismatches))

for pattern, count in mismatch_patterns.most_common(20):
    print(
        f"Count: {count} | "
        f"Expected: {pattern[0]} ({pattern[2]}) | "
        f"Actual: {pattern[1]} ({pattern[3]})"
    )

# Display testing results
print("\n" + "=" * 55)
print("CYBER HEIST - FRAUD DETECTION TEST")
print("=" * 55)

print("Total Transactions:", len(transactions))
print("Expected Results:", len(expected_rows))
print("Correct Matches:", total_matches)
print("Mismatches:", len(mismatches))

print("\nACTUAL DECISION DISTRIBUTION")
print(actual_decisions)

print("\nACTUAL RISK LEVEL DISTRIBUTION")
print(actual_risk_levels)

if mismatches:
    print("\nFIRST 10 MISMATCHES:")

    for item in mismatches[:10]:
        print(item)
else:
    print("\nALL TESTS PASSED!")

print("=" * 55)
