"""
Database models for the application
"""

from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database.db_setup import Base

class GPSRecord(Base):
    """GPS location record"""
    __tablename__ = "gps_records"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    altitude = Column(Float, nullable=True)
    accuracy = Column(Float, nullable=True)
    speed = Column(Float, nullable=True)
    bearing = Column(Float, nullable=True)
    
    # Derived features
    place_category = Column(String, nullable=True)
    location_entropy = Column(Float, nullable=True)
    
    # Relationships
    environmental_data = relationship("EnvironmentalData", back_populates="gps_record")
    movement_predictions = relationship("MovementPrediction", back_populates="gps_record")
    
    def __repr__(self):
        return f"<GPSRecord(id={self.id}, user={self.user_id}, timestamp={self.timestamp})>"

class EnvironmentalData(Base):
    """Environmental data associated with GPS location"""
    __tablename__ = "environmental_data"
    
    id = Column(Integer, primary_key=True, index=True)
    gps_record_id = Column(Integer, ForeignKey("gps_records.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Weather
    temperature = Column(Float, nullable=True)
    humidity = Column(Float, nullable=True)
    pressure = Column(Float, nullable=True)
    weather_condition = Column(String, nullable=True)
    
    # Air quality
    pm25 = Column(Float, nullable=True)
    pm10 = Column(Float, nullable=True)
    aqi = Column(Integer, nullable=True)
    
    # Pollen/Allergens
    pollen_level = Column(String, nullable=True)
    
    # Relationship
    gps_record = relationship("GPSRecord", back_populates="environmental_data")
    
    def __repr__(self):
        return f"<EnvironmentalData(id={self.id}, temp={self.temperature}, aqi={self.aqi})>"

class MovementPrediction(Base):
    """Movement type prediction"""
    __tablename__ = "movement_predictions"
    
    id = Column(Integer, primary_key=True, index=True)
    gps_record_id = Column(Integer, ForeignKey("gps_records.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Prediction
    movement_type = Column(String, nullable=False)  # walking, running, driving, stationary
    confidence = Column(Float, nullable=False)
    
    # Features used
    speed_avg = Column(Float, nullable=True)
    acceleration = Column(Float, nullable=True)
    distance_traveled = Column(Float, nullable=True)
    
    # Relationship
    gps_record = relationship("GPSRecord", back_populates="movement_predictions")
    
    def __repr__(self):
        return f"<MovementPrediction(id={self.id}, type={self.movement_type}, confidence={self.confidence})>"

class MentalHealthScore(Base):
    """Mental health score prediction"""
    __tablename__ = "mental_health_scores"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    date = Column(DateTime, nullable=False)
    
    # Scores
    mood_score = Column(Float, nullable=True)
    stress_score = Column(Float, nullable=True)
    anxiety_score = Column(Float, nullable=True)
    overall_score = Column(Float, nullable=True)
    
    # Model outputs
    prediction_confidence = Column(Float, nullable=True)
    behavioral_summary = Column(Text, nullable=True)
    
    # Features
    movement_diversity = Column(Float, nullable=True)
    location_entropy = Column(Float, nullable=True)
    environmental_exposure = Column(Float, nullable=True)
    
    def __repr__(self):
        return f"<MentalHealthScore(id={self.id}, user={self.user_id}, overall={self.overall_score})>"

class UserProfile(Base):
    """User profile information"""
    __tablename__ = "user_profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, unique=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Demographics
    age = Column(Integer, nullable=True)
    gender = Column(String, nullable=True)
    
    # Settings
    data_collection_enabled = Column(Boolean, default=True)
    notification_enabled = Column(Boolean, default=True)
    
    def __repr__(self):
        return f"<UserProfile(id={self.id}, user_id={self.user_id})>"
