# Лабораторная работа 2. Пакет для Open-Meteo

Выполнил Елизаров Александр.

## Цель работы

Нужно было переделать погодный проект в нормальный устанавливаемый пакет Python и опубликовать его в тестовом репозитории TestPyPI. Для API выбран Open-Meteo, потому что для учебного запуска ему не нужен отдельный ключ.

## Ссылка на пакет

[prog5-open-weather-elizarov на TestPyPI](https://test.pypi.org/project/prog5-open-weather-elizarov/0.1.0/)

[Исходный код на GitHub](https://github.com/ElizarovAlexandr/PROG-5/tree/main/lab2-pypi)

## Структура

- `pyproject.toml` — название пакета, версия, зависимости и настройки сборки
- `src/prog5_weather/client.py` — класс `WeatherClient` и запросы к API
- `src/prog5_weather/models.py` — модели ответа
- `src/prog5_weather/__init__.py` — то, что доступно после импорта пакета
- `tests/` — тесты клиента
- `dist/` — собранные файлы wheel и sdist

## Пример использования

```python
from prog5_weather import WeatherClient

weather = WeatherClient()
current = weather.current(55.75, 37.62)
print(current.temperature)
print(current.wind_speed)

forecast = weather.forecast(55.75, 37.62, days=3)
print(forecast.daily)
```

## Как проверить локально

```powershell
cd lab2-pypi
python -m pip install -e .
python -m pip install pytest build twine
python -m pytest
python -m build
```

После сборки в `dist` появляются два формата пакета. Wheel устанавливается быстрее, а sdist содержит исходный архив.

## Публикация в TestPyPI

```powershell
python -m twine upload --repository-url https://test.pypi.org/legacy/ dist/*
```

При запросе пароля нужно вставлять API-токен TestPyPI. Логин для токена обычно указывается как `__token__`. Сам токен в репозиторий не добавлял.

Для установки из тестового репозитория:

```powershell
python -m pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple prog5-open-weather-elizarov
```

## Вывод

В результате проект стал обычным Python-пакетом, который можно установить через `pip`. Метаданные вынесены в `pyproject.toml`, код отделён от тестов, а готовые архивы опубликованы в TestPyPI.
