# prog5-open-weather-elizarov

Учебный пакет для получения текущей погоды и прогноза через публичный API Open-Meteo.

## Установка из TestPyPI

```bash
python -m pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple prog5-open-weather-elizarov
```

## Использование

```python
from prog5_weather import WeatherClient

weather = WeatherClient()
current = weather.current(55.75, 37.62)
print(current.temperature, current.wind_speed, current.observed_at)
print(weather.forecast(55.75, 37.62, days=3).daily)
```

Пакет использует Open-Meteo, поэтому ключ API для учебного запуска не нужен. Тайм-аут настраивается через `WeatherClient(timeout=...)`, ошибки API преобразуются в `WeatherError`.

## Проверка и публикация

```bash
python -m pip install -e . pytest build twine
python -m pytest
python -m build
python -m twine upload --repository testpypi dist/*
```

Исходный код: https://github.com/ElizarovAlexandr/PROG-5/tree/main/lab2-pypi

Лицензия MIT.
