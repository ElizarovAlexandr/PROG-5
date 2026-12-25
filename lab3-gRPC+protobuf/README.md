# Лабораторная работа 3. gRPC, protobuf и Docker

Выполнил Елизаров Александр.

## Цель работы

В этой работе я попробовал несколько способов связи между программами. Сначала сделал простые примеры gRPC и protobuf, потом собрал два связанных сервиса — `recommendations` и `marketplace` — в Docker Compose.

## Основные папки

- `grpc_practice/protos` — файлы с описанием сообщений и сервисов `.proto`
- `grpc_practice/*_pb2.py` — код сообщений, сгенерированный из protobuf
- `grpc_practice/*_pb2_grpc.py` — классы клиента и сервера gRPC
- `grpc_practice/greeter_server.py` и `greeter_client.py` — простая демонстрация
- `grpc_practice/library` — пример сервиса библиотеки
- `grpc_practice/microservices/recommendations` — gRPC-сервис рекомендаций
- `grpc_practice/microservices/marketplace` — HTTP-сервис с главной страницей
- `grpc_practice/microservices/compose.yaml` — запуск двух контейнеров
- `images` — скриншоты выполнения

## Как работает protobuf

В `.proto` я описываю структуру сообщения и методы сервиса. Например, у запроса рекомендации есть идентификатор пользователя, категория и максимальное количество книг. После этого `grpcio-tools` генерирует Python-файлы. Вручную редактировать сгенерированные файлы неудобно, поэтому исходным контрактом считается именно `.proto`.

## Запуск простой демонстрации

```powershell
cd lab3-gRPC+protobuf
python -m pip install -r requirements.txt
cd grpc_practice
python greeter_server.py
```

Во втором терминале:

```powershell
cd lab3-gRPC+protobuf\grpc_practice
python greeter_client.py
```

В клиенте создаётся канал, затем Stub отправляет запрос серверу и получает ответ. Внешне это похоже на вызов обычного метода, но фактически вызов уходит в другой процесс.

## Запуск микросервисов через Docker

```powershell
cd lab3-gRPC+protobuf\grpc_practice\microservices
docker compose up --build
```

После запуска проверка выполняется в браузере:

```text
http://127.0.0.1:8000/
http://127.0.0.1:8000/api/v1/recommendations?user_id=1&category=mystery&max_results=3
```

Остановить контейнеры можно так:

```powershell
docker compose down
```

## Схема работы сервисов

Пользователь открывает HTTP-адрес `marketplace`. Marketplace принимает запрос, создаёт protobuf-сообщение `RecommendationRequest` и вызывает метод `Recommend` у сервиса `recommendations` по gRPC. Recommendations выбирает книги и возвращает `RecommendationResponse`. Marketplace преобразует ответ в JSON или HTML.

В Docker Compose имя `recommendations` используется как сетевой адрес второго контейнера. Поэтому в переменной `RECOMMENDATIONS_HOST` не используется `localhost`.

## Проверка ошибок

Если категория не передана или число книг меньше единицы, сервис возвращает ошибку protobuf/gRPC со статусом `INVALID_ARGUMENT`. Marketplace переводит её в HTTP 400. Если сервис рекомендаций выключен, marketplace отвечает HTTP 503.

## Вывод

Я разобрался, как из одного `.proto` получается код для клиента и сервера, и как два сервиса могут общаться по gRPC. Docker Compose удобен тем, что одной командой создаёт сеть и запускает оба контейнера.

[Подробный отчёт](REPORT.md)

