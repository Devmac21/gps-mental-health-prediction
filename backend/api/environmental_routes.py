"""
Environmental data API routes
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

from database.db_setup import get_db
from database.models import EnvironmentalData, GPSRecord
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data_pipeline.environmental.weather_api import WeatherAPI
from data_pipeline.environmental.air_quality_api import AirQualityAPI

router = APIRouter()
weather_api = WeatherAPI()
air_quality_api = AirQualityAPI()

class EnvironmentalDataResponse(BaseModel):
    id: int
    gps_record_id: int
    timestamp: datetime
    temperature: Optional[float]
    humidity: Optional[float]
    weather_condition: Optional[str]
    pm25: Optional[float]
    aqi: Optional[int]
    
    class Config:
        from_attributes = True

@router.post("/fetch/{gps_record_id}")
async def fetch_environmental_data(
    gps_record_id: int,
    db: Session = Depends(get_db)
):
    """
    Fetch environmental data for a GPS record
    """
    try:
        # Get GPS record
        gps_record = db.query(GPSRecord).filter(
            GPSRecord.id == gps_record_id
        ).first()
        
        if not gps_record:
            raise HTTPException(status_code=404, detail="GPS record not found")
        
        # Fetch weather data
        weather_data = await weather_api.get_weather(
            gps_record.latitude,
            gps_record.longitude
        )
        
        # Fetch air quality data
        air_quality_data = await air_quality_api.get_air_quality(
            gps_record.latitude,
            gps_record.longitude
        )
        
        # Create environmental record
        env_data = EnvironmentalData(
            gps_record_id=gps_record_id,
            timestamp=datetime.utcnow(),
            temperature=weather_data.get('temperature'),
            humidity=weather_data.get('humidity'),
            pressure=weather_data.get('pressure'),
            weather_condition=weather_data.get('condition'),
            pm25=air_quality_data.get('pm25'),
            pm10=air_quality_data.get('pm10'),
            aqi=air_quality_data.get('aqi')
        )
        
        db.add(env_data)
        db.commit()
        db.refresh(env_data)
        
        return {
            "status": "success",
            "data": env_data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/batch-fetch/{user_id}")
async def batch_fetch_environmental_data(
    user_id: str,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Fetch environmental data for all GPS records of a user
    """
    try:
        # Get GPS records without environmental data
        gps_records = db.query(GPSRecord).filter(
            GPSRecord.user_id == user_id,
            ~GPSRecord.environmental_data.any()
        ).limit(limit).all()
        
        records_processed = 0
        
        for gps_record in gps_records:
            try:
                # Fetch weather data
                weather_data = await weather_api.get_weather(
                    gps_record.latitude,
                    gps_record.longitude
                )
                
                # Fetch air quality data
                air_quality_data = await air_quality_api.get_air_quality(
                    gps_record.latitude,
                    gps_record.longitude
                )
                
                # Create environmental record
                env_data = EnvironmentalData(
                    gps_record_id=gps_record.id,
                    timestamp=datetime.utcnow(),
                    temperature=weather_data.get('temperature'),
                    humidity=weather_data.get('humidity'),
                    pressure=weather_data.get('pressure'),
                    weather_condition=weather_data.get('condition'),
                    pm25=air_quality_data.get('pm25'),
                    pm10=air_quality_data.get('pm10'),
                    aqi=air_quality_data.get('aqi')
                )
                
                db.add(env_data)
                records_processed += 1
                
            except Exception as e:
                print(f"Error processing record {gps_record.id}: {e}")
                continue
        
        db.commit()
        
        return {
            "status": "success",
            "records_processed": records_processed,
            "user_id": user_id
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/data/{gps_record_id}", response_model=EnvironmentalDataResponse)
async def get_environmental_data(
    gps_record_id: int,
    db: Session = Depends(get_db)
):
    """Get environmental data for a GPS record"""
    env_data = db.query(EnvironmentalData).filter(
        EnvironmentalData.gps_record_id == gps_record_id
    ).first()
    
    if not env_data:
        raise HTTPException(status_code=404, detail="Environmental data not found")
    
    return env_data
