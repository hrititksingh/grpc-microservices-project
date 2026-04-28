FROM python:3.10-slim
WORKDIR /app

# Copy and install the shared library first
COPY shared_protos/ /app/shared_protos/
RUN pip install -e /app/shared_protos

# Copy the service code
COPY user_service/ /app/user_service/
WORKDIR /app/user_service

# Run the server
CMD ["python", "server.py"]