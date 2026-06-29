import React, { useState } from "react";
import axios from "axios";

export default function App() {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (!selectedFile) return;

    // Validate that it is an image file
    if (!selectedFile.type.startsWith("image/")) {
      setError("Please select a valid image file.");
      setFile(null);
      setPreview(null);
      return;
    }

    setFile(selectedFile);
    setPreview(URL.createObjectURL(selectedFile));
    setResult(null); // Reset result when a new image is loaded
    setError(null);  // Reset error
  };

  const handleUpload = async (e) => {
    if (e) e.preventDefault();
    if (!file) return;

    setLoading(true);
    setError(null);
    setResult(null);

    const formData = new FormData();
    formData.append("image", file);

    try {
      const response = await axios.post(
        "http://localhost:5000/api/colorize",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );

      if (response.data && response.data.colorizedImage) {
        setResult(response.data.colorizedImage);
      } else {
        setError("Invalid response format received from the server.");
      }
    } catch (err) {
      console.error("Colorization failed:", err);
      const errorMessage =
        err.response?.data?.message ||
        "Failed to connect to the backend server. Please verify the Flask backend is running at http://localhost:5000.";
      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setFile(null);
    setPreview(null);
    setResult(null);
    setError(null);
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <h1 className="app-title">ColorFlow</h1>
        <p className="app-subtitle">
          Transform your black & white memories into vibrant colors using AI
        </p>
      </header>

      <main className="app-content">
        <div className="card">
          <form onSubmit={handleUpload}>
            <div className="upload-section">
              <label className="file-input-label">
                <input
                  type="file"
                  accept="image/*"
                  onChange={handleFileChange}
                  style={{ display: "none" }}
                />
                <span className="upload-btn-text">
                  {file ? "Change Image" : "Choose B&W Image"}
                </span>
              </label>
              {file && <span className="file-name">{file.name}</span>}
            </div>

            {preview && (
              <div className="previews-container">
                <div className="image-box">
                  <h3>Original B&W</h3>
                  <img
                    src={preview}
                    alt="Original Black and White Preview"
                    className="image-preview"
                  />
                </div>
                {result && (
                  <div className="image-box">
                    <h3>AI Colorized</h3>
                    <img
                      src={result}
                      alt="AI Colorized Result"
                      className="image-preview colorized"
                    />
                  </div>
                )}
              </div>
            )}

            {error && <div className="error-message">{error}</div>}

            {loading && (
              <div className="loading-container">
                <div className="spinner"></div>
                <p>Colorizing image... please wait.</p>
              </div>
            )}

            <div className="actions-section">
              {file && !loading && !result && (
                <button type="submit" className="btn btn-primary">
                  Colorize Image
                </button>
              )}
              {(file || result || error) && !loading && (
                <button type="button" className="btn btn-secondary" onClick={handleReset}>
                  Reset
                </button>
              )}
            </div>
          </form>
        </div>
      </main>
    </div>
  );
}