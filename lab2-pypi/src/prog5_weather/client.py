"""Удобный клиент публичного Open-Meteo API."""
from datetime import datetime
from typing import Any

import requests

from .models import CurrentWeather, WeatherForecast


class WeatherError(RuntimeError):
    """Ошибка запроса или ответа погодного API."""


class WeatherClient:
    BASE_URL = "https://api.open-meteo.com/v1/forecast"

    def __init__(self, *, timeout: float = 10.0, session: requests.Session | None = None):
        self.timeout = timeout
        self.session = session or requests.Session()

    def _get(self, params: dict[str, Any]) -> dict[str, Any]:
        try:
            response = self.session.get(self.BASE_URL, params=params, timeout=self.timeout)
            response.raise_for_status()
            payload = response.json()
        except (requests.RequestException, ValueError) as error:
            raise WeatherError(f"Не удалось получить данные о погоде: {error}") from error
        if not isinstance(payload, dict):
            raise WeatherError("API вернул неожиданный формат ответа")
        return payload

    def current(self, latitude: float, longitude: float) -> CurrentWeather:
        payload = self._get({"latitude": latitude, "longitude": longitude,
                             "current": "temperature_2m,wind_speed_10m,weather_code",
                             "timezone": "auto"})
        current = payload.get("current", {})
        try:
            return CurrentWeather(float(payload["latitude"]), float(payload["longitude"]),
                float(current["temperature_2m"]), float(current["wind_speed_10m"]),
                int(current["weather_code"]), datetime.fromisoformat(current["time"]))
        except (KeyError, TypeError, ValueError) as error:
            raise WeatherError("В ответе отсутствуют текущие погодные данные") from error

    def forecast(self, latitude: float, longitude: float, days: int = 3) -> WeatherForecast:
        if not 1 <= days <= 16:
            raise ValueError("days должен быть от 1 до 16")
        payload = self._get({"latitude": latitude, "longitude": longitude,
                             "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
                             "forecast_days": days, "timezone": "auto"})
        daily = payload.get("daily")
        if not isinstance(daily, dict):
            raise WeatherError("В ответе отсутствует прогноз")
        return WeatherForecast(float(payload["latitude"]), float(payload["longitude"]),
                               str(payload.get("timezone", "UTC")), daily)
