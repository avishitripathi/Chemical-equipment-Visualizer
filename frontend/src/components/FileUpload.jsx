import React, { useState } from "react";
import API from "../api/api";

const FileUpload = ({ refresh }) => {
  const [file, setFile] = useState(null);

  const handleChange = (e) => setFile(e.target.files[0]);

  const handleUpload = async () => {
    if (!file) return alert("Please select a CSV file first!");
    const formData = new FormData();
    formData.append("file", file);

    try {
      await API.post("upload/", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      alert("CSV uploaded successfully!");
      setFile(null);
      if (refresh) refresh();
    } catch (err) {
      console.error(err);
      alert("CSV upload failed");
    }
  };

  return (
    <div style={{ margin: "20px 0" }}>
      <input type="file" accept=".csv" onChange={handleChange} />
      <button onClick={handleUpload} style={{ marginLeft: "10px" }}>
        Upload CSV
      </button>
      {file && <p>Selected file: {file.name}</p>}
    </div>
  );
};

export default FileUpload;