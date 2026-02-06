"""
Weather Tool Module
Handles all interactions with the OpenWeatherMap API.
No LLM logic - pure API integration.
"""

import os
import requests
from typing import Dict
from dotenv import load_dotenv

load_dotenv()


class WeatherTool:
    """
    OpenWeatherMap API integration for fetching current weather.
    """
    
    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
    
    @staticmethod
    def get_weather(city: str) -> Dict[str, any]:
        """
        Get current weather for a city.
        
        Args:
            city: City name (e.g., "Bangalore", "New York")
        
        Returns:
            Dictionary with temperature, condition, city, humidity
        
        Example:
            weather = WeatherTool.get_weather("Bangalore")
        """
        try:
            # Get API key from environment
            api_key = os.getenv("OPENWEATHER_API_KEY")
            if not api_key:
                return {
                    "error": "OPENWEATHER_API_KEY not found in environment",
                    "city": city
                }
            
            # Build API request
            params = {
                "q": city,
                "appid": api_key,
                "units": "metric"  # Celsius
            }
            
            # Make API request
            response = requests.get(
                WeatherTool.BASE_URL,
                params=params,
                timeout=10
            )
            response.raise_for_status()
            
            data = response.json()
            
            # Extract relevant information
            return {
                "city": data.get("name", city),
                "temperature": round(data["main"]["temp"], 1),
                "feels_like": round(data["main"]["feels_like"], 1),
                "condition": data["weather"][0]["description"].title(),
                "humidity": data["main"]["humidity"],
                "wind_speed": data["wind"]["speed"]
            }
        
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                return {
                    "error": f"City '{city}' not found",
                    "city": city
                }
            return {
                "error": f"Weather API HTTP error: {str(e)}",
                "city": city
            }
        
        except requests.exceptions.RequestException as e:
            return {
                "error": f"Weather API request failed: {str(e)}",
                "city": city
            }
        
        except Exception as e:
            return {
                "error": f"Unexpected error in Weather tool: {str(e)}",
                "city": city
            }
