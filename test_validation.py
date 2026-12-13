from validation import validate_transaction, validate_transactions


# Test cases for valid and invalid transactions
test_cases = [

    {
        "name": "Valid Transaction",
        "data": {
            "transaction_id": "TXN001",
            "account_id": "SIM-PAK-000001",
            "amount_pkr": 5000,
            "timestamp": "2026-12-11 10:30:00",
            "location": "Sargodha",
            "status": "Successful"
        },
        "expected": True
    },

    {
        "name": "Missing Transaction ID",
        "data": {
            "account_id": "SIM-PAK-000001",
            "amount_pkr": 5000,
            "timestamp": "2026-12-11T10:30:00",
            "location": "Sargodha",
            "status": "Successful"
        },
        "expected": False
    },

    {
        "name": "Missing Account ID",
        "data": {
            "transaction_id": "TXN002",
            "amount_pkr": 5000,
            "timestamp": "2026-12-11T10:30:00",
            "location": "Sargodha",
            "status": "Successful"
        },
        "expected": False
    },

    {
        "name": "Negative Amount",
        "data": {
            "transaction_id": "TXN003",
            "account_id": "SIM-PAK-000001",
            "amount_pkr": -500,
            "timestamp": "2026-12-11T10:30:00",
            "location": "Sargodha",
            "status": "Successful"
        },
        "expected": False
    },

    {
        "name": "Zero Amount",
        "data": {
            "transaction_id": "TXN004",
            "account_id": "SIM-PAK-000001",
            "amount_pkr": 0,
            "timestamp": "2026-12-11T10:30:00",
            "location": "Sargodha",
            "status": "Successful"
        },
        "expected": False
    },

    {
        "name": "Non-Numeric Amount",
        "data": {
            "transaction_id": "TXN005",
            "account_id": "SIM-PAK-000001",
            "amount_pkr": "abc",
            "timestamp": "2026-12-11T10:30:00",
            "location": "Sargodha",
            "status": "Successful"
        },
        "expected": False
    },

    {
        "name": "Missing Timestamp",
        "data": {
            "transaction_id": "TXN006",
            "account_id": "SIM-PAK-000001",
            "amount_pkr": 5000,
            "location": "Sargodha",
            "status": "Successful"
        },
        "expected": False
    },

    {
        "name": "Invalid Timestamp",
        "data": {
            "transaction_id": "TXN007",
            "account_id": "SIM-PAK-000001",
            "amount_pkr": 5000,
            "timestamp": "invalid-date",
            "location": "Sargodha",
            "status": "Successful"
        },
        "expected": False
    },

    {
        "name": "Missing Location",
        "data": {
            "transaction_id": "TXN008",
            "account_id": "SIM-PAK-000001",
            "amount_pkr": 5000,
            "timestamp": "2026-12-11T10:30:00",
            "status": "Successful"
        },
        "expected": False
    },

    {
        "name": "Invalid Status",
        "data": {
            "transaction_id": "TXN009",
            "account_id": "SIM-PAK-000001",
            "amount_pkr": 5000,
            "timestamp": "2026-12-11T10:30:00",
            "location": "Sargodha",
            "status": "Unknown"
        },
        "expected": False
    }
]


print("=" * 60)
print("CYBER HEIST - INVALID TRANSACTION TESTING")
print("=" * 60)

passed = 0
failed = 0

for test in test_cases:

    result, message = validate_transaction(test["data"])

    if result == test["expected"]:
        print(f"[PASS] {test['name']}")
        passed += 1
    else:
        print(f"[FAIL] {test['name']} | {message}")
        failed += 1

print("-" * 60)
print(f"Total Tests: {len(test_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")
print("=" * 60)

print("\n" + "=" * 60)
print("DUPLICATE TRANSACTION ID TEST")
print("=" * 60)

duplicate_test_data = [
    {
        "transaction_id": "TXN_DUP_001",
        "account_id": "SIM-PAK-000001",
        "amount_pkr": 5000,
        "timestamp": "2026-12-11T10:30:00",
        "location": "Sargodha",
        "status": "Successful"
    },
    {
        "transaction_id": "TXN_DUP_001",
        "account_id": "SIM-PAK-000002",
        "amount_pkr": 8000,
        "timestamp": "2026-12-11T11:30:00",
        "location": "Lahore",
        "status": "Successful"
    }
]

valid, invalid = validate_transactions(duplicate_test_data)

if len(valid) == 1 and len(invalid) == 1:
    print("[PASS] Duplicate Transaction ID detected")
    print("Reason:", invalid[0][1])
else:
    print("[FAIL] Duplicate Transaction ID detection failed")

print("Valid Records:", len(valid))
print("Invalid Records:", len(invalid))
