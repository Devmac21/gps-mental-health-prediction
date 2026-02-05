import React, { useState } from 'react';
import { predictionAPI, environmentalAPI } from '../services/api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

function Analytics({ userId }) {
  const [movementPrediction, setMovementPrediction] = useState(null);
  const [mentalHealthPrediction, setMentalHealthPrediction] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const runMovementPrediction = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await predictionAPI.predictMovement(userId, 24);
      setMovementPrediction(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Error running movement prediction');
    } finally {
      setLoading(false);
    }
  };

  const runMentalHealthPrediction = async () => {
    setLoading(true);
    setError(null);
    try {
      // First, fetch environmental data
      await environmentalAPI.batchFetchEnvironmentalData(userId, 100);
      
      // Then run prediction
      const response = await predictionAPI.predictMentalHealth(userId);
      setMentalHealthPrediction(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Error running mental health prediction');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">Analytics & Predictions</h2>
        <p className="text-gray-600">User: {userId}</p>
      </div>

      {/* Error Alert */}
      {error && (
        <div className="bg-red-50 border border-red-200 text-red-800 rounded-lg p-4">
          <p className="font-semibold">Error</p>
          <p className="text-sm">{error}</p>
        </div>
      )}

      {/* Action Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Movement Classification */}
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-semibold mb-4">Movement Classification</h3>
          <p className="text-gray-600 text-sm mb-4">
            Analyze GPS data to classify movement types (walking, running, driving, stationary)
          </p>
          <button
            onClick={runMovementPrediction}
            disabled={loading}
            className="w-full bg-primary-600 text-white px-6 py-3 rounded-lg hover:bg-primary-700 transition disabled:opacity-50"
          >
            {loading ? 'Running...' : 'Run Movement Prediction'}
          </button>
        </div>

        {/* Mental Health Prediction */}
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-semibold mb-4">Mental Health Prediction</h3>
          <p className="text-gray-600 text-sm mb-4">
            Predict mental health scores based on GPS patterns and environmental data
          </p>
          <button
            onClick={runMentalHealthPrediction}
            disabled={loading}
            className="w-full bg-green-600 text-white px-6 py-3 rounded-lg hover:bg-green-700 transition disabled:opacity-50"
          >
            {loading ? 'Running...' : 'Run Mental Health Prediction'}
          </button>
        </div>
      </div>

      {/* Movement Prediction Results */}
      {movementPrediction && (
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-semibold mb-4">Movement Prediction Results</h3>
          <div className="mb-4">
            <p className="text-sm text-gray-600">Predictions: {movementPrediction.predictions}</p>
            <p className="text-sm text-gray-600">Status: {movementPrediction.status}</p>
          </div>
          
          {movementPrediction.results && movementPrediction.results.length > 0 && (
            <div className="space-y-4">
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={movementPrediction.results}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="type" />
                  <YAxis />
                  <Tooltip />
                  <Legend />
                  <Bar dataKey="confidence" fill="#0ea5e9" name="Confidence" />
                  <Bar dataKey="speed_avg" fill="#10b981" name="Avg Speed (m/s)" />
                </BarChart>
              </ResponsiveContainer>
              
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {movementPrediction.results.map((result, index) => (
                  <div key={index} className="border rounded-lg p-4">
                    <div className="flex justify-between items-center mb-2">
                      <span className="text-lg font-semibold capitalize">{result.type}</span>
                      <span className={`px-2 py-1 rounded text-xs font-semibold ${
                        result.confidence > 0.8 ? 'bg-green-100 text-green-800' :
                        result.confidence > 0.6 ? 'bg-yellow-100 text-yellow-800' :
                        'bg-red-100 text-red-800'
                      }`}>
                        {(result.confidence * 100).toFixed(0)}% confident
                      </span>
                    </div>
                    <div className="text-sm text-gray-600 space-y-1">
                      <p>Avg Speed: {result.speed_avg?.toFixed(2)} m/s</p>
                      <p>Max Speed: {result.speed_max?.toFixed(2)} m/s</p>
                      <p>Distance: {result.distance?.toFixed(0)} m</p>
                      <p>Duration: {result.duration?.toFixed(0)} s</p>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}

      {/* Mental Health Prediction Results */}
      {mentalHealthPrediction && mentalHealthPrediction.prediction && (
        <div className="bg-gradient-to-r from-purple-500 to-purple-700 shadow rounded-lg p-6 text-white">
          <h3 className="text-lg font-semibold mb-4">Mental Health Prediction Results</h3>
          
          {/* Scores Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
            <div className="bg-white bg-opacity-20 rounded-lg p-4">
              <p className="text-sm opacity-90">Overall Score</p>
              <p className="text-3xl font-bold">{mentalHealthPrediction.prediction.overall_score}</p>
              <p className="text-xs mt-1">out of 10</p>
            </div>
            <div className="bg-white bg-opacity-20 rounded-lg p-4">
              <p className="text-sm opacity-90">Mood Score</p>
              <p className="text-3xl font-bold">{mentalHealthPrediction.prediction.mood_score}</p>
              <p className="text-xs mt-1">out of 10</p>
            </div>
            <div className="bg-white bg-opacity-20 rounded-lg p-4">
              <p className="text-sm opacity-90">Stress Score</p>
              <p className="text-3xl font-bold">{mentalHealthPrediction.prediction.stress_score}</p>
              <p className="text-xs mt-1">higher = more stress</p>
            </div>
            <div className="bg-white bg-opacity-20 rounded-lg p-4">
              <p className="text-sm opacity-90">Anxiety Score</p>
              <p className="text-3xl font-bold">{mentalHealthPrediction.prediction.anxiety_score}</p>
              <p className="text-xs mt-1">higher = more anxiety</p>
            </div>
          </div>

          {/* Behavioral Summary */}
          {mentalHealthPrediction.prediction.summary && (
            <div className="bg-white bg-opacity-20 rounded-lg p-4 mb-4">
              <p className="text-sm opacity-90 mb-2">Behavioral Summary</p>
              <p className="text-sm">{mentalHealthPrediction.prediction.summary}</p>
            </div>
          )}

          {/* Features */}
          <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
            <div className="bg-white bg-opacity-10 rounded-lg p-3">
              <p className="text-xs opacity-75">Movement Diversity</p>
              <p className="text-lg font-semibold">{mentalHealthPrediction.prediction.movement_diversity}</p>
            </div>
            <div className="bg-white bg-opacity-10 rounded-lg p-3">
              <p className="text-xs opacity-75">Location Entropy</p>
              <p className="text-lg font-semibold">{mentalHealthPrediction.prediction.location_entropy}</p>
            </div>
            <div className="bg-white bg-opacity-10 rounded-lg p-3">
              <p className="text-xs opacity-75">Environmental Exposure</p>
              <p className="text-lg font-semibold">{mentalHealthPrediction.prediction.environmental_exposure}</p>
            </div>
          </div>

          {/* Confidence */}
          <div className="mt-4 text-sm opacity-90">
            <p>Prediction Confidence: {(mentalHealthPrediction.prediction.confidence * 100).toFixed(0)}%</p>
          </div>
        </div>
      )}

      {/* Info Box */}
      <div className="bg-blue-50 border border-blue-200 rounded-lg p-6">
        <h3 className="text-lg font-semibold text-blue-900 mb-2">How It Works</h3>
        <div className="text-sm text-blue-800 space-y-2">
          <p>
            <strong>Movement Classification:</strong> Uses GPS speed, acceleration, and trajectory patterns
            to classify activities as walking, running, driving, or stationary.
          </p>
          <p>
            <strong>Mental Health Prediction:</strong> Analyzes daily behavioral patterns including movement
            diversity, location entropy, environmental exposure, and routine consistency to generate mental
            health scores and insights.
          </p>
          <p className="mt-4 text-xs">
            Note: These predictions are for demonstration purposes and should not be used for actual medical diagnosis.
          </p>
        </div>
      </div>
    </div>
  );
}

export default Analytics;
