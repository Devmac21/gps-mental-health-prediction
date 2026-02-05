"""
Prediction API routes for movement classification and mental health scoring
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime, timedelta

from backend.database.db_setup import get_db
from backend.database.models import GPSRecord, MovementPrediction, MentalHealthScore
from backend.models.movement_classifier import MovementClassifier
from backend.models.mental_health_predictor import MentalHealthPredictor

router = APIRouter()
movement_classifier = MovementClassifier()
mental_health_predictor = MentalHealthPredictor()

class MovementPredictionResponse(BaseModel):
    id: int
    gps_record_id: int
    movement_type: str
    confidence: float
    timestamp: datetime
    
    class Config:
        from_attributes = True

class MentalHealthScoreResponse(BaseModel):
    id: int
    user_id: str
    date: datetime
    mood_score: Optional[float]
    stress_score: Optional[float]
    overall_score: Optional[float]
    behavioral_summary: Optional[str]
    
    class Config:
        from_attributes = True

@router.post("/movement/{user_id}")
async def predict_movement(
    user_id: str,
    window_hours: int = 1,
    db: Session = Depends(get_db)
):
    """
    Predict movement type for recent GPS data
    """
    try:
        # Get recent GPS records
        cutoff_time = datetime.utcnow() - timedelta(hours=window_hours)
        gps_records = db.query(GPSRecord).filter(
            GPSRecord.user_id == user_id,
            GPSRecord.timestamp >= cutoff_time
        ).order_by(GPSRecord.timestamp).all()
        
        if not gps_records:
            raise HTTPException(
                status_code=404,
                detail=f"No GPS records found in the last {window_hours} hours"
            )
        
        # Make predictions
        predictions = movement_classifier.predict_batch(gps_records)
        
        # Store predictions
        prediction_records = []
        for gps_record, pred in zip(gps_records, predictions):
            movement_pred = MovementPrediction(
                gps_record_id=gps_record.id,
                timestamp=datetime.utcnow(),
                movement_type=pred['type'],
                confidence=pred['confidence'],
                speed_avg=pred.get('speed_avg'),
                acceleration=pred.get('acceleration'),
                distance_traveled=pred.get('distance')
            )
            db.add(movement_pred)
            prediction_records.append(movement_pred)
        
        db.commit()
        
        return {
            "status": "success",
            "predictions": len(predictions),
            "user_id": user_id,
            "results": predictions
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/mental-health/{user_id}")
async def predict_mental_health(
    user_id: str,
    date: Optional[datetime] = None,
    db: Session = Depends(get_db)
):
    """
    Predict mental health scores based on GPS and environmental data
    """
    try:
        target_date = date or datetime.utcnow().date()
        start_time = datetime.combine(target_date, datetime.min.time())
        end_time = datetime.combine(target_date, datetime.max.time())
        
        # Get GPS records for the day
        gps_records = db.query(GPSRecord).filter(
            GPSRecord.user_id == user_id,
            GPSRecord.timestamp >= start_time,
            GPSRecord.timestamp <= end_time
        ).all()
        
        if not gps_records:
            raise HTTPException(
                status_code=404,
                detail=f"No GPS records found for date {target_date}"
            )
        
        # Make prediction
        prediction = mental_health_predictor.predict(user_id, gps_records, db)
        
        # Store prediction
        health_score = MentalHealthScore(
            user_id=user_id,
            date=start_time,
            timestamp=datetime.utcnow(),
            mood_score=prediction.get('mood_score'),
            stress_score=prediction.get('stress_score'),
            anxiety_score=prediction.get('anxiety_score'),
            overall_score=prediction.get('overall_score'),
            prediction_confidence=prediction.get('confidence'),
            behavioral_summary=prediction.get('summary'),
            movement_diversity=prediction.get('movement_diversity'),
            location_entropy=prediction.get('location_entropy'),
            environmental_exposure=prediction.get('environmental_exposure')
        )
        
        db.add(health_score)
        db.commit()
        db.refresh(health_score)
        
        return {
            "status": "success",
            "user_id": user_id,
            "date": target_date,
            "prediction": prediction
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/movement-history/{user_id}", response_model=List[MovementPredictionResponse])
async def get_movement_history(
    user_id: str,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get movement prediction history"""
    predictions = db.query(MovementPrediction).join(
        GPSRecord
    ).filter(
        GPSRecord.user_id == user_id
    ).order_by(
        MovementPrediction.timestamp.desc()
    ).limit(limit).all()
    
    return predictions

@router.get("/mental-health-history/{user_id}", response_model=List[MentalHealthScoreResponse])
async def get_mental_health_history(
    user_id: str,
    days: int = 30,
    db: Session = Depends(get_db)
):
    """Get mental health score history"""
    cutoff_date = datetime.utcnow() - timedelta(days=days)
    
    scores = db.query(MentalHealthScore).filter(
        MentalHealthScore.user_id == user_id,
        MentalHealthScore.date >= cutoff_date
    ).order_by(
        MentalHealthScore.date.desc()
    ).all()
    
    return scores
