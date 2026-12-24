from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass(frozen=True)
class CurrentWeather:
    latitude: float
    longitude: float
    temperature: float
    wind_speed: float
    weather_code: int
    observed_at: datetime


@dataclass(frozen=True)
class WeatherForecast:
    latitude: float
    longitude: float
    timezone: str
    daily: dict[str, list[Any]]
