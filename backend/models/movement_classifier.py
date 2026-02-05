"""
Movement Classification Model
Classifies GPS sequences into movement types: walking, running, driving, stationary
"""

import numpy as np
import pandas as pd
from typing import List, Dict
from datetime import datetime, timedelta
import pickle
import os

class MovementClassifier:
    """
    LSTM-based movement classifier for GPS data
    """
    
    def __init__(self, model_path: str = None):
        self.model_path = model_path
        self.model = None
        self.movement_types = ['stationary', 'walking', 'running', 'driving']
        
        # Movement type speed thresholds (m/s)
        self.speed_thresholds = {
            'stationary': (0, 0.5),      # 0-0.5 m/s
            'walking': (0.5, 2.5),        # 0.5-2.5 m/s (~1.8-9 km/h)
            'running': (2.5, 5.0),        # 2.5-5 m/s (~9-18 km/h)
            'driving': (5.0, float('inf')) # >5 m/s (>18 km/h)
        }
        
        # Try to load pre-trained model
        if model_path and os.path.exists(model_path):
            self.load_model(model_path)
    
    def extract_features(self, gps_records: List) -> np.ndarray:
        """
        Extract features from GPS records for classification
        
        Features:
        - Average speed
        - Max speed
        - Speed variance
        - Acceleration
        - Distance traveled
        - Time span
        - Bearing changes
        """
        if len(gps_records) < 2:
            return np.zeros(7)
        
        # Calculate speeds
        speeds = []
        for i in range(1, len(gps_records)):
            dist = self._calculate_distance(
                gps_records[i-1].latitude, gps_records[i-1].longitude,
                gps_records[i].latitude, gps_records[i].longitude
            )
            time_diff = (gps_records[i].timestamp - gps_records[i-1].timestamp).total_seconds()
            speed = dist / time_diff if time_diff > 0 else 0
            speeds.append(speed)
        
        # Calculate accelerations
        accelerations = []
        for i in range(1, len(speeds)):
            time_diff = (gps_records[i+1].timestamp - gps_records[i].timestamp).total_seconds()
            accel = (speeds[i] - speeds[i-1]) / time_diff if time_diff > 0 else 0
            accelerations.append(abs(accel))
        
        # Calculate total distance
        total_distance = sum([
            self._calculate_distance(
                gps_records[i-1].latitude, gps_records[i-1].longitude,
                gps_records[i].latitude, gps_records[i].longitude
            )
            for i in range(1, len(gps_records))
        ])
        
        # Calculate bearing changes
        bearing_changes = []
        for i in range(1, len(gps_records)):
            if gps_records[i].bearing is not None and gps_records[i-1].bearing is not None:
                change = abs(gps_records[i].bearing - gps_records[i-1].bearing)
                bearing_changes.append(min(change, 360 - change))
        
        # Time span
        time_span = (gps_records[-1].timestamp - gps_records[0].timestamp).total_seconds()
        
        # Compile features
        features = np.array([
            np.mean(speeds) if speeds else 0,
            np.max(speeds) if speeds else 0,
            np.var(speeds) if len(speeds) > 1 else 0,
            np.mean(accelerations) if accelerations else 0,
            total_distance,
            time_span,
            np.mean(bearing_changes) if bearing_changes else 0
        ])
        
        return features
    
    def _calculate_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """Calculate distance between two GPS coordinates in meters (Haversine formula)"""
        from math import radians, sin, cos, sqrt, atan2
        
        R = 6371000  # Earth's radius in meters
        
        lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * atan2(sqrt(a), sqrt(1-a))
        
        return R * c
    
    def classify_by_speed(self, avg_speed: float) -> Dict:
        """
        Simple rule-based classification using speed thresholds
        """
        for movement_type, (min_speed, max_speed) in self.speed_thresholds.items():
            if min_speed <= avg_speed < max_speed:
                # Calculate confidence based on distance from boundaries
                mid_speed = (min_speed + max_speed) / 2
                if max_speed == float('inf'):
                    confidence = min(0.95, 0.7 + (avg_speed - min_speed) / 20)
                else:
                    range_size = max_speed - min_speed
                    distance_from_mid = abs(avg_speed - mid_speed)
                    confidence = max(0.6, 1.0 - (distance_from_mid / range_size))
                
                return {
                    'type': movement_type,
                    'confidence': confidence
                }
        
        return {
            'type': 'driving',
            'confidence': 0.7
        }
    
    def predict(self, gps_records: List) -> Dict:
        """
        Predict movement type for a sequence of GPS records
        """
        if not gps_records:
            return {'type': 'unknown', 'confidence': 0.0}
        
        # Extract features
        features = self.extract_features(gps_records)
        
        # Use rule-based classification (avg speed)
        avg_speed = features[0]
        prediction = self.classify_by_speed(avg_speed)
        
        # Add additional information
        prediction['speed_avg'] = avg_speed
        prediction['speed_max'] = features[1]
        prediction['acceleration'] = features[3]
        prediction['distance'] = features[4]
        prediction['duration'] = features[5]
        
        return prediction
    
    def predict_batch(self, gps_records: List) -> List[Dict]:
        """
        Predict movement types for a batch of GPS records
        Uses sliding window approach
        """
        if len(gps_records) < 2:
            return [{'type': 'stationary', 'confidence': 0.5}]
        
        # Window-based predictions
        window_size = min(10, len(gps_records))
        predictions = []
        
        for i in range(0, len(gps_records), window_size // 2):
            window = gps_records[i:i+window_size]
            if len(window) >= 2:
                pred = self.predict(window)
                predictions.append(pred)
        
        return predictions
    
    def train(self, training_data: pd.DataFrame):
        """
        Train the movement classifier (placeholder for actual training)
        In production, this would train an LSTM or other ML model
        """
        # This would contain actual model training code
        # For now, we're using rule-based classification
        print("Training not implemented - using rule-based classification")
        pass
    
    def load_model(self, model_path: str):
        """Load pre-trained model"""
        try:
            with open(model_path, 'rb') as f:
                self.model = pickle.load(f)
            print(f"Model loaded from {model_path}")
        except Exception as e:
            print(f"Could not load model: {e}")
            self.model = None
    
    def save_model(self, model_path: str):
        """Save trained model"""
        if self.model:
            with open(model_path, 'wb') as f:
                pickle.dump(self.model, f)
            print(f"Model saved to {model_path}")
