# ingest_gateway.py

import json

INPUT_FILE = "../data/payment_gateway.json"
OUTPUT_FILE = "../data/normalized_transactions.json"

def normalize_gateway(txn):
    return {
        "transactionId": txn["pg_txn_id"],                 # PG owns this ID
        "referenceId": txn.get("core_reference"),          # CBS reference if present
        "sourceSystem": "payment_gateway",
        "customerId": txn["customer_id"],
        "accountNumber": txn.get("account_no"),            # Optional in PG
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

    # 🔑 Extract transactional payload
    gateway_transactions = raw["transactions"]

    normalized = [normalize_gateway(txn) for txn in gateway_transactions]

    # Append to existing normalized file
    try:
        with open(OUTPUT_FILE) as f:
            existing = json.load(f)
    except FileNotFoundError:
        existing = []

    existing.extend(normalized)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(existing, f, indent=2)

    print(f"✔ Payment gateway data ingested: {len(normalized)} records")

if __name__ == "__main__":
    main()
