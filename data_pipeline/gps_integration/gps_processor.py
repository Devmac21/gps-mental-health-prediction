"""
GPS data processing and feature extraction
"""

import numpy as np
import pandas as pd
from typing import List, Dict, Tuple
from geopy.distance import geodesic
from datetime import datetime, timedelta
from collections import Counter

class GPSProcessor:
    """Process GPS data and extract features"""
    
    def __init__(self):
        self.place_categories = {
            'home': 0,
            'work': 1,
            'transit': 2,
            'recreation': 3,
            'shopping': 4,
            'unknown': 5
        }
    
    def calculate_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """Calculate distance between two GPS coordinates in meters"""
        return geodesic((lat1, lon1), (lat2, lon2)).meters
    
    def calculate_speed(self, records: List) -> List[float]:
        """Calculate speed between consecutive GPS points"""
        speeds = []
        for i in range(1, len(records)):
            dist = self.calculate_distance(
                records[i-1].latitude, records[i-1].longitude,
                records[i].latitude, records[i].longitude
            )
            time_diff = (records[i].timestamp - records[i-1].timestamp).total_seconds()
            speed = dist / time_diff if time_diff > 0 else 0
            speeds.append(speed)
        return speeds
    
    def calculate_acceleration(self, speeds: List[float], time_diffs: List[float]) -> List[float]:
        """Calculate acceleration from speed changes"""
        accelerations = []
        for i in range(1, len(speeds)):
            if time_diffs[i] > 0:
                accel = (speeds[i] - speeds[i-1]) / time_diffs[i]
                accelerations.append(accel)
        return accelerations
    
    def calculate_location_entropy(self, records: List, time_window_hours: int = 24) -> float:
        """
        Calculate location entropy - measure of location diversity
        Higher entropy = more diverse locations visited
        """
        if not records:
            return 0.0
        
        # Grid-based approach: divide area into cells
        cell_size = 0.001  # ~100m
        cells = set()
        
        for record in records:
            cell_x = int(record.latitude / cell_size)
            cell_y = int(record.longitude / cell_size)
            cells.add((cell_x, cell_y))
        
        # Calculate entropy
        n_cells = len(cells)
        if n_cells <= 1:
            return 0.0
        
        # Shannon entropy
        prob = 1.0 / n_cells
        entropy = -n_cells * prob * np.log2(prob)
        
        return entropy
    
    def classify_place(self, latitude: float, longitude: float) -> str:
        """
        Classify place type based on GPS coordinates
        In production, this would use reverse geocoding and POI databases
        """
        # Simplified classification for demo
        # In real implementation, use Google Places API, OpenStreetMap, etc.
        return 'unknown'
    
    def extract_hourly_features(self, records: List, target_date: datetime) -> List[Dict]:
        """
        Extract hourly features from GPS records for a given date
        Returns list of 24 hourly feature dictionaries
        """
        hourly_features = []
        
        for hour in range(24):
            hour_start = datetime.combine(target_date.date(), datetime.min.time()) + timedelta(hours=hour)
            hour_end = hour_start + timedelta(hours=1)
            
            # Filter records for this hour
            hour_records = [
                r for r in records 
                if hour_start <= r.timestamp < hour_end
            ]
            
            if not hour_records:
                # No data for this hour
                features = {
                    'hour': hour,
                    'has_data': False,
                    'n_points': 0,
                    'distance_traveled': 0,
                    'unique_locations': 0,
                    'avg_speed': 0,
                    'max_speed': 0,
                    'location_entropy': 0
                }
            else:
                # Calculate features
                speeds = self.calculate_speed(hour_records)
                
                # Total distance
                total_distance = sum([
                    self.calculate_distance(
                        hour_records[i-1].latitude, hour_records[i-1].longitude,
                        hour_records[i].latitude, hour_records[i].longitude
                    )
                    for i in range(1, len(hour_records))
                ])
                
                # Unique locations (grid-based)
                cell_size = 0.001
                unique_cells = set([
                    (int(r.latitude/cell_size), int(r.longitude/cell_size))
                    for r in hour_records
                ])
                
                features = {
                    'hour': hour,
                    'has_data': True,
                    'n_points': len(hour_records),
                    'distance_traveled': total_distance,
                    'unique_locations': len(unique_cells),
                    'avg_speed': np.mean(speeds) if speeds else 0,
                    'max_speed': max(speeds) if speeds else 0,
                    'location_entropy': self.calculate_location_entropy(hour_records)
                }
            
            hourly_features.append(features)
        
        return hourly_features
    
    def calculate_stats(self, records: List) -> Dict:
        """Calculate overall GPS statistics"""
        if not records:
            return {}
        
        # Total distance
        total_distance = sum([
            self.calculate_distance(
                records[i-1].latitude, records[i-1].longitude,
                records[i].latitude, records[i].longitude
            )
            for i in range(1, len(records))
        ])
        
        # Time span
        timestamps = [r.timestamp for r in records]
        time_span = (max(timestamps) - min(timestamps)).total_seconds() / 3600  # hours
        
        # Speeds
        speeds = self.calculate_speed(records)
        
        # Location entropy
        location_entropy = self.calculate_location_entropy(records)
        
        # Place categories
        place_counts = Counter([r.place_category for r in records if r.place_category])
        
        return {
            'total_records': len(records),
            'total_distance_km': total_distance / 1000,
            'time_span_hours': time_span,
            'avg_speed_mps': np.mean(speeds) if speeds else 0,
            'max_speed_mps': max(speeds) if speeds else 0,
            'location_entropy': location_entropy,
            'place_distribution': dict(place_counts),
            'date_range': {
                'start': min(timestamps).isoformat(),
                'end': max(timestamps).isoformat()
            }
        }
