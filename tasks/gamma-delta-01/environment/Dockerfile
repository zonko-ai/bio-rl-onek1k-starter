FROM python:3.12-slim-bookworm
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /opt/shop
COPY server.py market.py store.json ./
CMD ["python", "server.py"]
