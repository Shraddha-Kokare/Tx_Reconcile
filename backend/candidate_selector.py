# candidate_selector.py

from datetime import datetime

TIME_WINDOW_SECONDS = 300  # 5 minutes

def parse_time(ts):
    if ts.endswith("Z"):
        ts = ts.replace("Z", "+00:00")
    return datetime.fromisoformat(ts)

def select_candidates(pg_txn, core_txns):
    pg_time = parse_time(pg_txn["timestamp"])

    # 🥇 Level 1: Direct reference match
    if pg_txn.get("referenceId"):
        candidates = [
            cb for cb in core_txns
            if cb["transactionId"] == pg_txn["referenceId"]
        ]
        if len(candidates) == 1:
            return candidates

    # 🥈 Level 2: Reverse reference
    candidates = [
        cb for cb in core_txns
        if cb.get("referenceId") == pg_txn["transactionId"]
    ]
    if len(candidates) == 1:
        return candidates

    # 🥉 Level 3: Context + time + amount
    narrowed = []
    for cb in core_txns:
        if cb["customerId"] != pg_txn["customerId"]:
            continue

        cb_time = parse_time(cb["timestamp"])

        if abs((cb_time - pg_time).total_seconds()) > TIME_WINDOW_SECONDS:
            continue

        if abs(cb["amount"] - pg_txn["amount"]) > 1:
            continue

        narrowed.append(cb)

    return narrowed



# candidate_selector.py

# from datetime import datetime

# TIME_WINDOW_SECONDS = 300  # 5 minutes

# def parse_time(ts):
#     return datetime.fromisoformat(ts.replace("Z", ""))

# def select_candidates(pg_txn, core_txns):
#     pg_time = parse_time(pg_txn["timestamp"])

#     # 🥇 Level 1: Direct reference match
#     if pg_txn.get("referenceId"):
#         candidates = [
#             cb for cb in core_txns
#             if cb["transactionId"] == pg_txn["referenceId"]
#         ]
#         if len(candidates) == 1:
#             return candidates

#     # 🥈 Level 2: Reverse reference
#     candidates = [
#         cb for cb in core_txns
#         if cb.get("referenceId") == pg_txn["transactionId"]
#     ]
#     if len(candidates) == 1:
#         return candidates

#     # 🥉 Level 3: Context + time + amount
#     narrowed = []
#     for cb in core_txns:
#         if cb["customerId"] != pg_txn["customerId"]:
#             continue

#         cb_time = parse_time(cb["timestamp"])

#         if abs((cb_time - pg_time).total_seconds()) > TIME_WINDOW_SECONDS:
#             continue

#         if abs(cb["amount"] - pg_txn["amount"]) > 1:
#             continue

#         narrowed.append(cb)

#     return narrowed
