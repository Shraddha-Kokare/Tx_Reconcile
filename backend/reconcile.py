# reconcile.py

from candidate_selector import select_candidates

def reconcile_transactions(transactions):
    core_txns = [t for t in transactions if t["sourceSystem"] == "core_banking"]
    pg_txns = [t for t in transactions if t["sourceSystem"] == "payment_gateway"]

    results = []

    for pg in pg_txns:
        candidates = select_candidates(pg, core_txns)

        if not candidates:
            results.append({
                "pgTransactionId": pg["transactionId"],
                "status": "MISSING"
            })
            continue

        matched = False
        for cb in candidates:
            if abs(cb["amount"] - pg["amount"]) <= 0.01:
                results.append({
                    "pgTransactionId": pg["transactionId"],
                    "coreTransactionId": cb["transactionId"],
                    "status": "MATCHED",
                    "rule": "BASIC_AMOUNT_MATCH",
                    "confidence": 0.9
                })
                matched = True
                break

        if not matched:
            results.append({
                "pgTransactionId": pg["transactionId"],
                "status": "REVIEW_REQUIRED"
            })

    return results


# reconcile.py

# from candidate_selector import select_candidates

# def reconcile_transactions(transactions):
#     """
#     transactions: list of normalized transactions (both PG + CORE)
#     """

#     pg_txns = [t for t in transactions if t["sourceSystem"] == "payment_gateway"]
#     core_txns = [t for t in transactions if t["sourceSystem"] == "core_banking"]

#     results = []

#     for pg in pg_txns:
#         candidates = select_candidates(pg, core_txns)

#         # ✅ CASE 1: Exactly one match → MATCHED
#         if len(candidates) == 1:
#             cb = candidates[0]
#             results.append({
#                 "pgTransactionId": pg["transactionId"],
#                 "coreTransactionId": cb["transactionId"],
#                 "status": "MATCHED",
#                 "rule": "CANDIDATE_UNIQUE_MATCH",
#                 "confidence": 0.95
#             })

#         # ⚠️ CASE 2: Multiple candidates → REVIEW
#         elif len(candidates) > 1:
#             results.append({
#                 "pgTransactionId": pg["transactionId"],
#                 "coreTransactionId": None,
#                 "status": "REVIEW",
#                 "rule": "MULTIPLE_CANDIDATES",
#                 "confidence": 0.6,
#                 "candidateCount": len(candidates)
#             })

#         # ❌ CASE 3: No candidates → MISSING
#         else:
#             results.append({
#                 "pgTransactionId": pg["transactionId"],
#                 "coreTransactionId": None,
#                 "status": "MISSING",
#                 "rule": "NO_CANDIDATE_FOUND",
#                 "confidence": 0.0
#             })

#     return results
