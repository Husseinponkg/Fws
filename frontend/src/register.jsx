import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import "../src/App.css";

function Register() {
  const BaseUrl = "http://localhost:8000";
  const navigate = useNavigate();

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  async function handleRegister(e) {
    e.preventDefault();
    setError("");
    setIsLoading(true);

    try {
      const response = await fetch(`${BaseUrl}/auth/reg`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          name,
          email,
          password,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        console.log("Registration failed:", data);
        setError(data.detail || "Registration failed");
        return;
      }

      console.log("Successfully registered:", data);
      navigate("/login");
    } catch (err) {
      console.error("Error in registering:", err);
      setError("Network error. Please try again.");
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <div className="Header">
      <h1>Register in FWS</h1>

      {error && <p className="sms-error">{error}</p>}

      <form onSubmit={handleRegister}>
        <label htmlFor="name">Username</label>
        <input
          type="text"
          id="name"
          name="username"
          placeholder="Peter Langford"
          value={name}
          onChange={(e) => setName(e.target.value)}
          required
        />

        <label htmlFor="email">Email</label>
        <input
          type="email"
          id="email"
          name="email"
          placeholder="email@example.com"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          required
        />

        <label htmlFor="password">Password</label>
        <input
          type="password"
          id="password"
          name="password"
          placeholder="XXXXXXXXXX"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
        />

        <button type="submit" disabled={isLoading}>
          {isLoading ? "Registering..." : "REGISTER"}
        </button>
      </form>
    </div>
  );
}

export default Register;
