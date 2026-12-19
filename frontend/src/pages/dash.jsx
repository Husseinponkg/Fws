import React from "react";
import { Link } from "react-router-dom";
import Footer from "../components/footer";

function Dash() {
  const pages = [
    {
      id: 1,
      name: "Domain Service",
      description: "Register a domain name extension",
      price: "for .com is 35000 TZS and other domains is 40000 /= each per year",
      path: "/domain",
    },
    {
      id: 2,
      name: "Shared Hosting cPanel Service",
      description:
        "Comes with a registered domain, MySQL database, Node.js, Python, and PHP support",
      price: "Starts at basic plan: 65,000 TZS per year",
      path: "/shared_hosting",
    },
  ];

  return (
    <div style={{ padding: "20px", fontFamily: "Arial, sans-serif" }}>
      <h1 style={{ color: "#333" }}>Welcome to FontWandell Web Services</h1>
      <div
        className="cards"
        style={{ display: "flex", gap: "20px", flexWrap: "wrap", marginTop: "20px" }}
      >
        {pages.map((page) => (
          <div
            key={page.id}
            className="card"
            style={{
              border: "1px solid #ccc",
              padding: "16px",
              borderRadius: "8px",
              width: "300px",
              background: "#fff",
            }}
          >
            <h2 style={{ margin: "0 0 8px 0" }}>{page.name}</h2>
            <p style={{ margin: "0 0 8px 0", color: "#666" }}>{page.description}</p>
            {page.price && (
              <p className="price" style={{ fontWeight: "bold", margin: "0 0 12px 0" }}>
                {page.price}
              </p>
            )}
            <Link to={page.path} style={{ display: "inline-block", padding: "8px 12px", background: "#007bff", color: "#fff", textDecoration: "none", borderRadius: "4px" }}>
              View {page.name}
            </Link>
          </div>
        ))}
      </div>
      <Footer />
    </div>
  );
}

export default Dash;
