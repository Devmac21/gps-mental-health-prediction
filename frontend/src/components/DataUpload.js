import React, { useState } from 'react';
import { gpsAPI } from '../services/api';

function DataUpload({ userId }) {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [uploadResult, setUploadResult] = useState(null);
  const [error, setError] = useState(null);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      if (selectedFile.type === 'text/csv' || selectedFile.name.endsWith('.csv')) {
        setFile(selectedFile);
        setError(null);
      } else {
        setError('Please select a CSV file');
        setFile(null);
      }
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a file to upload');
      return;
    }

    setUploading(true);
    setError(null);
    setUploadResult(null);

    try {
      const response = await gpsAPI.uploadGPSData(userId, file);
      setUploadResult(response.data);
      setFile(null);
      // Reset file input
      document.getElementById('file-input').value = '';
    } catch (err) {
      setError(err.response?.data?.detail || 'Error uploading file');
    } finally {
      setUploading(false);
    }
  };

  const generateSampleCSV = () => {
    const headers = 'timestamp,latitude,longitude,altitude,accuracy,speed,bearing\n';
    const now = new Date();
    let csv = headers;
    
    // Generate 100 sample points (simulating a walk around USC campus)
    const baseLat = 34.0224;
    const baseLon = -118.2851;
    
    for (let i = 0; i < 100; i++) {
      const timestamp = new Date(now.getTime() - (100 - i) * 60000).toISOString();
      const lat = baseLat + (Math.random() - 0.5) * 0.01;
      const lon = baseLon + (Math.random() - 0.5) * 0.01;
      const altitude = 50 + Math.random() * 10;
      const accuracy = 5 + Math.random() * 10;
      const speed = Math.random() * 2; // Walking speed
      const bearing = Math.random() * 360;
      
      csv += `${timestamp},${lat},${lon},${altitude},${accuracy},${speed},${bearing}\n`;
    }
    
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'sample_gps_data.csv';
    a.click();
    window.URL.revokeObjectURL(url);
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">Data Upload</h2>
        <p className="text-gray-600">User: {userId}</p>
      </div>

      {/* Upload Section */}
      <div className="bg-white shadow rounded-lg p-6">
        <h3 className="text-lg font-semibold mb-4">Upload GPS Data</h3>
        
        <div className="space-y-4">
          {/* File Input */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Select CSV File
            </label>
            <input
              id="file-input"
              type="file"
              accept=".csv"
              onChange={handleFileChange}
              className="block w-full text-sm text-gray-500
                file:mr-4 file:py-2 file:px-4
                file:rounded-lg file:border-0
                file:text-sm file:font-semibold
                file:bg-primary-50 file:text-primary-700
                hover:file:bg-primary-100
                cursor-pointer"
            />
            <p className="mt-2 text-xs text-gray-500">
              CSV file should contain columns: timestamp, latitude, longitude (required), and optionally: altitude, accuracy, speed, bearing
            </p>
          </div>

          {/* Selected File Info */}
          {file && (
            <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
              <p className="text-sm font-medium text-blue-900">Selected File</p>
              <p className="text-sm text-blue-700">{file.name}</p>
              <p className="text-xs text-blue-600">Size: {(file.size / 1024).toFixed(2)} KB</p>
            </div>
          )}

          {/* Upload Button */}
          <button
            onClick={handleUpload}
            disabled={!file || uploading}
            className="w-full bg-primary-600 text-white px-6 py-3 rounded-lg hover:bg-primary-700 transition disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {uploading ? 'Uploading...' : 'Upload GPS Data'}
          </button>
        </div>
      </div>

      {/* Error Alert */}
      {error && (
        <div className="bg-red-50 border border-red-200 rounded-lg p-4">
          <p className="text-sm font-semibold text-red-900">Error</p>
          <p className="text-sm text-red-700">{error}</p>
        </div>
      )}

      {/* Success Alert */}
      {uploadResult && (
        <div className="bg-green-50 border border-green-200 rounded-lg p-4">
          <p className="text-sm font-semibold text-green-900">Upload Successful!</p>
          <p className="text-sm text-green-700">
            {uploadResult.records_created} GPS records created for user {uploadResult.user_id}
          </p>
        </div>
      )}

      {/* Sample Data Section */}
      <div className="bg-white shadow rounded-lg p-6">
        <h3 className="text-lg font-semibold mb-4">Sample Data</h3>
        <p className="text-gray-600 text-sm mb-4">
          Don't have GPS data? Download a sample CSV file to test the system.
        </p>
        <button
          onClick={generateSampleCSV}
          className="bg-green-600 text-white px-6 py-2 rounded-lg hover:bg-green-700 transition"
        >
          Download Sample CSV
        </button>
      </div>

      {/* CSV Format Guide */}
      <div className="bg-white shadow rounded-lg p-6">
        <h3 className="text-lg font-semibold mb-4">CSV Format Guide</h3>
        <div className="bg-gray-50 rounded-lg p-4 overflow-x-auto">
          <pre className="text-xs text-gray-800">
{`timestamp,latitude,longitude,altitude,accuracy,speed,bearing
2024-01-15T10:30:00Z,34.0522,-118.2437,50.5,10.2,1.5,180.0
2024-01-15T10:31:00Z,34.0525,-118.2440,51.0,9.8,1.8,185.0
2024-01-15T10:32:00Z,34.0528,-118.2443,51.5,11.0,1.6,182.0`}
          </pre>
        </div>
        <div className="mt-4 space-y-2 text-sm text-gray-600">
          <p><strong>Required columns:</strong></p>
          <ul className="list-disc list-inside space-y-1 ml-2">
            <li><code className="bg-gray-100 px-2 py-1 rounded">timestamp</code>: ISO 8601 format (e.g., 2024-01-15T10:30:00Z)</li>
            <li><code className="bg-gray-100 px-2 py-1 rounded">latitude</code>: Decimal degrees (-90 to 90)</li>
            <li><code className="bg-gray-100 px-2 py-1 rounded">longitude</code>: Decimal degrees (-180 to 180)</li>
          </ul>
          <p className="mt-3"><strong>Optional columns:</strong></p>
          <ul className="list-disc list-inside space-y-1 ml-2">
            <li><code className="bg-gray-100 px-2 py-1 rounded">altitude</code>: Height in meters</li>
            <li><code className="bg-gray-100 px-2 py-1 rounded">accuracy</code>: GPS accuracy in meters</li>
            <li><code className="bg-gray-100 px-2 py-1 rounded">speed</code>: Speed in meters per second</li>
            <li><code className="bg-gray-100 px-2 py-1 rounded">bearing</code>: Direction in degrees (0-360)</li>
          </ul>
        </div>
      </div>
    </div>
  );
}

export default DataUpload;
