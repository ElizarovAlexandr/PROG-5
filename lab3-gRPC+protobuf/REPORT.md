# Отчёт по ЛР3

## Часть 1. Greeter

Сначала запустил сервер `greeter_server.py`. Он слушает порт и ждёт gRPC-вызовы. В другом терминале запустил `greeter_client.py`. Клиент создал `grpc.insecure_channel`, получил `GreeterStub` и вызвал `SayHello`.

## Часть 2. protobuf

В файле `.proto` описаны сообщения и сервис. Поля имеют номера, например `string name = 1`. Эти номера используются при бинарной сериализации, поэтому после публикации схемы их лучше не менять.

Команда генерации выглядит так:

```powershell
python -m grpc_tools.protoc -I protos --python_out=. --pyi_out=. --grpc_python_out=. protos/helloworld.proto
```

В итоге появляются файлы `*_pb2.py` с классами сообщений и `*_pb2_grpc.py` со Stub и базовым классом сервера.

## Часть 3. Сервис рекомендаций

Сервис хранит небольшой словарь книг по категориям. Метод `Recommend` получает запрос, проверяет параметры и возвращает случайную выборку. Если параметр неправильный, вызывается `context.abort` с кодом `INVALID_ARGUMENT`.

## Часть 4. Marketplace

Marketplace сделан на FastAPI. Главная страница возвращает HTML, а адрес `/api/v1/recommendations` возвращает список книг. Внутри приложение создаёт асинхронный gRPC-канал и обращается к recommendations.

## Часть 5. Docker Compose

В `compose.yaml` описаны два сервиса. Для каждого есть Dockerfile. Первый контейнер слушает порт 50051 внутри сети Compose. Второй контейнер доступен с компьютера по адресу `127.0.0.1:8000`.

Использовал команды:

```powershell
docker compose build
docker compose up -d
docker compose ps
curl http://127.0.0.1:8000/api/v1/recommendations?user_id=1^&category=mystery^&max_results=3
docker compose down
```

## Результат

На странице marketplace отображается список рекомендованных книг. В `docker compose ps` оба контейнера имеют состояние running. Через API можно менять категорию и количество результатов.

## Итог

В работе я получил связку из HTTP-приложения и gRPC-сервиса. Protobuf задаёт общий формат данных, gRPC отвечает за вызов методов, а Docker Compose запускает всё вместе.
