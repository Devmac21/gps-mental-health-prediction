import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8001';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// GPS API
export const gpsAPI = {
  uploadGPSData: (userId, file) => {
    const formData = new FormData();
    formData.append('file', file);
    return api.post(`/api/gps/upload?user_id=${userId}`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },
  
  createGPSRecord: (data) => api.post('/api/gps/record', data),
  
  getUserGPSRecords: (userId, limit = 100, offset = 0) =>
    api.get(`/api/gps/records/${userId}`, { params: { limit, offset } }),
  
  getGPSStats: (userId) => api.get(`/api/gps/stats/${userId}`),
  
  deleteUserGPSData: (userId) => api.delete(`/api/gps/records/${userId}`),
};

// Environmental API
export const environmentalAPI = {
  fetchEnvironmentalData: (gpsRecordId) =>
    api.post(`/api/environmental/fetch/${gpsRecordId}`),
  
  batchFetchEnvironmentalData: (userId, limit = 100) =>
    api.post(`/api/environmental/batch-fetch/${userId}`, null, { params: { limit } }),
  
  getEnvironmentalData: (gpsRecordId) =>
    api.get(`/api/environmental/data/${gpsRecordId}`),
};

// Prediction API
export const predictionAPI = {
  predictMovement: (userId, windowHours = 1) =>
    api.post(`/api/prediction/movement/${userId}`, null, { params: { window_hours: windowHours } }),
  
  predictMentalHealth: (userId, date = null) =>
    api.post(`/api/prediction/mental-health/${userId}`, null, { params: { date } }),
  
  getMovementHistory: (userId, limit = 100) =>
    api.get(`/api/prediction/movement-history/${userId}`, { params: { limit } }),
  
  getMentalHealthHistory: (userId, days = 30) =>
    api.get(`/api/prediction/mental-health-history/${userId}`, { params: { days } }),
};

// Health check
export const healthCheck = () => api.get('/health');

export default api;
