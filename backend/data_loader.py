import json
from datetime import datetime

def load_json(file_path):
    with open(file_path, "r") as f:
        return json.load(f)

def normalize_core_txn(txn):
    return {
        "transactionId": txn["cb_txn_id"],
        "referenceId": txn.get("pg_reference"),
        "sourceSystem": "core_banking",
        "customerId": txn["customer_id"],
        "accountNumber": txn["account_no"],
        "amount": float(txn["amount"]),
        "currency": txn["currency"],
        "timestamp": txn["txn_time"],
        "transactionDate": txn["txn_time"].split("T")[0],
        "status": txn["status"],
        "description": txn.get("description", "")
    }

def normalize_pg_txn(txn):
    return {
        "transactionId": txn["pg_txn_id"],
        "referenceId": txn.get("core_reference"),
        "sourceSystem": "payment_gateway",
        "customerId": txn["customer_id"],
        "accountNumber": txn.get("account_no"),
        "amount": float(txn["amount"]),
        "currency": txn["currency"],
        "timestamp": txn["txn_time"],
        "transactionDate": txn["txn_time"].split("T")[0],
        "status": txn["status"],
        "description": txn.get("description", "")
    }

def load_transactions():
    core_raw = load_json("data/core_banking.json")
    pg_raw = load_json("data/payment_gateway.json")

    core_txns = [normalize_core_txn(txn) for txn in core_raw]
    pg_txns = [normalize_pg_txn(txn) for txn in pg_raw]

    return core_txns, pg_txns
