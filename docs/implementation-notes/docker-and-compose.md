# Docker and Docker Compose

## Implemented

- Created a multi-stage Dockerfile for the FastAPI backend.
- Created a multi-stage Dockerfile for the React frontend.
- Backend runtime uses `python:3.13-slim`.
- Frontend runtime uses `nginxinc/nginx-unprivileged:alpine`.
- Backend runs as a non-root user (`appuser`, UID 1001).
- Added `.dockerignore` files for both application build contexts.
- Configured Nginx to serve the React application and reverse-proxy `/api/` requests to the backend.
- Added Docker health checks for frontend and backend.
- Created Docker Compose configuration with frontend, backend, and PostgreSQL services.
- Configured PostgreSQL persistent storage using a named volume.
- Configured service dependencies using health conditions.
- Configured container log rotation.
- Separated local and Docker database configuration using `backend/.env` and `backend/.env.docker`.

## Verification

- Backend and frontend Docker images built successfully.
- Backend container runs as a non-root user.
- Frontend serves the React application through Nginx.
- PostgreSQL, backend, and frontend containers became healthy.
- Frontend-to-backend communication verified through the Nginx reverse proxy.
- `http://localhost:8080/api/v1/clusters` successfully returned the existing cluster record.
- PostgreSQL data remained available after container replacement.
- Database password rotation completed and connectivity verified.
- Environment files confirmed as ignored by Git.

## Engineering Decisions

- Multi-stage builds separate build dependencies from runtime environments.
- Separate Dockerfiles are maintained because frontend and backend have different runtime requirements.
- `.dockerignore` prevents unnecessary files from entering Docker build contexts.
- Backend runs as a non-root user to reduce container privileges.
- Frontend uses an unprivileged Nginx image.
- Frontend uses relative `/api/` requests instead of hardcoded backend URLs.
- Nginx forwards API requests to the Compose service name `backend`.
- Backend connects to PostgreSQL using service name `postgres` and internal port `5432`.
- Host access to PostgreSQL uses port `5433`.
- Compose service names provide internal DNS resolution.
- PostgreSQL uses a named volume to preserve data across container replacement.
- `depends_on` with `service_healthy` controls startup ordering.
- Health checks verify configured service health; they do not guarantee every application function works.
- Local and container database URLs differ because `localhost` inside a container refers to that container.
- Environment files are excluded from Git to prevent accidental credential exposure.

## Operational Commands

Run commands from the repository root.

### Build and start all services

```powershell
docker compose --env-file .\backend\.env.docker up -d --build
```

### Check service status

```powershell
docker compose --env-file .\backend\.env.docker ps
```

### View logs

```powershell
docker compose --env-file .\backend\.env.docker logs -f backend
docker compose --env-file .\backend\.env.docker logs -f frontend
docker compose --env-file .\backend\.env.docker logs -f postgres
```

### Restart a service

```powershell
docker compose --env-file .\backend\.env.docker restart backend
```

### Rebuild a specific service

```powershell
docker compose --env-file .\backend\.env.docker up -d --build backend
```

### Stop services

```powershell
docker compose --env-file .\backend\.env.docker down
```

This removes Compose containers and the default network but preserves named volumes.

**Warning:** Avoid `docker compose down -v` unless you intentionally want to delete the database volume and its data.

## Current Limitations

- Docker Compose is currently intended for local development and validation, not a complete production deployment.
- Resource limits and reservations are not configured.
- No external secrets manager is integrated.
- Images are not pinned by immutable digests.
- PostgreSQL is exposed on the host for local development.
- Automated image vulnerability scanning is not configured.
- Automated image publishing is not configured.
- Production database backup and disaster-recovery procedures are not implemented.
- Docker Compose health checks do not replace Kubernetes readiness and liveness probes.