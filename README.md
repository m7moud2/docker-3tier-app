# docker-3tier-app

3-tier Docker Compose project (Nginx reverse proxy, Python Flask/Gunicorn API, and PostgreSQL).

Docker Hub API Image: https://hub.docker.com/r/m7moud3bdelkawy/docker-3tier-api

## Architecture

Client -> Nginx (`:8095`) -> Flask/Gunicorn API (`:5000`) -> PostgreSQL (`:5432`)

## Features

- Multi-stage `Dockerfile` for the API with a non-root user (`appuser`)
- `HEALTHCHECK` on both PostgreSQL (`pg_isready`) and the API (`/health`)
- `depends_on` with `condition: service_healthy` so services start in the right order
- Persistent database storage using a named volume (`pgdata`)
- Environment configuration via `.env`

## Quick Start

```bash
git clone https://github.com/m7moud2/docker-3tier-app.git
cd docker-3tier-app
cp .env.example .env
docker compose up -d --build
```

Test the endpoints:
```bash
curl http://localhost:8095
curl http://localhost:8095/health
```

Stop and clean up:
```bash
docker compose down
```
