import React from "react";

const DataTable = ({ data }) => {
  if (!data || data.length === 0) return <p>No data available</p>;

  return (
    <table border="1" style={{ width: "100%", marginBottom: "20px" }}>
      <thead>
        <tr>
          <th>Equipment Name</th>
          <th>Type</th>
          <th>Flowrate</th>
          <th>Pressure</th>
          <th>Temperature</th>
        </tr>
      </thead>
      <tbody>
        {data.map((item, i) => (
          <tr key={i}>
            <td>{item.equipment_name}</td>
            <td>{item.type}</td>
            <td>{item.flowrate}</td>
            <td>{item.pressure}</td>
            <td>{item.temperature}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
};

export default DataTable;
