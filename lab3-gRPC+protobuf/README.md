# Лабораторная работа № 3. gRPC и Protocol Buffers

Практическая работа с gRPC и protobuf, выполненная локально на Python. В `grpc_practice` находятся `.proto`-контракты, сгенерированные файлы Python, клиенты и серверы. Реализованы unary-вызовы `Greeter`, потоковые методы `Stats`, а также `LibraryService` с кодами ошибок, дедлайнами, metadata и reflection.

## Установка

```bash
python -m pip install -r requirements.txt
```

## Запуск Greeter

В первом терминале:

```bash
cd grpc_practice
python greeter_server.py
```

Во втором терминале выполните `python greeter_client.py`. Остальные демонстрации запускаются из этого же каталога через `stats_server.py`, `stats_client.py`, `library_server.py` и `library_client.py`.

Исходные контракты лежат в `grpc_practice/protos`, иллюстрации выполнения — в `images`, ноутбук из задания сохранен рядом с README.

Ссылка на репозиторий: https://github.com/ElizarovAlexandr/PROG-5/tree/main/lab3-gRPC%2Bprotobuf

## Docker

В исходном примере сохранены материалы Docker и упражнения по protobuf. Они приведены к локальному запуску, указанному в задании.
