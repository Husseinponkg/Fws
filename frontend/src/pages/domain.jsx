import React, { useState } from "react";

function Domain() {
  const BaseUrl = "http://localhost:8000";
  const USD_TO_TZS = 2800;
  const PROFIT_USD = 5;

  const TLD_PRICE_USD = {
    com: 14.5,
    net: 12.5,
    org: 11.5,
    biz: 13,
    info: 10.5,
    us: 10,
    tz: 15,
    co: 12,
    academy: 13.99,
    agency: 7.99,
    ai: 178,
    bargains: 13.99,
    bike: 10.49,
    boutique: 4.99,
    broker: 11.49,
    cafe: 5.99,
    capital: 8.49,
    center: 4.99,
  };

  const [checkname, setCheckname] = useState("");
  const [ext, setExt] = useState("");
  const [results, setResults] = useState([]);
  const [rawData, setRawData] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  function usdToTzs(usd) {
    return Math.round((usd + PROFIT_USD) * USD_TO_TZS).toLocaleString();
  }

  async function Handlecheck(e) {
    e.preventDefault();
    setError("");
    setLoading(true);
    setRawData(null);
    setResults([]);

    const extensions = ext
      ? ext.split(",").map((item) => item.trim()).filter(Boolean)
      : null;

    try {
      const response = await fetch(`${BaseUrl}/domain/check`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          domain: checkname.trim(),
          extensions,
        }),
      });

      const data = await response.json();
      setRawData(data);
      if (!response.ok) {
        setError(data?.detail ? JSON.stringify(data.detail) : "Request failed");
        return;
      }

      setResults(Array.isArray(data?.extensions) ? data.extensions : []);
    } catch (err) {
      setError(err.message || "Network error");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{ padding: "20px", fontFamily: "Arial, sans-serif" }}>
      <header>
        <h1 style={{ color: "#333" }}>Domain Search Results</h1>
      </header>

      <form onSubmit={Handlecheck}>
        <input
          type="text"
          placeholder="Domain name (e.g. steeuijghe)"
          value={checkname}
          onChange={(e) => setCheckname(e.target.value)}
          style={{ padding: "8px", marginRight: "8px", width: "260px" }}
        />
        <input
          type="text"
          placeholder="TLDs (e.g. com, tz, co.tz)"
          value={ext}
          onChange={(e) => setExt(e.target.value)}
          style={{ padding: "8px", marginRight: "8px", width: "260px" }}
        />
        <button type="submit" disabled={loading} style={{ padding: "8px 16px" }}>
          {loading ? "Checking..." : "Check"}
        </button>

        {error && <p style={{ color: "red" }}>{error}</p>}
      </form>

      {results.length > 0 && (
        <div style={{ marginTop: "20px" }}>
          <h2 style={{ color: "#333" }}>Results for "{checkname}"</h2>
          <table
            style={{
              width: "100%",
              borderCollapse: "collapse",
              fontSize: "14px",
            }}
          >
            <thead>
              <tr
                style={{
                  borderBottom: "2px solid #333",
                  textAlign: "left",
                }}
              >
                <th style={{ padding: "10px" }}>Domain</th>
                <th style={{ padding: "10px" }}>Status</th>
                <th style={{ padding: "10px" }}>Price (TZS)</th>
                <th style={{ padding: "10px" }}>Action</th>
              </tr>
            </thead>
            <tbody>
              {results.map((item) => {
                const fullDomain = `${checkname.trim()}.${item.extension_name}`;
                const isAvailable = item.availability === "available";
                const priceUsd = TLD_PRICE_USD[item.extension_name] ?? 11;
                const priceTzs = usdToTzs(priceUsd);
                return (
                  <tr
                    key={item.extension_name}
                    style={{
                      borderBottom: "1px solid #eee",
                      textAlign: "left",
                    }}
                  >
                    <td style={{ padding: "10px", fontWeight: "bold" }}>
                      {fullDomain}
                    </td>
                    <td style={{ padding: "10px" }}>
                      <span
                        style={{
                          color: isAvailable ? "#1e7e34" : "#c0392b",
                          fontWeight: "bold",
                        }}
                      >
                        {isAvailable ? "Available" : "Taken"}
                      </span>
                    </td>
                    <td style={{ padding: "10px" }}>
                      {isAvailable ? `TZS ${priceTzs}/year` : `TZS ${priceTzs}/year (Taken)`}
                    </td>
                    <td style={{ padding: "10px" }}>
                      {isAvailable ? (
                        <button
                          style={{
                            padding: "6px 12px",
                            background: "#007bff",
                            color: "#fff",
                            border: "none",
                            borderRadius: "4px",
                            cursor: "pointer",
                          }}
                        >
                          Register
                        </button>
                      ) : (
                        "—"
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}

      {rawData && results.length === 0 && !error && (
        <div style={{ marginTop: "20px", color: "#666" }}>
          <p>No extension results returned.</p>
          <pre style={{ background: "#f5f5f5", padding: "10px" }}>{JSON.stringify(rawData, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}

export default Domain;
