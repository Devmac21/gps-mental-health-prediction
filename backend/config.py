"""
Configuration file for the application
"""

import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application settings"""
    
    # Database
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./gps_mental_health.db")
    
    # API Keys
    OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "demo_key")
    OPENAQ_API_KEY = os.getenv("OPENAQ_API_KEY", "demo_key")
    
    # Model paths
    MOVEMENT_MODEL_PATH = "../ml_models/movement_classifier/model.h5"
    TIME_SERIES_MODEL_PATH = "../ml_models/time_series/model.h5"
    PREDICTION_MODEL_PATH = "../ml_models/prediction/model.h5"
    
    # Data processing
    CHUNK_SIZE = 1000
    MAX_UPLOAD_SIZE = 10 * 1024 * 1024  # 10MB
    
    # Feature extraction
    WINDOW_SIZE = 24  # hours
    STRIDE = 1  # hour
    
    # API rate limits
    RATE_LIMIT_REQUESTS = 100
    RATE_LIMIT_PERIOD = 60  # seconds

settings = Settings()
