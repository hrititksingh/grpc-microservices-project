import grpc
import sys



from shared_protos import user_pb2
from shared_protos import user_pb2_grpc

def fetch_user(stub, user_id_to_fetch):
    print(f"--- Asking server for User {user_id_to_fetch} ---")
    try:
        # Send the request to the server
        response = stub.GetUser(user_pb2.UserRequest(user_id=user_id_to_fetch))
        print(f"Response Received: Name: {response.name}, Email: {response.email}\n")
    except grpc.RpcError as e:
        # Catch the gRPC error if the user isn't found
        print(f"Error Received: {e.details()} (Status Code: {e.code()})\n")

def run():
    # Connect to the server
    channel = grpc.insecure_channel('localhost:50051')
    stub = user_pb2_grpc.UserServiceStub(channel)

    # Test 1: Fetch yourself
    fetch_user(stub, 1)

    # Test 2: Fetch Alice
    fetch_user(stub, 2)

    # Test 3: Fetch a user that doesn't exist in our Fake DB
    fetch_user(stub, 99)

if __name__ == '__main__':
    run()