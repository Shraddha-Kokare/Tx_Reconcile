# models/transaction.py

from dataclasses import dataclass

@dataclass
class Transaction:
    transactionId: str
    referenceId: str | None
    sourceSystem: str
    customerId: str
    accountNumber: str | None
    amount: float
    currency: str
    timestamp: str
    status: str
    description: str = ""
