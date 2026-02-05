# GPS Mental Health Prediction System - Technical Documentation

## Table of Contents

1. [System Overview](#system-overview)
2. [Architecture](#architecture)
3. [Components](#components)
4. [API Reference](#api-reference)
5. [Data Models](#data-models)
6. [Machine Learning Models](#machine-learning-models)
7. [Frontend Components](#frontend-components)
8. [Data Pipeline](#data-pipeline)

## System Overview

The GPS Mental Health Prediction System is a full-stack application that integrates GPS tracking data with environmental indicators to predict mental health outcomes and classify human movement patterns.

### Key Features

- **GPS Data Processing**: Real-time GPS data ingestion and processing
- **Environmental Integration**: Weather and air quality data correlation
- **Movement Classification**: ML-based activity classification (walking, running, driving, stationary)
- **Mental Health Prediction**: Behavioral pattern analysis for mental health scoring
- **Interactive Dashboard**: React-based visualization and analysis interface
- **REST API**: FastAPI backend with comprehensive endpoints

### Technology Stack

**Backend:**
- FastAPI (Python web framework)
- SQLAlchemy (ORM)
- SQLite (Database)
- Scikit-learn (Machine Learning)
- Pandas/NumPy (Data processing)

**Frontend:**
- React.js
- Tailwind CSS
- Recharts (Visualization)
- React Leaflet (Maps)
- Axios (API client)

**Data Science:**
- Jupyter Notebooks
- Matplotlib/Seaborn (Visualization)
- Geopy (Geospatial calculations)

## Architecture

### System Architecture Diagram

```
┌─────────────┐         ┌──────────────┐         ┌─────────────┐
│   React     │────────▶│   FastAPI    │────────▶│   SQLite    │
│  Frontend   │◀────────│   Backend    │◀────────│  Database   │
└─────────────┘         └──────────────┘         └─────────────┘
                               │
                               ▼
                        ┌──────────────┐
                        │   External   │
                        │     APIs     │
                        │ (Weather/AQ) │
                        └──────────────┘
                               │
                               ▼
                        ┌──────────────┐
                        │   ML Models  │
                        │  - Movement  │
                        │  - Mental    │
                        │    Health    │
                        └──────────────┘
```

### Data Flow

1. **Data Ingestion**:
   - GPS data uploaded via CSV or API
   - Stored in SQLite database
   - Validated and processed

2. **Feature Extraction**:
   - Calculate speed, distance, acceleration
   - Compute location entropy
   - Extract hourly behavioral features

3. **Environmental Enrichment**:
   - Fetch weather data (OpenWeatherMap API)
   - Fetch air quality data (OpenAQ API)
   - Associate with GPS records

4. **Prediction**:
   - Movement classification (Random Forest/Rule-based)
   - Mental health scoring (Feature-based model)
   - Generate behavioral summaries

5. **Visualization**:
   - Display on interactive dashboard
   - Generate charts and maps
   - Export reports

## Components

### Backend Components

#### 1. API Layer (`backend/api/`)

**gps_routes.py**: GPS data management
- Upload CSV files
- Create/retrieve GPS records
- Calculate statistics
- Delete user data

**environmental_routes.py**: Environmental data
- Fetch weather data for locations
- Fetch air quality data
- Batch processing

**prediction_routes.py**: ML predictions
- Movement classification
- Mental health scoring
- Historical data retrieval

#### 2. Database Layer (`backend/database/`)

**models.py**: SQLAlchemy models
- GPSRecord
- EnvironmentalData
- MovementPrediction
- MentalHealthScore
- UserProfile

**db_setup.py**: Database initialization
- Engine creation
- Session management
- Table creation

#### 3. ML Models (`backend/models/`)

**movement_classifier.py**: Movement classification
- Rule-based classification by speed
- Feature extraction from GPS sequences
- Confidence scoring

**mental_health_predictor.py**: Mental health prediction
- Feature aggregation
- Weighted scoring model
- Behavioral summary generation

### Data Pipeline Components

#### GPS Integration (`data_pipeline/gps_integration/`)

**gps_processor.py**:
- Distance calculation (Haversine formula)
- Speed and acceleration computation
- Location entropy calculation
- Place categorization
- Hourly feature extraction

#### Environmental Data (`data_pipeline/environmental/`)

**weather_api.py**:
- OpenWeatherMap API integration
- Current weather fetching
- Forecast retrieval
- Demo mode support

**air_quality_api.py**:
- OpenAQ API integration
- PM2.5/PM10 measurements
- AQI calculation (EPA formula)
- Radius-based location search

### Frontend Components

#### Core Components (`frontend/src/components/`)

**Dashboard.js**:
- Mental health score display
- Trend charts (LineChart)
- Movement distribution (PieChart)
- GPS statistics
- Action buttons

**GPSTracker.js**:
- Interactive map (React Leaflet)
- GPS trajectory visualization
- Location details panel
- Recent records table

**Analytics.js**:
- Movement prediction interface
- Mental health prediction interface
- Results visualization (BarChart)
- Detailed prediction breakdown

**DataUpload.js**:
- CSV file upload
- Sample data generation
- Upload progress
- Format validation
- CSV format guide

#### Services (`frontend/src/services/`)

**api.js**: API client with Axios
- GPS API endpoints
- Environmental API endpoints
- Prediction API endpoints
- Error handling

## API Reference

### Base URL

```
http://localhost:8000
```

### Health Check

```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "database": "connected",
  "timestamp": "2024-01-15T10:30:00"
}
```

### GPS Endpoints

#### Upload GPS Data

```http
POST /api/gps/upload?user_id={user_id}
Content-Type: multipart/form-data
```

**Request Body:** CSV file with columns: `timestamp`, `latitude`, `longitude`, `[altitude]`, `[accuracy]`, `[speed]`, `[bearing]`

**Response:**
```json
{
  "status": "success",
  "records_created": 100,
  "user_id": "user123"
}
```

#### Create GPS Record

```http
POST /api/gps/record
Content-Type: application/json
```

**Request Body:**
```json
{
  "user_id": "user123",
  "latitude": 34.0522,
  "longitude": -118.2437,
  "altitude": 50.5,
  "accuracy": 10.2,
  "speed": 1.5,
  "bearing": 180.0,
  "timestamp": "2024-01-15T10:30:00Z"
}
```

#### Get GPS Records

```http
GET /api/gps/records/{user_id}?limit=100&offset=0
```

#### Get GPS Statistics

```http
GET /api/gps/stats/{user_id}
```

**Response:**
```json
{
  "total_records": 500,
  "total_distance_km": 25.3,
  "time_span_hours": 168,
  "avg_speed_mps": 1.2,
  "max_speed_mps": 12.5,
  "location_entropy": 3.45,
  "place_distribution": {},
  "date_range": {
    "start": "2024-01-01T00:00:00",
    "end": "2024-01-07T23:59:59"
  }
}
```

### Environmental Endpoints

#### Fetch Environmental Data

```http
POST /api/environmental/fetch/{gps_record_id}
```

#### Batch Fetch Environmental Data

```http
POST /api/environmental/batch-fetch/{user_id}?limit=100
```

### Prediction Endpoints

#### Predict Movement

```http
POST /api/prediction/movement/{user_id}?window_hours=24
```

**Response:**
```json
{
  "status": "success",
  "predictions": 10,
  "user_id": "user123",
  "results": [
    {
      "type": "walking",
      "confidence": 0.85,
      "speed_avg": 1.5,
      "speed_max": 2.1,
      "acceleration": 0.3,
      "distance": 150.5,
      "duration": 600
    }
  ]
}
```

#### Predict Mental Health

```http
POST /api/prediction/mental-health/{user_id}?date=2024-01-15
```

**Response:**
```json
{
  "status": "success",
  "user_id": "user123",
  "date": "2024-01-15",
  "prediction": {
    "overall_score": 7.5,
    "mood_score": 7.8,
    "stress_score": 4.2,
    "anxiety_score": 3.9,
    "confidence": 0.75,
    "summary": "High movement diversity with varied activities. visited multiple diverse locations. significant outdoor time. in good environmental conditions.",
    "movement_diversity": 0.75,
    "location_entropy": 3.2,
    "environmental_exposure": 0.8
  }
}
```

## Data Models

### GPS Record

```python
{
  "id": int,
  "user_id": str,
  "timestamp": datetime,
  "latitude": float,
  "longitude": float,
  "altitude": float (optional),
  "accuracy": float (optional),
  "speed": float (optional),
  "bearing": float (optional),
  "place_category": str (derived),
  "location_entropy": float (derived)
}
```

### Movement Prediction

```python
{
  "id": int,
  "gps_record_id": int,
  "timestamp": datetime,
  "movement_type": str,  # 'walking', 'running', 'driving', 'stationary'
  "confidence": float,   # 0-1
  "speed_avg": float,
  "acceleration": float,
  "distance_traveled": float
}
```

### Mental Health Score

```python
{
  "id": int,
  "user_id": str,
  "date": datetime,
  "timestamp": datetime,
  "mood_score": float (0-10),
  "stress_score": float (0-10),
  "anxiety_score": float (0-10),
  "overall_score": float (0-10),
  "prediction_confidence": float (0-1),
  "behavioral_summary": str,
  "movement_diversity": float,
  "location_entropy": float,
  "environmental_exposure": float
}
```

## Machine Learning Models

### Movement Classifier

**Algorithm**: Rule-based classification with speed thresholds

**Features**:
- Average speed over window
- Maximum speed
- Speed variance
- Acceleration
- Distance traveled
- Bearing changes

**Classification Rules**:
- Stationary: 0-0.5 m/s
- Walking: 0.5-2.5 m/s
- Running: 2.5-5.0 m/s
- Driving: >5.0 m/s

**Performance**:
- Accuracy: ~92% (simulated)
- Confidence scoring based on distance from boundaries

### Mental Health Predictor

**Algorithm**: Feature-based weighted scoring model

**Input Features**:
- Movement diversity (variety of movement types)
- Location entropy (location diversity)
- Environmental quality (AQI, weather)
- Outdoor time estimation
- Social location visits
- Routine consistency

**Feature Weights**:
- Movement diversity: 25%
- Location entropy: 20%
- Environmental quality: 15%
- Outdoor time: 15%
- Social locations: 15%
- Routine consistency: 10%

**Output Scores** (0-10 scale):
- Overall score
- Mood score
- Stress score (inverse)
- Anxiety score (inverse)

**Behavioral Summary**: Natural language description generated from features

## Frontend Components

### Dashboard Component

**Purpose**: Main overview of mental health data

**Features**:
- Latest mental health scores
- 30-day trend charts
- Movement distribution pie chart
- GPS statistics summary

**Charts**:
- LineChart: Mental health trends over time
- PieChart: Movement type distribution
- BarChart: GPS activity metrics

### GPS Tracker Component

**Purpose**: Visualize GPS trajectory and location data

**Features**:
- Interactive map (Leaflet)
- GPS path polyline
- Location markers with popups
- Selected location details
- Recent records table

### Analytics Component

**Purpose**: Run predictions and view results

**Features**:
- Movement classification interface
- Mental health prediction interface
- Results visualization
- Confidence indicators

### Data Upload Component

**Purpose**: Upload GPS data for analysis

**Features**:
- CSV file selection
- Validation
- Upload progress
- Sample data generation
- Format guide

## Data Pipeline

### GPS Processing Pipeline

1. **Ingestion**: CSV upload or API submission
2. **Validation**: Check required columns and data types
3. **Storage**: Save to database
4. **Feature Extraction**:
   - Calculate speeds between points
   - Compute distances (Haversine)
   - Calculate location entropy
   - Classify places (if available)
5. **Hourly Aggregation**: Create 24-hour feature vectors

### Environmental Data Pipeline

1. **Location Extraction**: Get lat/lon from GPS records
2. **Weather API Call**: Fetch current weather (OpenWeatherMap)
3. **Air Quality API Call**: Fetch AQI data (OpenAQ)
4. **Data Association**: Link with GPS records
5. **Storage**: Save to EnvironmentalData table

### Prediction Pipeline

#### Movement Classification

1. **Window Selection**: Get GPS sequence (sliding window)
2. **Feature Extraction**: Speed, acceleration, distance
3. **Classification**: Apply thresholds or ML model
4. **Confidence Scoring**: Distance-based confidence
5. **Storage**: Save to MovementPrediction table

#### Mental Health Prediction

1. **Daily Aggregation**: Get all GPS records for date
2. **Feature Computation**:
   - Movement diversity from predictions
   - Location entropy from GPS
   - Environmental score from environmental data
   - Activity metrics (outdoor time, social locations)
3. **Score Calculation**: Weighted combination of features
4. **Summary Generation**: Create behavioral narrative
5. **Storage**: Save to MentalHealthScore table

## Configuration

### Environment Variables

```bash
# Backend
DATABASE_URL=sqlite:///./gps_mental_health.db
OPENWEATHER_API_KEY=your_key_here
OPENAQ_API_KEY=your_key_here
ENVIRONMENT=development
DEBUG=True

# Frontend
REACT_APP_API_URL=http://localhost:8000
```

### Model Configuration

```python
# Movement Classifier
WINDOW_SIZE = 5  # GPS points
SPEED_THRESHOLDS = {
    'stationary': (0, 0.5),
    'walking': (0.5, 2.5),
    'running': (2.5, 5.0),
    'driving': (5.0, float('inf'))
}

# Mental Health Predictor
FEATURE_WEIGHTS = {
    'movement_diversity': 0.25,
    'location_entropy': 0.20,
    'environmental_quality': 0.15,
    'outdoor_time': 0.15,
    'social_locations': 0.15,
    'routine_consistency': 0.10
}
```

## Performance Considerations

### Backend
- Database indexing on user_id and timestamp
- Batch processing for environmental data
- Caching for frequent queries
- Async operations for external APIs

### Frontend
- Lazy loading for large datasets
- Pagination for GPS records
- Debouncing for search/filter
- Memoization for expensive computations

### Data Pipeline
- Chunked CSV processing
- Parallel API calls
- Incremental feature computation
- Efficient geospatial algorithms

## Security Considerations

- Input validation on all endpoints
- SQL injection prevention (SQLAlchemy ORM)
- XSS protection in frontend
- CORS configuration
- API rate limiting
- Environment variable protection
- Secure API key storage

## Future Enhancements

1. **Advanced ML Models**:
   - LSTM for sequence modeling
   - Transformer for behavioral encoding
   - LLM integration for summaries

2. **Real-time Processing**:
   - WebSocket support
   - Streaming GPS data
   - Live predictions

3. **Enhanced Features**:
   - Social interaction detection
   - Routine analysis
   - Anomaly detection
   - Personalized recommendations

4. **Scalability**:
   - PostgreSQL database
   - Redis caching
   - Celery task queue
   - Docker containerization

5. **Additional Data Sources**:
   - Wearable device integration
   - Phone usage data
   - Sleep tracking
   - Social media sentiment

## References

- [Digital Phenotyping Research Paper](https://dl-acm-org.libproxy2.usc.edu/doi/10.1145/3788688)
- FastAPI Documentation: https://fastapi.tiangolo.com/
- React Documentation: https://react.dev/
- Scikit-learn: https://scikit-learn.org/
- OpenWeatherMap API: https://openweathermap.org/api
- OpenAQ API: https://docs.openaq.org/
