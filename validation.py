
from datetime import datetime


REQUIRED_FIELDS = [
    "transaction_id",
    "account_id",
    "amount_pkr",
    "timestamp",
    "location",
    "status"
]

VALID_STATUSES = ["Successful", "Failed", "Pending"]


def validate_transaction(transaction):
    """Validate a single transaction record."""

    # 1. Check required fields
    for field in REQUIRED_FIELDS:

        if field not in transaction:
            return False, f"Missing field: {field}"

        value = transaction[field]

        if value is None or str(value).strip() == "":
            return False, f"{field} cannot be empty"

    # 2. Validate transaction amount
    try:
        amount = float(transaction["amount_pkr"])

        if amount <= 0:
            return False, "Transaction amount must be greater than zero"

    except (ValueError, TypeError):
        return False, "Transaction amount must be numeric"

    # 3. Validate timestamp
    try:
        datetime.strptime(
            str(transaction["timestamp"]).strip(),
            "%m/%d/%Y %H:%M"
        )
    except ValueError:
        return False, "Invalid timestamp format"

    # 4. Validate transaction status
    if str(transaction["status"]).strip() not in VALID_STATUSES:
        return False, "Invalid transaction status"

    return True, "Transaction is valid"


def validate_transactions(transactions):
    """Validate multiple transactions and detect duplicate IDs."""

    valid_transactions = []
    invalid_transactions = []
    seen_ids = set()

    for transaction in transactions:

        txn_id = str(transaction.get("transaction_id", "")).strip()

        # Duplicate transaction ID check
        if txn_id and txn_id in seen_ids:
            invalid_transactions.append(
                (transaction, "Duplicate transaction ID")
            )
            continue

        if txn_id:
            seen_ids.add(txn_id)

        is_valid, message = validate_transaction(transaction)

        if is_valid:
            valid_transactions.append(transaction)
        else:
            invalid_transactions.append((transaction, message))

    return valid_transactions, invalid_transactions
