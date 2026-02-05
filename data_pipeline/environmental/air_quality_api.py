"""
Air Quality data API integration using OpenAQ
"""

import aiohttp
import asyncio
from typing import Dict, Optional
from backend.config import settings

class AirQualityAPI:
    """Interface to OpenAQ Air Quality API"""
    
    def __init__(self):
        self.api_key = settings.OPENAQ_API_KEY
        self.base_url = "https://api.openaq.org/v2"
    
    async def get_air_quality(self, latitude: float, longitude: float, radius: int = 10000) -> Dict:
        """
        Get air quality data for a location
        
        Args:
            latitude: Latitude coordinate
            longitude: Longitude coordinate
            radius: Search radius in meters (default 10km)
        
        Returns:
            dict: Air quality data including PM2.5, PM10, AQI, etc.
        """
        # Demo mode - return synthetic data if no API key
        if self.api_key == "demo_key":
            return self._get_demo_air_quality()
        
        url = f"{self.base_url}/latest"
        params = {
            'coordinates': f"{latitude},{longitude}",
            'radius': radius,
            'limit': 1
        }
        
        headers = {}
        if self.api_key != "demo_key":
            headers['X-API-Key'] = self.api_key
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, headers=headers) as response:
                    if response.status == 200:
                        data = await response.json()
                        return self._parse_air_quality_data(data)
                    else:
                        print(f"Air Quality API error: {response.status}")
                        return self._get_demo_air_quality()
        except Exception as e:
            print(f"Error fetching air quality data: {e}")
            return self._get_demo_air_quality()
    
    def _parse_air_quality_data(self, data: Dict) -> Dict:
        """Parse OpenAQ API response"""
        try:
            if not data.get('results'):
                return self._get_demo_air_quality()
            
            result = data['results'][0]
            measurements = {m['parameter']: m['value'] for m in result.get('measurements', [])}
            
            pm25 = measurements.get('pm25', 0)
            pm10 = measurements.get('pm10', 0)
            
            # Calculate AQI (simplified US EPA formula)
            aqi = self._calculate_aqi(pm25, pm10)
            
            return {
                'pm25': pm25,
                'pm10': pm10,
                'aqi': aqi,
                'location': result.get('location'),
                'city': result.get('city'),
                'country': result.get('country')
            }
        except Exception as e:
            print(f"Error parsing air quality data: {e}")
            return self._get_demo_air_quality()
    
    def _calculate_aqi(self, pm25: float, pm10: float) -> int:
        """
        Calculate Air Quality Index (simplified EPA formula)
        """
        if pm25 is None:
            return 0
        
        # Simplified AQI breakpoints for PM2.5
        if pm25 <= 12.0:
            return int((50 / 12.0) * pm25)
        elif pm25 <= 35.4:
            return int(50 + ((100 - 50) / (35.4 - 12.1)) * (pm25 - 12.1))
        elif pm25 <= 55.4:
            return int(100 + ((150 - 100) / (55.4 - 35.5)) * (pm25 - 35.5))
        elif pm25 <= 150.4:
            return int(150 + ((200 - 150) / (150.4 - 55.5)) * (pm25 - 55.5))
        elif pm25 <= 250.4:
            return int(200 + ((300 - 200) / (250.4 - 150.5)) * (pm25 - 150.5))
        else:
            return int(300 + ((500 - 300) / (500.4 - 250.5)) * (pm25 - 250.5))
    
    def _get_demo_air_quality(self) -> Dict:
        """Return demo air quality data"""
        import random
        pm25 = random.uniform(5, 50)
        pm10 = random.uniform(10, 80)
        return {
            'pm25': pm25,
            'pm10': pm10,
            'aqi': self._calculate_aqi(pm25, pm10),
            'location': 'Demo Location',
            'city': 'Demo City',
            'country': 'US'
        }
    
    def get_aqi_category(self, aqi: int) -> str:
        """Get AQI category description"""
        if aqi <= 50:
            return "Good"
        elif aqi <= 100:
            return "Moderate"
        elif aqi <= 150:
            return "Unhealthy for Sensitive Groups"
        elif aqi <= 200:
            return "Unhealthy"
        elif aqi <= 300:
            return "Very Unhealthy"
        else:
            return "Hazardous"
