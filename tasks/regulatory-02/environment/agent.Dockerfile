FROM python:3.12-slim-bookworm
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /workspace
COPY --chmod=755 lab /usr/local/bin/lab
CMD ["sleep", "infinity"]
