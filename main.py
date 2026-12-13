
import csv

from validation import validate_transactions
from backend.database import (
    init_db,
    insert_valid_transactions,
    get_transaction_counts
)


def load_transactions():
    file_path = "data/transactions_4000.csv"

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def main():
    print("=" * 50)
    print("CYBER HEIST - DATABASE INTEGRATION")
    print("=" * 50)

    # Step 1: Initialize database
    init_db()

    # Step 2: Load CSV records
    transactions = load_transactions()
    print(f"\nTotal CSV Transactions: {len(transactions)}")

    # Step 3: Validate records
    valid, invalid = validate_transactions(transactions)

    print(f"Valid Transactions: {len(valid)}")
    print(f"Invalid Transactions: {len(invalid)}")

    print("\nFIRST 10 INVALID TRANSACTIONS:")
    for transaction, reason in invalid[:10]:
        print(f"ID: {transaction.get('transaction_id')}")
        print(f"Reason: {reason}")
        print("-" * 40)
    # Step 4: Insert valid records into database
    inserted = insert_valid_transactions(valid)

    print(f"New Records Inserted: {inserted}")

    # Step 5: Verify database records
    total = get_transaction_counts()
    print(f"Total Records in Database: {total}")

    print("\nDatabase integration completed!")


if __name__ == "__main__":
    main()
