"""
GPS data API routes
"""

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime
import pandas as pd
import io

from backend.database.db_setup import get_db
from backend.database.models import GPSRecord
from backend.utils.gps_processor import GPSProcessor

router = APIRouter()
gps_processor = GPSProcessor()

# Pydantic models
class GPSRecordCreate(BaseModel):
    user_id: str
    latitude: float
    longitude: float
    altitude: Optional[float] = None
    accuracy: Optional[float] = None
    speed: Optional[float] = None
    bearing: Optional[float] = None
    timestamp: Optional[datetime] = None

class GPSRecordResponse(BaseModel):
    id: int
    user_id: str
    latitude: float
    longitude: float
    timestamp: datetime
    place_category: Optional[str]
    location_entropy: Optional[float]
    
    class Config:
        from_attributes = True

@router.post("/upload", response_model=dict)
async def upload_gps_data(
    user_id: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Upload GPS data from CSV file
    Expected columns: timestamp, latitude, longitude, [optional: altitude, accuracy, speed, bearing]
    """
    try:
        contents = await file.read()
        df = pd.read_csv(io.StringIO(contents.decode('utf-8')))
        
        # Validate required columns
        required_cols = ['timestamp', 'latitude', 'longitude']
        if not all(col in df.columns for col in required_cols):
            raise HTTPException(
                status_code=400,
                detail=f"CSV must contain columns: {required_cols}"
            )
        
        # Process and store GPS records
        records_created = 0
        for _, row in df.iterrows():
            gps_record = GPSRecord(
                user_id=user_id,
                timestamp=pd.to_datetime(row['timestamp']),
                latitude=row['latitude'],
                longitude=row['longitude'],
                altitude=row.get('altitude'),
                accuracy=row.get('accuracy'),
                speed=row.get('speed'),
                bearing=row.get('bearing')
            )
            
            # Calculate derived features
            gps_record.place_category = gps_processor.classify_place(
                row['latitude'], row['longitude']
            )
            
            db.add(gps_record)
            records_created += 1
        
        db.commit()
        
        return {
            "status": "success",
            "records_created": records_created,
            "user_id": user_id
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/record", response_model=GPSRecordResponse)
async def create_gps_record(
    record: GPSRecordCreate,
    db: Session = Depends(get_db)
):
    """Create a single GPS record"""
    try:
        gps_record = GPSRecord(
            user_id=record.user_id,
            timestamp=record.timestamp or datetime.utcnow(),
            latitude=record.latitude,
            longitude=record.longitude,
            altitude=record.altitude,
            accuracy=record.accuracy,
            speed=record.speed,
            bearing=record.bearing
        )
        
        # Calculate derived features
        gps_record.place_category = gps_processor.classify_place(
            record.latitude, record.longitude
        )
        
        db.add(gps_record)
        db.commit()
        db.refresh(gps_record)
        
        return gps_record
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/records/{user_id}", response_model=List[GPSRecordResponse])
async def get_user_gps_records(
    user_id: str,
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    """Get GPS records for a user"""
    records = db.query(GPSRecord).filter(
        GPSRecord.user_id == user_id
    ).order_by(
        GPSRecord.timestamp.desc()
    ).limit(limit).offset(offset).all()
    
    return records

@router.get("/stats/{user_id}")
async def get_gps_stats(
    user_id: str,
    db: Session = Depends(get_db)
):
    """Get GPS statistics for a user"""
    records = db.query(GPSRecord).filter(
        GPSRecord.user_id == user_id
    ).all()
    
    if not records:
        raise HTTPException(status_code=404, detail="No GPS records found")
    
    # Calculate statistics
    stats = gps_processor.calculate_stats(records)
    
    return stats

@router.delete("/records/{user_id}")
async def delete_user_gps_data(
    user_id: str,
    db: Session = Depends(get_db)
):
    """Delete all GPS records for a user"""
    deleted = db.query(GPSRecord).filter(
        GPSRecord.user_id == user_id
    ).delete()
    
    db.commit()
    
    return {
        "status": "success",
        "records_deleted": deleted
    }
