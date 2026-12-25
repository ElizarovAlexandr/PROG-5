"""Демонстрация ошибки: в метод передано сообщение ответа вместо сообщения запроса."""
import grpc
import helloworld_pb2
import helloworld_pb2_grpc

with grpc.insecure_channel("localhost:50051") as channel:
    stub = helloworld_pb2_grpc.GreeterStub(channel)
                                                                               
    wrong = stub.SayMyName(helloworld_pb2.MyNameReply(message="Heisenberg"), timeout=5)
    print(wrong.message)
