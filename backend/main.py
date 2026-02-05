"""
FastAPI Backend for GPS-Based Mental Health Prediction System
"""

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
from datetime import datetime

from api.gps_routes import router as gps_router
from api.prediction_routes import router as prediction_router
from api.environmental_routes import router as environmental_router
from database.db_setup import init_db

# Initialize FastAPI app
app = FastAPI(
    title="GPS Mental Health Prediction API",
    description="API for GPS data integration, movement classification, and mental health prediction",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database
@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    init_db()
    print("✓ Database initialized")

# Health check endpoint
@app.get("/")
async def root():
    """Root endpoint - API health check"""
    return {
        "status": "healthy",
        "message": "GPS Mental Health Prediction API",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "database": "connected",
        "timestamp": datetime.now().isoformat()
    }

# Include routers
app.include_router(gps_router, prefix="/api/gps", tags=["GPS"])
app.include_router(prediction_router, prefix="/api/prediction", tags=["Prediction"])
app.include_router(environmental_router, prefix="/api/environmental", tags=["Environmental"])

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
