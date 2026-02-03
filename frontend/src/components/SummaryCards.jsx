import React from "react";

const SummaryCards = ({ summary }) => {
  if (!summary) return null;

  const cardStyle = {
    border: "1px solid #ccc",
    borderRadius: "8px",
    padding: "10px 20px",
    backgroundColor: "#f5f5f5",
    minWidth: "130px",
    textAlign: "center",
  };

  return (
    <div style={{ display: "flex", gap: "20px", marginBottom: "20px" }}>
      <div style={cardStyle}>Total Equipment: {summary.total_count}</div>
      <div style={cardStyle}>Avg Flowrate: {summary.avg_flowrate}</div>
      <div style={cardStyle}>Avg Pressure: {summary.avg_pressure}</div>
      <div style={cardStyle}>Avg Temperature: {summary.avg_temperature}</div>
    </div>
  );
};

export default SummaryCards;