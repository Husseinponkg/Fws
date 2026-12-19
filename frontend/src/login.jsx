import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import Footer from "./components/footer";
import Dash from "./pages/dash";

function Login() {
  const BaseUrl = "http://localhost:8000";
  const navigate = useNavigate();

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  async function handleLogin(e) {
    e.preventDefault();
    setError("");
    setIsLoading(true);

    try {
      const response = await fetch(`${BaseUrl}/auth/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          email,
          password,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        console.log("Login failed:", data);
        setError(data.detail || "Login failed");
        return;
      }

      // Save JWT token if returned in JSON response
      const token = data.access_token || data.token;
      if (token) {
        localStorage.setItem("token", token);
      }

      console.log("Successfully logged in:", data);
      navigate("/dash");
    } catch (err) {
      console.error("Error in login:", err);
      setError("Network error. Please try again.");
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <>
      <div className="Header">
        <h1>Login to your FWS account</h1>

        {error && <p className="sms-error">{error}</p>}

        <form onSubmit={handleLogin}>
          <label htmlFor="email">Email</label>
          <input
            type="email"
            name="email"
            id="email"
            placeholder="name@example.com"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />

          <label htmlFor="password">Password</label>
          <input
            type="password"
            name="password"
            id="password"
            placeholder="XXXXXXX"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />

          <button type="submit" disabled={isLoading}>
            {isLoading ? "Logging in..." : "LOGIN"}
          </button>
        </form>
      </div>

      <Footer />
    </>
  );
}

export default Login;
