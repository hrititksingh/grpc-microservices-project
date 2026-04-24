import grpc
from concurrent import futures
import time

from shared_protos import user_pb2
from shared_protos import user_pb2_grpc

# --- 1. Our Fake Database ---
# A simple dictionary to simulate database records.
FAKE_DB = {
    1: {"name": "Hritik Singh", "email": "hritik@example.com"},
    2: {"name": "Alice Smith", "email": "alice@example.com"},
    3: {"name": "Marcus Johnson", "email": "marcus.j@example.com"}
}

class UserService(user_pb2_grpc.UserServiceServicer):

    def GetUser(self, request, context):
        # --- 2. Print logs in the server ---
        print(f"\n[SERVER LOG] 🟢 Incoming request for user_id: {request.user_id}")

        # Check if the requested user_id exists in our fake DB
        user_data = FAKE_DB.get(request.user_id)

        if user_data:
            # If the user exists, log a success message
            print(f"[SERVER LOG] ✅ User found: {user_data['name']}")
            
            # --- 3. Change name/email dynamically ---
            return user_pb2.UserResponse(
                user_id=request.user_id,
                name=user_data["name"],
                email=user_data["email"]
            )
        else:
            # If the user does not exist, log a warning
            print(f"[SERVER LOG] ❌ User {request.user_id} not found in database.")
            
            # Return a formal gRPC error to the client
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details(f"User with ID {request.user_id} does not exist.")
            return user_pb2.UserResponse()

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("🚀 Server running on port 50051... Waiting for requests.")
    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)

if __name__ == "__main__":
    serve()