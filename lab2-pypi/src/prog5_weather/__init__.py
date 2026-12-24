"""Клиент Open-Meteo API."""
from .client import WeatherClient, WeatherError
from .models import CurrentWeather, WeatherForecast

__all__ = ["WeatherClient", "WeatherError", "CurrentWeather", "WeatherForecast"]
__version__ = "0.1.0"
