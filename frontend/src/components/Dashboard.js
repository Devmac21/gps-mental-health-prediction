import React, { useState, useEffect } from 'react';
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { predictionAPI, gpsAPI } from '../services/api';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042'];

function Dashboard({ userId }) {
  const [mentalHealthHistory, setMentalHealthHistory] = useState([]);
  const [movementHistory, setMovementHistory] = useState([]);
  const [gpsStats, setGpsStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [latestScore, setLatestScore] = useState(null);

  useEffect(() => {
    loadDashboardData();
  }, [userId]);

  const loadDashboardData = async () => {
    setLoading(true);
    try {
      // Load mental health history
      const healthResponse = await predictionAPI.getMentalHealthHistory(userId, 30);
      setMentalHealthHistory(healthResponse.data || []);
      
      if (healthResponse.data && healthResponse.data.length > 0) {
        setLatestScore(healthResponse.data[0]);
      }

      // Load movement history
      const movementResponse = await predictionAPI.getMovementHistory(userId, 100);
      setMovementHistory(movementResponse.data || []);

      // Load GPS stats
      try {
        const statsResponse = await gpsAPI.getGPSStats(userId);
        setGpsStats(statsResponse.data);
      } catch (error) {
        console.log('No GPS stats available');
      }
    } catch (error) {
      console.error('Error loading dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  const getScoreColor = (score) => {
    if (score >= 7) return 'text-green-600';
    if (score >= 5) return 'text-yellow-600';
    return 'text-red-600';
  };

  const getScoreLabel = (score) => {
    if (score >= 7) return 'Good';
    if (score >= 5) return 'Moderate';
    return 'Needs Attention';
  };

  // Prepare movement distribution data
  const movementDistribution = movementHistory.reduce((acc, item) => {
    const type = item.movement_type || 'unknown';
    acc[type] = (acc[type] || 0) + 1;
    return acc;
  }, {});

  const movementPieData = Object.entries(movementDistribution).map(([name, value]) => ({
    name: name.charAt(0).toUpperCase() + name.slice(1),
    value
  }));

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">Mental Health Dashboard</h2>
        <p className="text-gray-600">User: {userId}</p>
      </div>

      {/* Latest Mental Health Score */}
      {latestScore && (
        <div className="bg-gradient-to-r from-primary-500 to-primary-700 shadow rounded-lg p-6 text-white">
          <h3 className="text-lg font-semibold mb-4">Latest Mental Health Assessment</h3>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="bg-white bg-opacity-20 rounded-lg p-4">
              <p className="text-sm opacity-90">Overall Score</p>
              <p className="text-3xl font-bold">{latestScore.overall_score?.toFixed(1) || 'N/A'}</p>
              <p className="text-sm">{getScoreLabel(latestScore.overall_score)}</p>
            </div>
            <div className="bg-white bg-opacity-20 rounded-lg p-4">
              <p className="text-sm opacity-90">Mood</p>
              <p className="text-3xl font-bold">{latestScore.mood_score?.toFixed(1) || 'N/A'}</p>
            </div>
            <div className="bg-white bg-opacity-20 rounded-lg p-4">
              <p className="text-sm opacity-90">Stress</p>
              <p className="text-3xl font-bold">{latestScore.stress_score?.toFixed(1) || 'N/A'}</p>
            </div>
            <div className="bg-white bg-opacity-20 rounded-lg p-4">
              <p className="text-sm opacity-90">Anxiety</p>
              <p className="text-3xl font-bold">{latestScore.anxiety_score?.toFixed(1) || 'N/A'}</p>
            </div>
          </div>
          {latestScore.behavioral_summary && (
            <div className="mt-4 bg-white bg-opacity-20 rounded-lg p-4">
              <p className="text-sm opacity-90 mb-1">Behavioral Summary</p>
              <p className="text-sm">{latestScore.behavioral_summary}</p>
            </div>
          )}
        </div>
      )}

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Mental Health Trends */}
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-semibold mb-4">Mental Health Trends (30 Days)</h3>
          {mentalHealthHistory.length > 0 ? (
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={mentalHealthHistory.reverse()}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis 
                  dataKey="date" 
                  tickFormatter={(date) => new Date(date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' })}
                />
                <YAxis domain={[0, 10]} />
                <Tooltip />
                <Legend />
                <Line type="monotone" dataKey="overall_score" stroke="#0ea5e9" name="Overall" />
                <Line type="monotone" dataKey="mood_score" stroke="#10b981" name="Mood" />
                <Line type="monotone" dataKey="stress_score" stroke="#f59e0b" name="Stress" />
              </LineChart>
            </ResponsiveContainer>
          ) : (
            <p className="text-gray-500 text-center py-12">No mental health data available</p>
          )}
        </div>

        {/* Movement Distribution */}
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-semibold mb-4">Movement Type Distribution</h3>
          {movementPieData.length > 0 ? (
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={movementPieData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                  outerRadius={80}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {movementPieData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          ) : (
            <p className="text-gray-500 text-center py-12">No movement data available</p>
          )}
        </div>
      </div>

      {/* GPS Statistics */}
      {gpsStats && (
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-semibold mb-4">GPS Activity Statistics</h3>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="border-l-4 border-primary-500 pl-4">
              <p className="text-sm text-gray-600">Total Records</p>
              <p className="text-2xl font-bold">{gpsStats.total_records || 0}</p>
            </div>
            <div className="border-l-4 border-green-500 pl-4">
              <p className="text-sm text-gray-600">Distance (km)</p>
              <p className="text-2xl font-bold">{gpsStats.total_distance_km?.toFixed(1) || 0}</p>
            </div>
            <div className="border-l-4 border-yellow-500 pl-4">
              <p className="text-sm text-gray-600">Avg Speed (m/s)</p>
              <p className="text-2xl font-bold">{gpsStats.avg_speed_mps?.toFixed(1) || 0}</p>
            </div>
            <div className="border-l-4 border-purple-500 pl-4">
              <p className="text-sm text-gray-600">Location Entropy</p>
              <p className="text-2xl font-bold">{gpsStats.location_entropy?.toFixed(2) || 0}</p>
            </div>
          </div>
        </div>
      )}

      {/* Action Buttons */}
      <div className="bg-white shadow rounded-lg p-6">
        <h3 className="text-lg font-semibold mb-4">Quick Actions</h3>
        <div className="flex flex-wrap gap-4">
          <button
            onClick={loadDashboardData}
            className="bg-primary-600 text-white px-6 py-2 rounded-lg hover:bg-primary-700 transition"
          >
            Refresh Data
          </button>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
