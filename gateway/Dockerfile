FROM python:3.10-slim
WORKDIR /app

COPY shared_protos/ /app/shared_protos/
RUN pip install -e /app/shared_protos

# The gateway needs the FastAPI web packages
RUN pip install fastapi uvicorn

COPY gateway/ /app/gateway/
WORKDIR /app/gateway

# Run Uvicorn bound to 0.0.0.0 so it can be accessed outside the container
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]