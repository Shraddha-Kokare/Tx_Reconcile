# ingest_core.py

import json

INPUT_FILE = "../data/core_banking.json"
OUTPUT_FILE = "../data/normalized_transactions.json"

def normalize_core(txn):
    return {
        "transactionId": txn["txn_id"],               # ← FIXED
        "referenceId": txn.get("reference_id"),       # ← FIXED
        "sourceSystem": "core_banking",
        "customerId": txn["customer_id"],
        "accountNumber": txn["account_no"],
        "amount": float(txn["amount"]),
        "currency": txn.get("currency", "INR"),
        "timestamp": txn["txn_time"],
        "transactionDate": txn["txn_time"].split("T")[0],
        "status": txn["status"],
        "description": txn.get("description", "")
    }

def main():
    with open(INPUT_FILE) as f:
        raw = json.load(f)

    # 🔑 THIS IS THE KEY LINE
    core_transactions = raw["transactions"]

    normalized = [normalize_core(txn) for txn in core_transactions]

    try:
        with open(OUTPUT_FILE) as f:
            existing = json.load(f)
    except FileNotFoundError:
        existing = []

    existing.extend(normalized)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(existing, f, indent=2)

    print(f"✔ Core banking data ingested: {len(normalized)} records")

if __name__ == "__main__":
    main()
