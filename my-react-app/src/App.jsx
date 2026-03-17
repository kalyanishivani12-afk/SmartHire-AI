import React from "react";

function App() {

  const openStreamlit = () => {
    window.open("http://localhost:8501", "_blank");
  };

  // Full-screen white background, black text
  const appStyle = {
    height: "100vh",
    width: "100vw",
    display: "flex",
    flexDirection: "column",
    justifyContent: "center",
    alignItems: "center",
    backgroundColor: "#ffffff", // white background
    color: "#000000",           // black text
    fontFamily: "'Roboto', sans-serif",
    textAlign: "center",
    margin: 0,
    padding: 0,
  };

  const buttonStyle = {
    padding: "15px 30px",
    fontSize: "1.2rem",
    fontWeight: "600",
    border: "none",
    borderRadius: "10px",
    backgroundColor: "#1f2937", // dark gray button
    color: "#ffffff",           // keep button text white
    cursor: "pointer",
    marginTop: "20px",
    boxShadow: "0 5px 15px rgba(0,0,0,0.2)", // subtle shadow
    transition: "all 0.3s ease",
  };

  const buttonHover = (e) => {
    e.target.style.backgroundColor = "#374151"; // slightly lighter gray
    e.target.style.transform = "translateY(-2px)";
    e.target.style.boxShadow = "0 8px 20px rgba(0,0,0,0.3)";
  };

  const buttonLeave = (e) => {
    e.target.style.backgroundColor = "#1f2937";
    e.target.style.transform = "translateY(0)";
    e.target.style.boxShadow = "0 5px 15px rgba(0,0,0,0.2)";
  };

  return (
    <div style={appStyle}>
      <h1>SMART HIRE</h1>
      <h2>AI-Powered Resume Screening System</h2>
      <button
        style={buttonStyle}
        onClick={openStreamlit}
        onMouseEnter={buttonHover}
        onMouseLeave={buttonLeave}
      >
        Run AI Analysis
      </button>
    </div>
  );
}
export default App;