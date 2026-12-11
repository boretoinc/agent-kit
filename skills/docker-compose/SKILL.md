---
name: docker-compose
description: Write or review Dockerfiles, .dockerignore, and Docker Compose files for local development and deployable images. Use when containerizing an app, adding a service (database, cache, queue) to compose, debugging a build or a container that will not start, or preparing an image for Cloud Run, ECS, or another runtime.
---

# Docker and Compose

Starting points are in `templates/`. Adapt them to the project; do not paste them unchanged.

## Dockerfile

- Multi-stage: install and build in one stage, copy only the runtime output into a slim final stage.
- Pin the base image to a specific version tag (for example `node:22.12-bookworm-slim`), never `latest`.
- Copy dependency manifests and install before copying source, so the dependency layer stays cached.
- Use the lockfile install (`npm ci`, `pnpm install --frozen-lockfile`, `composer install --no-dev --prefer-dist`).
- Run as a non-root user in the final stage.
- Put configuration in environment variables, never baked-in secrets. Use BuildKit secret mounts (`RUN --mount=type=secret,...`) for build-time tokens.
- Listen on `$PORT` when deploying to Cloud Run.
- Always add a `.dockerignore` (`templates/.dockerignore`), so `.git`, `node_modules`, `.env`, and build output never enter the build context.

## Compose

- File name `compose.yaml`, run with `docker compose` (v2). Omit the obsolete top-level `version:` key.
- Every stateful service gets a `healthcheck`; dependents use `depends_on: { db: { condition: service_healthy } }`.
- Load configuration from `.env` (git-ignored) and commit an `.env.example` with every key and no real values.
- Named volumes for data; bind mounts only for source code in development.
- Pin service image versions (`postgres:17`, `redis:7.4`), not `latest`.
- Put optional services (admin UIs, workers) behind `profiles:` so `docker compose up` stays light.
- Publish ports on `127.0.0.1` (`"127.0.0.1:5432:5432"`) unless other machines must reach them.

## Verify

```bash
docker compose config --quiet          # validates compose.yaml and interpolation
docker build --target runtime -t app:dev .
docker compose up -d && docker compose ps   # every service should be healthy
docker compose logs --tail=50 <service>     # when a container exits or restarts
```

For Cloud Run from Apple Silicon: `docker build --platform linux/amd64 ...`.

## Common failures

| Symptom | Likely cause |
| --- | --- |
| App cannot reach the database at `localhost` | Inside compose, use the service name (`db`), not `localhost` |
| Dependent service starts before the database is ready | Missing `healthcheck` or `condition: service_healthy` |
| `exec format error` in the cloud | Image built for arm64; rebuild with `--platform linux/amd64` |
| Every build reinstalls dependencies | Source copied before the manifests, or no `.dockerignore` |
| Files created in a bind mount are owned by root | Container runs as root; set `user:` or fix the Dockerfile user |
