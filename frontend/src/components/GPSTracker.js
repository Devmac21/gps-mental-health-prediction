import React, { useState, useEffect } from 'react';
import { MapContainer, TileLayer, Marker, Polyline, Popup } from 'react-leaflet';
import L from 'leaflet';
import { gpsAPI } from '../services/api';
import 'leaflet/dist/leaflet.css';

// Fix for default marker icon
delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: require('leaflet/dist/images/marker-icon-2x.png'),
  iconUrl: require('leaflet/dist/images/marker-icon.png'),
  shadowUrl: require('leaflet/dist/images/marker-shadow.png'),
});

function GPSTracker({ userId }) {
  const [gpsRecords, setGpsRecords] = useState([]);
  const [loading, setLoading] = useState(false);
  const [center, setCenter] = useState([34.0522, -118.2437]); // Default: Los Angeles
  const [selectedRecord, setSelectedRecord] = useState(null);

  useEffect(() => {
    loadGPSData();
  }, [userId]);

  const loadGPSData = async () => {
    setLoading(true);
    try {
      const response = await gpsAPI.getUserGPSRecords(userId, 500);
      const records = response.data || [];
      setGpsRecords(records);
      
      if (records.length > 0) {
        setCenter([records[0].latitude, records[0].longitude]);
      }
    } catch (error) {
      console.error('Error loading GPS data:', error);
    } finally {
      setLoading(false);
    }
  };

  const positions = gpsRecords.map(record => [record.latitude, record.longitude]);

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-white shadow rounded-lg p-6">
        <div className="flex justify-between items-center">
          <div>
            <h2 className="text-2xl font-bold text-gray-900 mb-2">GPS Location Tracker</h2>
            <p className="text-gray-600">User: {userId}</p>
            <p className="text-sm text-gray-500 mt-1">
              {gpsRecords.length} location records loaded
            </p>
          </div>
          <button
            onClick={loadGPSData}
            disabled={loading}
            className="bg-primary-600 text-white px-6 py-2 rounded-lg hover:bg-primary-700 transition disabled:opacity-50"
          >
            {loading ? 'Loading...' : 'Refresh'}
          </button>
        </div>
      </div>

      {/* Map */}
      <div className="bg-white shadow rounded-lg p-6">
        <h3 className="text-lg font-semibold mb-4">Location Map</h3>
        {gpsRecords.length > 0 ? (
          <div style={{ height: '500px', borderRadius: '0.5rem', overflow: 'hidden' }}>
            <MapContainer
              center={center}
              zoom={13}
              style={{ height: '100%', width: '100%' }}
            >
              <TileLayer
                attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
              />
              
              {/* Path line */}
              {positions.length > 1 && (
                <Polyline positions={positions} color="blue" weight={3} opacity={0.6} />
              )}
              
              {/* Markers */}
              {gpsRecords.map((record, index) => (
                <Marker
                  key={record.id}
                  position={[record.latitude, record.longitude]}
                  eventHandlers={{
                    click: () => setSelectedRecord(record),
                  }}
                >
                  <Popup>
                    <div className="text-sm">
                      <p className="font-semibold">Record #{record.id}</p>
                      <p>Time: {new Date(record.timestamp).toLocaleString()}</p>
                      <p>Lat: {record.latitude.toFixed(6)}</p>
                      <p>Lon: {record.longitude.toFixed(6)}</p>
                      {record.place_category && (
                        <p>Place: {record.place_category}</p>
                      )}
                    </div>
                  </Popup>
                </Marker>
              ))}
            </MapContainer>
          </div>
        ) : (
          <div className="flex items-center justify-center h-64 bg-gray-50 rounded-lg">
            <p className="text-gray-500">No GPS data available. Upload data to view map.</p>
          </div>
        )}
      </div>

      {/* Selected Record Details */}
      {selectedRecord && (
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-semibold mb-4">Selected Location Details</h3>
          <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
            <div>
              <p className="text-sm text-gray-600">Timestamp</p>
              <p className="font-semibold">{new Date(selectedRecord.timestamp).toLocaleString()}</p>
            </div>
            <div>
              <p className="text-sm text-gray-600">Latitude</p>
              <p className="font-semibold">{selectedRecord.latitude.toFixed(6)}</p>
            </div>
            <div>
              <p className="text-sm text-gray-600">Longitude</p>
              <p className="font-semibold">{selectedRecord.longitude.toFixed(6)}</p>
            </div>
            {selectedRecord.altitude && (
              <div>
                <p className="text-sm text-gray-600">Altitude (m)</p>
                <p className="font-semibold">{selectedRecord.altitude.toFixed(1)}</p>
              </div>
            )}
            {selectedRecord.speed && (
              <div>
                <p className="text-sm text-gray-600">Speed (m/s)</p>
                <p className="font-semibold">{selectedRecord.speed.toFixed(2)}</p>
              </div>
            )}
            {selectedRecord.accuracy && (
              <div>
                <p className="text-sm text-gray-600">Accuracy (m)</p>
                <p className="font-semibold">{selectedRecord.accuracy.toFixed(1)}</p>
              </div>
            )}
          </div>
        </div>
      )}

      {/* Recent Records Table */}
      <div className="bg-white shadow rounded-lg p-6">
        <h3 className="text-lg font-semibold mb-4">Recent GPS Records</h3>
        {gpsRecords.length > 0 ? (
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-gray-200">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Time
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Latitude
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Longitude
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Speed (m/s)
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Place
                  </th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                {gpsRecords.slice(0, 10).map((record) => (
                  <tr key={record.id} className="hover:bg-gray-50 cursor-pointer" onClick={() => setSelectedRecord(record)}>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                      {new Date(record.timestamp).toLocaleString()}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                      {record.latitude.toFixed(6)}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                      {record.longitude.toFixed(6)}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                      {record.speed ? record.speed.toFixed(2) : 'N/A'}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                      {record.place_category || 'Unknown'}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <p className="text-gray-500 text-center py-8">No GPS records to display</p>
        )}
      </div>
    </div>
  );
}

export default GPSTracker;
