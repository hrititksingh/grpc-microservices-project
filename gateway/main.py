from fastapi import FastAPI
import grpc

from shared_protos import user_pb2
from shared_protos import user_pb2_grpc

app = FastAPI()

# Create gRPC channel
channel = grpc.insecure_channel('127.0.0.1:50051')
stub = user_pb2_grpc.UserServiceStub(channel)


@app.get("/user/{user_id}")
def get_user(user_id: int):
    try:
        response = stub.GetUser(
            user_pb2.UserRequest(user_id=user_id)
        )

        return {
            "user_id": response.user_id,
            "name": response.name,
            "email": response.email
        }

    except Exception as e:
        return {"error": str(e)}