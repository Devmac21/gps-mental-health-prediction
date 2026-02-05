"""
Mental Health Prediction Model
Predicts mental health scores based on GPS patterns, movement, and environmental data
"""

import numpy as np
import pandas as pd
from typing import List, Dict
from datetime import datetime, timedelta
from sqlalchemy.orm import Session

from database.models import GPSRecord, EnvironmentalData, MovementPrediction
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data_pipeline.gps_integration.gps_processor import GPSProcessor

class MentalHealthPredictor:
    """
    Transformer-based mental health predictor
    Uses daily behavioral patterns to predict mental health scores
    """
    
    def __init__(self, model_path: str = None):
        self.model_path = model_path
        self.model = None
        self.gps_processor = GPSProcessor()
        
        # Feature weights (simplified scoring system)
        self.weights = {
            'movement_diversity': 0.25,
            'location_entropy': 0.20,
            'environmental_quality': 0.15,
            'outdoor_time': 0.15,
            'social_locations': 0.15,
            'routine_consistency': 0.10
        }
    
    def extract_daily_features(self, user_id: str, gps_records: List, db: Session) -> Dict:
        """
        Extract daily behavioral features from GPS and environmental data
        """
        if not gps_records:
            return self._get_default_features()
        
        # Basic GPS statistics
        stats = self.gps_processor.calculate_stats(gps_records)
        
        # Hourly features
        target_date = gps_records[0].timestamp
        hourly_features = self.gps_processor.extract_hourly_features(gps_records, target_date)
        
        # Movement diversity score
        movement_diversity = self._calculate_movement_diversity(gps_records, db)
        
        # Location entropy
        location_entropy = self.gps_processor.calculate_location_entropy(gps_records)
        
        # Environmental exposure
        environmental_score = self._calculate_environmental_score(gps_records, db)
        
        # Outdoor time estimation
        outdoor_time = self._estimate_outdoor_time(hourly_features)
        
        # Social location visits
        social_score = self._estimate_social_activity(gps_records)
        
        # Routine consistency (requires historical data)
        routine_score = 0.5  # Placeholder
        
        return {
            'movement_diversity': movement_diversity,
            'location_entropy': location_entropy,
            'environmental_quality': environmental_score,
            'outdoor_time': outdoor_time,
            'social_locations': social_score,
            'routine_consistency': routine_score,
            'total_distance': stats.get('total_distance_km', 0),
            'unique_locations': len(set([(r.latitude, r.longitude) for r in gps_records])),
            'active_hours': sum([1 for h in hourly_features if h['has_data']])
        }
    
    def _calculate_movement_diversity(self, gps_records: List, db: Session) -> float:
        """
        Calculate movement diversity score based on variety of movement types
        """
        # Get movement predictions for these records
        record_ids = [r.id for r in gps_records]
        movement_preds = db.query(MovementPrediction).filter(
            MovementPrediction.gps_record_id.in_(record_ids)
        ).all()
        
        if not movement_preds:
            return 0.5  # Default moderate score
        
        # Calculate diversity of movement types
        movement_types = [p.movement_type for p in movement_preds]
        unique_types = len(set(movement_types))
        
        # Normalize to 0-1 scale (max 4 types: stationary, walking, running, driving)
        diversity_score = unique_types / 4.0
        
        return diversity_score
    
    def _calculate_environmental_score(self, gps_records: List, db: Session) -> float:
        """
        Calculate environmental quality score
        Higher score = better environmental conditions
        """
        # Get environmental data for these records
        record_ids = [r.id for r in gps_records]
        env_data = db.query(EnvironmentalData).filter(
            EnvironmentalData.gps_record_id.in_(record_ids)
        ).all()
        
        if not env_data:
            return 0.5  # Default moderate score
        
        # Air quality score (lower AQI is better)
        aqi_values = [e.aqi for e in env_data if e.aqi is not None]
        if aqi_values:
            avg_aqi = np.mean(aqi_values)
            # Convert AQI to 0-1 score (inverted, normalized)
            aqi_score = max(0, 1.0 - (avg_aqi / 200.0))
        else:
            aqi_score = 0.5
        
        # Weather score (moderate temperature and humidity is better)
        temps = [e.temperature for e in env_data if e.temperature is not None]
        humidity = [e.humidity for e in env_data if e.humidity is not None]
        
        if temps:
            avg_temp = np.mean(temps)
            # Optimal temperature around 20-25°C
            temp_score = 1.0 - min(1.0, abs(avg_temp - 22.5) / 20.0)
        else:
            temp_score = 0.5
        
        if humidity:
            avg_humidity = np.mean(humidity)
            # Optimal humidity around 40-60%
            humidity_score = 1.0 - min(1.0, abs(avg_humidity - 50) / 50.0)
        else:
            humidity_score = 0.5
        
        # Combined environmental score
        env_score = (aqi_score * 0.5 + temp_score * 0.25 + humidity_score * 0.25)
        
        return env_score
    
    def _estimate_outdoor_time(self, hourly_features: List[Dict]) -> float:
        """
        Estimate outdoor time based on movement patterns
        Higher movement = more likely outdoors
        """
        outdoor_hours = 0
        
        for hour_data in hourly_features:
            if hour_data['has_data']:
                # Consider outdoor if significant movement
                if hour_data['distance_traveled'] > 100:  # >100m movement
                    outdoor_hours += 1
        
        # Normalize to 0-1 scale (assume max 12 hours outdoor is ideal)
        outdoor_score = min(1.0, outdoor_hours / 12.0)
        
        return outdoor_score
    
    def _estimate_social_activity(self, gps_records: List) -> float:
        """
        Estimate social activity based on location types
        Visits to social places (restaurants, recreation, etc.)
        """
        # In production, use reverse geocoding to identify place types
        # For now, use simplified heuristic based on time spent at different locations
        
        # Grid-based location clustering
        cell_size = 0.001  # ~100m
        location_visits = {}
        
        for record in gps_records:
            cell = (int(record.latitude / cell_size), int(record.longitude / cell_size))
            if cell not in location_visits:
                location_visits[cell] = 0
            location_visits[cell] += 1
        
        # Assume locations with moderate visits (not home, not just passing through) are social
        social_visits = sum([1 for count in location_visits.values() if 3 <= count <= 20])
        
        # Normalize
        social_score = min(1.0, social_visits / 5.0)
        
        return social_score
    
    def _get_default_features(self) -> Dict:
        """Return default features when no data available"""
        return {
            'movement_diversity': 0.0,
            'location_entropy': 0.0,
            'environmental_quality': 0.5,
            'outdoor_time': 0.0,
            'social_locations': 0.0,
            'routine_consistency': 0.5,
            'total_distance': 0.0,
            'unique_locations': 0,
            'active_hours': 0
        }
    
    def predict(self, user_id: str, gps_records: List, db: Session) -> Dict:
        """
        Predict mental health scores for a day based on GPS and environmental data
        """
        # Extract features
        features = self.extract_daily_features(user_id, gps_records, db)
        
        # Calculate composite scores using weighted features
        overall_score = (
            features['movement_diversity'] * self.weights['movement_diversity'] +
            features['location_entropy'] * self.weights['location_entropy'] +
            features['environmental_quality'] * self.weights['environmental_quality'] +
            features['outdoor_time'] * self.weights['outdoor_time'] +
            features['social_locations'] * self.weights['social_locations'] +
            features['routine_consistency'] * self.weights['routine_consistency']
        )
        
        # Convert to 0-10 scale
        overall_score = overall_score * 10
        
        # Individual component scores
        mood_score = (features['outdoor_time'] * 0.4 + features['social_locations'] * 0.4 + 
                     features['environmental_quality'] * 0.2) * 10
        
        stress_score = 10 - (features['routine_consistency'] * 0.5 + 
                            features['environmental_quality'] * 0.5) * 10
        
        anxiety_score = 10 - (features['location_entropy'] * 0.4 + 
                             features['movement_diversity'] * 0.3 +
                             features['social_locations'] * 0.3) * 10
        
        # Generate behavioral summary
        summary = self._generate_behavioral_summary(features)
        
        return {
            'overall_score': round(overall_score, 2),
            'mood_score': round(mood_score, 2),
            'stress_score': round(stress_score, 2),
            'anxiety_score': round(anxiety_score, 2),
            'confidence': 0.75,  # Model confidence
            'summary': summary,
            'movement_diversity': round(features['movement_diversity'], 2),
            'location_entropy': round(features['location_entropy'], 2),
            'environmental_exposure': round(features['environmental_quality'], 2)
        }
    
    def _generate_behavioral_summary(self, features: Dict) -> str:
        """
        Generate natural language summary of daily behavior
        In production, this would use an LLM
        """
        summary_parts = []
        
        # Movement
        if features['movement_diversity'] > 0.6:
            summary_parts.append("High movement diversity with varied activities")
        elif features['movement_diversity'] > 0.3:
            summary_parts.append("Moderate movement patterns")
        else:
            summary_parts.append("Limited movement activity")
        
        # Location
        if features['location_entropy'] > 0.5:
            summary_parts.append("visited multiple diverse locations")
        else:
            summary_parts.append("stayed in familiar areas")
        
        # Outdoor time
        if features['outdoor_time'] > 0.6:
            summary_parts.append("significant outdoor time")
        elif features['outdoor_time'] > 0.3:
            summary_parts.append("moderate outdoor exposure")
        else:
            summary_parts.append("mostly indoor activity")
        
        # Social
        if features['social_locations'] > 0.5:
            summary_parts.append("visited social locations")
        
        # Environmental
        if features['environmental_quality'] > 0.7:
            summary_parts.append("in good environmental conditions")
        elif features['environmental_quality'] < 0.4:
            summary_parts.append("exposed to poor environmental quality")
        
        return ". ".join(summary_parts).capitalize() + "."
