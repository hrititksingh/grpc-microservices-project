from fastapi import FastAPI
import grpc

from shared_protos import user_pb2
from shared_protos import user_pb2_grpc

app = FastAPI()

# Create gRPC channel
user_channel = grpc.insecure_channel('user_service:50051')
user_stub = user_pb2_grpc.UserServiceStub(user_channel)

from shared_protos import order_pb2
from shared_protos import order_pb2_grpc

order_channel = grpc.insecure_channel('order_service:50052')
order_stub = order_pb2_grpc.OrderServiceStub(order_channel)

@app.get("/user/{user_id}")
def get_user(user_id: int):
    try:
        response = user_stub.GetUser(
            user_pb2.UserRequest(user_id=user_id)
        )

        return {
            "user_id": response.user_id,
            "name": response.name,
            "email": response.email
        }

    except Exception as e:
        return {"error": str(e)}
    
@app.get("/order/{user_id}/{product}")
def create_order(user_id: int, product: str):
    try:
        # Call the Order Service via gRPC
        response = order_stub.CreateOrder(
            order_pb2.OrderRequest(user_id=user_id, product=product)
        )

        return {
            "order_id": response.order_id,
            "status": response.status,
            "message": response.message
        }

    except Exception as e:
        return {"error": str(e)}