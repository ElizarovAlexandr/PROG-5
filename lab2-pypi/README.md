# Лабораторная работа 2. Публикация пакета в TestPyPI

Выполнил Елизаров Александр.

## Что было сделано

Я преобразовал погодный проект в Python-пакет. Для получения погоды используется открытый сервис Open-Meteo. Ключ API для него не нужен.

## Ссылка

https://test.pypi.org/project/prog5-open-weather-elizarov/0.1.0/

Исходный код:

https://github.com/ElizarovAlexandr/PROG-5/tree/main/lab2-pypi

## Структура пакета

```text
lab2-pypi/
├── pyproject.toml
├── README.md
├── LICENSE
├── src/prog5_weather/
│   ├── __init__.py
│   ├── client.py
│   └── models.py
└── tests/test_client.py
```

## Установка

```bash
pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple prog5-open-weather-elizarov
```

## Использование

```python
from prog5_weather import WeatherClient
weather = WeatherClient()
current = weather.current(55.75, 37.62)
print(current.temperature, current.wind_speed)
forecast = weather.forecast(55.75, 37.62, days=3)
print(forecast.daily)
```

## Сборка

```bash
python -m pip install -e .
python -m pip install pytest build twine
python -m pytest
python -m build
```

В папке `dist` появляются wheel и архив с исходниками.

## Загрузка в TestPyPI

```bash
python -m twine upload --repository-url https://test.pypi.org/legacy/ dist/*
```

При запросе пароля используется API-токен TestPyPI. Токен в репозиторий не добавлялся.

## Вывод

Проект получил структуру устанавливаемого Python-пакета, который можно собрать, установить через pip и опубликовать в тестовом индексе.
