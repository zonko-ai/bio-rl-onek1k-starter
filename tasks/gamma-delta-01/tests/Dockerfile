FROM python:3.12-slim-bookworm
ENV PYTHONDONTWRITEBYTECODE=1
RUN mkdir -p /logs/verifier /opt/shop
COPY verify.py market.py labels.json case.txt test.sh /tests/
RUN chmod +x /tests/test.sh
CMD ["/tests/test.sh"]
