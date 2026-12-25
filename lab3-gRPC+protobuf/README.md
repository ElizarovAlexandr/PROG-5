# Отчет о проделанной работе

Выполнил Елизаров Александр.

---

## Установка зависимостей

```bash
python -m pip install -r requirements.txt
```

## Greeter

Сначала запустил сервер:

```bash
cd grpc_practice
python greeter_server.py
```

В другом окне запустил клиент:

```bash
python greeter_client.py
```

Клиент создает канал и через GreeterStub отправляет запрос на сервер.

## Protobuf

В папке grpc_practice/protos лежат описания сообщений и сервисов. Из них генерируются файлы *_pb2.py и *_pb2_grpc.py.

```bash
python -m grpc_tools.protoc -I protos --python_out=. --pyi_out=. --grpc_python_out=. protos/helloworld.proto
```

## Docker

### Запуск контейнеров

Recommendations:

![Запуск recommendations](./images/building_recomendations.png)

Marketplace:

![Запуск marketplace](./images/building_marketplace.png)

### Создание сети

Microservices:

![Сеть микросервисов](./images/microservices_network.png)

Recommendation:

![Сеть recommendations](./images/recommendations_network.png)

Marketplace:

![Сеть marketplace](./images/marketplace_network.png)

### Получаем ответ от сервера

![Ответ от сервера](./images/server_response.png)

## Через compose.yaml

```bash
cd grpc_practice/microservices
docker compose build
docker compose up -d
docker compose ps
```

Building with compose:

![Сборка через compose](./images/compose_build.png)

docker compose ps:

![docker compose ps](./images/compose_ps.png)

Other:

![Дополнительная проверка](./images/compose_other.png)

Marketplace доступен по адресу http://127.0.0.1:8000. Он принимает HTTP-запрос и обращается к recommendations по gRPC.

## Упражнения

1. В Greeter добавлен метод Goodbye.
2. Проверен размер бинарной сериализации protobuf.
3. В запрос рекомендаций добавлен фильтр exclude_ids.
4. Проверен потоковый метод AddBooks.
5. Marketplace получил параметр category и переводит INVALID_ARGUMENT в HTTP 400.

## Вывод

В работе я познакомился с protobuf и gRPC, а потом связал сервис рекомендаций с HTTP-сервисом marketplace. Docker Compose запускает оба сервиса в одной сети.
