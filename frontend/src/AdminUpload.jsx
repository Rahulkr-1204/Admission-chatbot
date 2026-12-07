
import { useState } from "react";

function AdminUpload() {
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState("");
  const [loading, setLoading] = useState(false);

  const handleUpload = async () => {
    if (!file) {
      setStatus("Please select a document first.");
      return;
    }

    setLoading(true);
    setStatus("");

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch("http://127.0.0.1:5000/api/upload", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      if (response.ok) {
        setStatus(data.message);
        setFile(null);
      } else {
        setStatus(data.error || "Upload failed.");
      }
    } catch (error) {
      setStatus("Unable to connect to the backend.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="admin-upload">
      <h2>Upload Admission Documents</h2>

      <p>Upload PDF, DOCX, or TXT files to update Niaa's knowledge base.</p>

      <input
        type="file"
        accept=".pdf,.docx,.txt"
        onChange={(e) => {
          setFile(e.target.files[0] || null);
          setStatus("");
        }}
      />

      {file && <p>Selected file: {file.name}</p>}

      <button onClick={handleUpload} disabled={loading}>
        {loading ? "Processing..." : "Upload Document"}
      </button>

      {status && <p>{status}</p>}
    </div>
  );
}

export default AdminUpload;
