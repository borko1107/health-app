# Health Check Service (`health-app`)

![Build and Push Image](https://github.com/borko1107/health-app/actions/workflows/ci.yml/badge.svg)

Lightweight containerized Python/Flask microservice with an automated CI pipeline that builds, smoke-tests, and publishes Docker images to the GitHub Container Registry (GHCR).

## Architecture & Pipeline
1. **Application:** Python 3.12 + Flask served by Gunicorn on port `8000`.
2. **Containerization:** Slim multi-layer image (`python:3.12-slim`) packaged via `dockerfile`.
3. **CI/CD (GitHub Actions):** On every push to `main`, the workflow builds the image, executes a `/health` HTTP smoke test, and pushes tagged artifacts (`latest` and commit SHA) to `ghcr.io/borko1107/health-app`.

## Quick Start

Pull and run the prebuilt image from GHCR:

    docker run -d -p 8000:8000 --name health-app ghcr.io/borko1107/health-app:latest
    curl http://localhost:8000/health

Expected response: `{"status":"ok","version":"1.0.0"}`

## Local Development

    docker build -t devops-health-app:local .
    docker run -d -p 8000:8000 --name test-app devops-health-app:local
    curl http://localhost:8000/health
    docker rm -f test-app
