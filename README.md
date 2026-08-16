# AI-Support-Observability-Platform
# Distributed AI Observability Platform

A €0 local-first project for learning **backend development, distributed systems, observability and AI integration**.

The first milestone implements a small FastAPI service registry and log ingestion API backed by PostgreSQL.

## Current architecture

```text
                    ┌─────────────────────┐
                    │     FastAPI API      │
                    │   Python 3.12       │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     PostgreSQL      │
                    │       16            │
                    └─────────────────────┘

Endpoints:
POST /services
GET  /services
POST /logs
GET  /health
```

## Stack

- Python 3.12
- FastAPI
- SQLAlchemy 2
- PostgreSQL 16
- Docker + Docker Compose
- pytest
- HTTPX

Everything runs locally and costs **€0**. No paid API is required.

## Requirements

Install:

- Docker Desktop
- Git

No local Python or PostgreSQL installation is required because the application and database run in Docker.

## Run locally

Clone the repository and enter it:

```bash
git clone <your-repository-url>
cd distributed-ai-observability-platform
```

Start the application:

```bash
docker compose up --build
```

The API will be available at:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

Health check:

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{"status":"ok"}
```

## Try the API

Create a service:

```bash
curl -X POST http://localhost:8000/services   -H "Content-Type: application/json"   -d '{"name":"orders-service","description":"Handles orders"}'
```

List services:

```bash
curl http://localhost:8000/services
```

Create a log:

```bash
curl -X POST http://localhost:8000/logs   -H "Content-Type: application/json"   -d '{"service_id":1,"level":"ERROR","message":"Database connection timeout"}'
```

You can also use Swagger UI at `/docs`.

## Run tests

The test suite uses an isolated SQLite database so tests do not modify your PostgreSQL data.

Run:

```bash
docker compose exec api pytest -q
```

Expected result:

```text
5 passed
```

## Project structure

```text
distributed-ai-observability-platform/
├── .env.example
├── .gitignore
├── docker-compose.yml
├── README.md
└── services/
    └── api/
        ├── Dockerfile
        ├── requirements.txt
        ├── app/
        │   ├── __init__.py
        │   ├── database.py
        │   ├── main.py
        │   ├── models.py
        │   ├── schemas.py
        │   └── routers/
        │       ├── __init__.py
        │       ├── logs.py
        │       └── services.py
        └── tests/
            ├── conftest.py
            ├── test_logs.py
            └── test_services.py
```

## Data model

### Service

```text
Service
-------
id
name
description
```

### Log

```text
Log
---
id
service_id -> Service.id
level
message
timestamp
```

A service can have many logs.

## Next milestones

1. Add database migrations with Alembic.
2. Add `GET /logs`.
3. Add structured logging.
4. Add RabbitMQ.
5. Split the system into multiple services.
6. Add Redis for caching.
7. Add metrics and health monitoring.
8. Add a local LLM using Ollama.
9. Build an observability dashboard.
10. Add GitHub Actions CI.
11. Containerize and deploy to a cloud free tier where possible.

## Learning goal

The project is intentionally being developed incrementally. Each milestone should introduce one important engineering concept instead of adding complexity all at once.
