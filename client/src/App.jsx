import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [data, setData] = useState([]);

  useEffect(() => {
    fetch("http://localhost:5000/reconcile")
      .then(res => res.json())
      .then(result => {
        console.log("API RESPONSE:", result);
        setData(result.results || []);
      })
      .catch(err => console.error("Fetch error:", err));
  }, []);

  const getColor = (status) => {
    if (status === "MATCHED") return "green";
    if (status === "REVIEW") return "orange";
    return "red";
  };

  return (
    <div className="App">
      <h2>💳 Transaction Reconciliation Dashboard</h2>

      {data.length === 0 ? (
        <p>No reconciliation records found</p>
      ) : (
        <table border="1" cellPadding="10">
          <thead>
            <tr>
              <th>#</th>
              <th>PG Transaction ID</th>
              <th>Core Transaction ID</th>
              <th>Status</th>
              <th>Rule Applied</th>
              <th>Confidence</th>
            </tr>
          </thead>

          <tbody>
            {data.map((txn, index) => (
              <tr key={index}>
                <td>{index + 1}</td>
                <td>{txn.pgTransactionId}</td>
                <td>{txn.coreTransactionId || "—"}</td>
                <td style={{ color: getColor(txn.status), fontWeight: "bold" }}>
                  {txn.status}
                </td>
                <td>{txn.rule || "—"}</td>
                <td>{txn.confidence ? `${txn.confidence * 100}%` : "—"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default App;
