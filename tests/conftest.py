"""
Pytest configuration and fixtures
"""

import pytest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

@pytest.fixture
def sample_gps_data():
    """Sample GPS data for testing"""
    return {
        'user_id': 'test_user',
        'latitude': 34.0522,
        'longitude': -118.2437,
        'altitude': 50.0,
        'accuracy': 10.0,
        'speed': 1.5,
        'bearing': 180.0
    }

@pytest.fixture
def sample_gps_records():
    """Sample GPS records list for testing"""
    from datetime import datetime, timedelta
    records = []
    base_time = datetime.now()
    
    for i in range(10):
        records.append({
            'timestamp': base_time + timedelta(minutes=i),
            'latitude': 34.0522 + i * 0.0001,
            'longitude': -118.2437 + i * 0.0001,
            'speed': 1.5,
            'distance': 100.0
        })
    
    return records
