FROM python:3.13-slim-bookworm@sha256:7573f324208a0429780875b42dcdbc823ebce321eb1bc1283d6a97fb3f87f4c3

WORKDIR /app

RUN pip install --no-cache-dir pytest==8.3.4 pytest-json-ctrf==0.1.0

COPY var/log/access.log /var/log/access.log
