"""
Weather data API integration using OpenWeatherMap
"""

import aiohttp
import asyncio
from typing import Dict, Optional
from backend.config import settings

class WeatherAPI:
    """Interface to OpenWeatherMap API"""
    
    def __init__(self):
        self.api_key = settings.OPENWEATHER_API_KEY
        self.base_url = "https://api.openweathermap.org/data/2.5"
    
    async def get_weather(self, latitude: float, longitude: float) -> Dict:
        """
        Get current weather data for a location
        
        Returns:
            dict: Weather data including temperature, humidity, pressure, etc.
        """
        # Demo mode - return synthetic data if no API key
        if self.api_key == "demo_key":
            return self._get_demo_weather()
        
        url = f"{self.base_url}/weather"
        params = {
            'lat': latitude,
            'lon': longitude,
            'appid': self.api_key,
            'units': 'metric'
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        return self._parse_weather_data(data)
                    else:
                        print(f"Weather API error: {response.status}")
                        return self._get_demo_weather()
        except Exception as e:
            print(f"Error fetching weather data: {e}")
            return self._get_demo_weather()
    
    def _parse_weather_data(self, data: Dict) -> Dict:
        """Parse OpenWeatherMap API response"""
        try:
            return {
                'temperature': data['main']['temp'],
                'feels_like': data['main']['feels_like'],
                'humidity': data['main']['humidity'],
                'pressure': data['main']['pressure'],
                'condition': data['weather'][0]['main'],
                'description': data['weather'][0]['description'],
                'wind_speed': data['wind']['speed'],
                'clouds': data['clouds']['all']
            }
        except KeyError as e:
            print(f"Error parsing weather data: {e}")
            return self._get_demo_weather()
    
    def _get_demo_weather(self) -> Dict:
        """Return demo weather data"""
        import random
        return {
            'temperature': random.uniform(15, 30),
            'feels_like': random.uniform(15, 30),
            'humidity': random.uniform(30, 80),
            'pressure': random.uniform(1000, 1020),
            'condition': random.choice(['Clear', 'Clouds', 'Rain']),
            'description': 'Demo weather data',
            'wind_speed': random.uniform(0, 10),
            'clouds': random.uniform(0, 100)
        }
    
    async def get_forecast(self, latitude: float, longitude: float, days: int = 5) -> Dict:
        """Get weather forecast"""
        if self.api_key == "demo_key":
            return {'forecast': [self._get_demo_weather() for _ in range(days)]}
        
        url = f"{self.base_url}/forecast"
        params = {
            'lat': latitude,
            'lon': longitude,
            'appid': self.api_key,
            'units': 'metric',
            'cnt': days * 8  # 3-hour intervals
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        return {'forecast': [self._parse_weather_data(item) for item in data['list']]}
                    else:
                        return {'forecast': [self._get_demo_weather() for _ in range(days)]}
        except Exception as e:
            print(f"Error fetching forecast: {e}")
            return {'forecast': [self._get_demo_weather() for _ in range(days)]}
