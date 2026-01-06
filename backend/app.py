# # app.py

# import json
# from reconcile import reconcile_transactions

# NORMALIZED_FILE = "data/normalized_transactions.json"

# def main():
#     with open(NORMALIZED_FILE) as f:
#         transactions = json.load(f)

#     results = reconcile_transactions(transactions)

#     print("\n=== RECONCILIATION RESULTS ===\n")
#     for r in results:
#         print(r)

# if __name__ == "__main__":
#     main()


# app.py

# app.py

from flask import Flask, jsonify
from flask_cors import CORS
import json
from reconcile import reconcile_transactions

app = Flask(__name__)
CORS(app)  # ✅ Allow all origins (safe for dev)

@app.route("/reconcile", methods=["GET"])
def reconcile_api():
    with open("data/normalized_transactions.json") as f:
        transactions = json.load(f)

    results = reconcile_transactions(transactions)

    return jsonify({
        "results": results
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)
