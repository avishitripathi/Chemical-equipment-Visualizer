import React, { useEffect, useState } from "react";
import API from "../api/api";
import FileUpload from "../components/FileUpload";
import SummaryCards from "../components/SummaryCards";
import DataTable from "../components/DataTable";
import Charts from "../components/Charts";

const Dashboard = () => {
  const [summary, setSummary] = useState(null);
  const [data, setData] = useState([]);
  const [distribution, setDistribution] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchData = async () => {
    try {
      const res = await API.get("summary/");
      setSummary(res.data.summary);
      setData(res.data.data);
      setDistribution(res.data.type_distribution);
      setLoading(false);
    } catch (err) {
      console.error(err);
      setError("Failed to fetch data from backend");
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  if (loading) return <p style={{ padding: "20px" }}>Loading...</p>;
  if (error) return <p style={{ padding: "20px", color: "red" }}>{error}</p>;

  return (
    <div style={{ padding: "20px" }}>
      <h1>Chemical Equipment Visualizer</h1>
      <FileUpload refresh={fetchData} />
      {summary && <SummaryCards summary={summary} />}
      {distribution && <Charts distribution={distribution} />}
      {data.length > 0 && <DataTable data={data} />}
    </div>
  );
};

export default Dashboard;