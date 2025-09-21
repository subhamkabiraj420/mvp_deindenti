import React, { useState } from "react";
import axios from "axios";

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);

  const handleUpload = async () => {
    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await axios.post("http://localhost:5000/anonymize", formData, {
        headers: { "Content-Type": "multipart/form-data" },
        responseType: "blob",
      });
      const url = URL.createObjectURL(res.data);
      setResult(url);
    } catch (err) {
      console.error(err);
      alert("Upload failed");
    }
  };

  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gray-100 p-6">
      <h1 className="text-3xl font-bold mb-6">🕶️ VeilVision MVP</h1>
      <input
        type="file"
        accept="image/*"
        onChange={(e) => setFile(e.target.files[0])}
        className="mb-4"
      />
      <button
        onClick={handleUpload}
        className="px-4 py-2 bg-blue-600 text-white rounded-lg"
      >
        Anonymize
      </button>
      {result && (
        <div className="mt-6">
          <h2 className="mb-2 font-semibold">Result:</h2>
          <img src={result} alt="Anonymized" className="max-w-md rounded shadow" />
          <a
            href={result}
            download="anonymized.jpg"
            className="block mt-3 text-blue-700 underline"
          >
            Download
          </a>
        </div>
      )}
    </div>
  );
}

export default App;
