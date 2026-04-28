import grpc
from concurrent import futures
import time

from shared_protos import order_pb2
from shared_protos import order_pb2_grpc
from shared_protos import user_pb2
from shared_protos import user_pb2_grpc

class OrderService(order_pb2_grpc.OrderServiceServicer):

    def __init__(self):
        # FIX 1: Change 'localhost' to the Docker service name 'user_service'
        self.channel = grpc.insecure_channel('user_service:50051')
        self.user_stub = user_pb2_grpc.UserServiceStub(self.channel)

    def CreateOrder(self, request, context):
        print(f"🛒 Creating order for user_id: {request.user_id}")

        try:
            # Attempt to reach the User Service
            user = self.user_stub.GetUser(
                user_pb2.UserRequest(user_id=request.user_id)
            )
        except grpc.RpcError as e:
            # FIX 2: Handle ALL errors so 'user' is never referenced if it fails
            print(f"❌ User Service call failed: {e.code()}")
            
            error_status = "NOT_FOUND" if e.code() == grpc.StatusCode.NOT_FOUND else "UNAVAILABLE"
            msg = "User not found" if error_status == "NOT_FOUND" else "User Service is offline"
            
            return order_pb2.OrderResponse(
                order_id=0,
                status="FAILED",
                message=msg
            )

        # This only runs if the try block succeeded
        return order_pb2.OrderResponse(
            order_id=101,
            status="SUCCESS",
            message=f"Order created for {user.name}"
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    order_pb2_grpc.add_OrderServiceServicer_to_server(OrderService(), server)
    server.add_insecure_port('[::]:50052')
    server.start()
    print("🚀 Order Service running on port 50052")
    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)

if __name__ == "__main__":
    serve()