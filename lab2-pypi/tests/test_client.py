import requests
import pytest
from prog5_weather import WeatherClient, WeatherError


class Response:
    def __init__(self, payload, status=200): self.payload, self.status = payload, status
    def raise_for_status(self):
        if self.status >= 400: raise requests.HTTPError(str(self.status))
    def json(self): return self.payload


class Session:
    def __init__(self, response): self.response, self.calls = response, []
    def get(self, url, **kwargs): self.calls.append((url, kwargs)); return self.response


def test_current_parses_response():
    session = Session(Response({"latitude": 55.75, "longitude": 37.62, "current": {
        "time": "2026-12-24T12:00", "temperature_2m": -4.5,
        "wind_speed_10m": 3.2, "weather_code": 3}}))
    result = WeatherClient(session=session).current(55.75, 37.62)
    assert result.temperature == -4.5
    assert session.calls[0][1]["timeout"] == 10.0


def test_forecast_rejects_bad_days():
    with pytest.raises(ValueError): WeatherClient().forecast(55.75, 37.62, 17)


def test_api_error_becomes_weather_error():
    with pytest.raises(WeatherError): WeatherClient(session=Session(Response({}, 500))).current(1, 2)
