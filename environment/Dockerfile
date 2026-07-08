FROM python:3.12.11-slim@sha256:4ffda321c3a06fcd71a110e12dfbf5f6c43cbf6f3f2f56a638c8aa5b8caee0bb

RUN pip install --no-cache-dir \
    pytest==8.4.1 \
    pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log