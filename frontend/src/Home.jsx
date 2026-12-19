import React from "react";
import { Link } from "react-router-dom";
import Footer from "./components/footer";

function Home() {
  const services = [
    {
      id: 1,
      title: "Domain Name Registration",
      description:
        "Register domains across all popular extensions, including .com and .co.tz.",
      link: "/pricing",
      cta: "View Domain Prices",
    },
    {
      id: 2,
      title: "Shared Hosting",
      description: "Fast, reliable cPanel shared hosting at affordable prices.",
      link: "/pricing",
      cta: "View Hosting Plans",
    },
  ];

  return (
    <div className="home-page">
      {/* Top Navigation & Brand */}
      <header className="header">
        <div className="brand">
          <h1>FontWandel Cloud Services</h1>
        </div>

        <nav className="navbar">
          <ul className="nav-links">
            <li>
              <Link to="/pricing">Pricing</Link>
            </li>
            <li>
              <Link to="/about">About Us</Link>
            </li>
            <li>
              <Link to="/contacts">Contact Us</Link>
            </li>
            <li>
              <Link to="/login">Login</Link>
            </li>
            <li>
              <Link to="/register">Get Started</Link>
            </li>
          </ul>
        </nav>
      </header>

      {/* Main Content */}
      <main className="main">
        {/* Hero Section */}
        <section className="hero">
          <h2>Welcome to FontWandel Cloud Services</h2>
          <p>
            FWS Cloud Services offers instant domain registration on all
            extensions and reliable cPanel shared hosting at low cost.
          </p>
          <div className="hero-actions">
            <Link to="/register">Get Started</Link>
            <Link to="/pricing">Explore Pricing</Link>
          </div>
        </section>

        {/* Services Section */}
        <section className="services">
          <h2>Our Services</h2>
          <div className="cards-container">
            {services.map((service) => (
              <article key={service.id} className="card">
                <h3>{service.title}</h3>
                <p>{service.description}</p>
                <Link to={service.link}>{service.cta}</Link>
              </article>
            ))}
          </div>
        </section>
      </main>

      {/* Page Footer */}
      <Footer />
    </div>
  );
}

export default Home;
