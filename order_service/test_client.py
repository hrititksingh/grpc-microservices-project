import grpc
from shared_protos import order_pb2
from shared_protos import order_pb2_grpc

channel = grpc.insecure_channel('localhost:50052')
stub = order_pb2_grpc.OrderServiceStub(channel)

response = stub.CreateOrder(
    order_pb2.OrderRequest(user_id=1, product="Laptop")
)

print(response)