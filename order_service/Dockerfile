FROM python:3.10-slim
WORKDIR /app

COPY shared_protos/ /app/shared_protos/
RUN pip install -e /app/shared_protos

COPY order_service/ /app/order_service/
WORKDIR /app/order_service

CMD ["python", "server.py"]