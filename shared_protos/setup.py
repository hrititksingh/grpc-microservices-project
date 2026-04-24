from setuptools import setup, find_packages

setup(
    name='shared-grpc-protos',
    version='0.1.0',
    description='Shared gRPC protos for microservices',
    packages=find_packages(),
    install_requires=[
        'grpcio>=1.50.0',
        'grpcio-tools>=1.50.0',
        'protobuf>=4.21.0'
    ],
)