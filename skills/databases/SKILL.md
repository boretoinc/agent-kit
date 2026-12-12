---
name: databases
description: Configure, connect to, migrate, dump, and restore Postgres and MySQL/MariaDB for local development (Docker Compose, DDEV, Colima) and review schema changes safely. Use when setting up a database service, writing or reviewing migrations, creating connection strings, taking or restoring dumps, debugging auth/connection errors, or adding integration tests that need a real database.
---

# Postgres and MySQL for local development

Prefer a containerized database (Compose or DDEV) over installing Postgres/MySQL directly on macOS. Use the `colima` skill if Docker is unhealthy, and the `ddev` skill for PHP/CMS project databases.

## Connection basics

| | Postgres | MySQL / MariaDB |
| --- | --- | --- |
| Default port | 5432 | 3306 |
| URL form | `postgres://USER:PASS@HOST:5432/DB` | `mysql://USER:PASS@HOST:3306/DB` |
| CLI | `psql "$DATABASE_URL"` | `mysql -h HOST -P PORT -u USER -p DB` |
| Compose service host | service name (e.g. `db`), **not** `localhost` from inside another container | same |

From the macOS host talking to a published port, use `127.0.0.1` and the mapped port from `docker compose ps` or `ddev describe`. Put credentials in `.env` (git-ignored) and commit `.env.example` with empty placeholders.

## Compose service patterns

**Postgres** (see also `docker-compose` templates):

```yaml
db:
  image: postgres:17
  environment:
    POSTGRES_USER: app
    POSTGRES_DB: app
    POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?set in .env}
  ports: ["127.0.0.1:5432:5432"]
  volumes: [db-data:/var/lib/postgresql/data]
  healthcheck:
    test: ["CMD-SHELL", "pg_isready -U app -d app"]
    interval: 5s
    timeout: 3s
    retries: 10
```

**MySQL 8**:

```yaml
db:
  image: mysql:8.4
  environment:
    MYSQL_DATABASE: app
    MYSQL_USER: app
    MYSQL_PASSWORD: ${MYSQL_PASSWORD:?set in .env}
    MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD:?set in .env}
  ports: ["127.0.0.1:3306:3306"]
  volumes: [db-data:/var/lib/mysql]
  command: ["--default-authentication-plugin=caching_sha2_password", "--character-set-server=utf8mb4", "--collation-server=utf8mb4_unicode_ci"]
  healthcheck:
    test: ["CMD", "mysqladmin", "ping", "-h", "127.0.0.1", "-uroot", "-p${MYSQL_ROOT_PASSWORD}"]
    interval: 5s
    timeout: 5s
    retries: 20
```

Always wait on `service_healthy` before starting the app. Use utf8mb4 for MySQL.

## DDEV databases

- Default DB credentials and ports come from `ddev describe`.
- `ddev mysql` / `ddev exec -s db psql` open a SQL shell inside the DB container.
- `ddev export-db` / `ddev import-db` for dumps; `ddev snapshot` before risky migrations.
- Switch DB type with `ddev config --database=postgres:16` or `mysql:8.0` / `mariadb:10.11` (recreates the DB—snapshot first).

## Migrations & schema changes (safety)

- Prefer expansion/contraction (add nullable column → backfill → add constraints → remove old) over rewrite-in-place on shared environments.
- Never run destructive migrations (`DROP`, irreversible `ALTER`) against shared/staging without an explicit dump or snapshot.
- Review for table locks, missing indexes on new foreign keys, and timezone/timestamp column types (`timestamptz` in Postgres).
- Integration tests should run migrations against an ephemeral DB, not a developer laptop's long-lived volume.

## Dump / restore

```bash
# Postgres
pg_dump "$DATABASE_URL" --format=custom -f backup.dump
pg_restore --clean --if-exists -d "$DATABASE_URL" backup.dump

# MySQL
mysqldump -h 127.0.0.1 -P 3306 -u app -p app > backup.sql
mysql -h 127.0.0.1 -P 3306 -u app -p app < backup.sql
```

Do not commit dumps that may contain PII or secrets. Use sanitized fixtures for tests and demos.

## Common failures

| Symptom | Likely cause |
| --- | --- |
| App in Compose can't connect to `localhost:5432` | Use the service hostname (`db`) inside the network |
| `password authentication failed` / `Access denied` | Wrong user/db/password or connecting as `root` when app user is required |
| `connection refused` from host | Port not published, Colima stopped, or DDEV project not started |
| MySQL emoji / special character corruption | Not using `utf8mb4` |
| Migration hung / app timeouts | Long lock on a hot table; need expand/contract or a maintenance window |

## Skillset learning

When a project hits a reusable DB pitfall (auth plugin, collation, migration lock), add it to Common failures via `kit-improve`.
