---
name: ddev
description: Set up, run, and troubleshoot DDEV local environments for PHP and CMS projects (Drupal, WordPress, Laravel, and others), including project config, PHP and database versions, importing and exporting databases, snapshots, Composer, Drush, WP-CLI, Xdebug, add-ons, and upgrading the database version. Use in any project with a `.ddev/` directory, or when setting up a local environment for a PHP or CMS site.
---

# DDEV

DDEV runs each project as a set of containers (web, db, router) on the active Docker provider (Colima on this machine; see the `colima` skill). Project settings live in `.ddev/config.yaml`, which is committed. Personal overrides go in `.ddev/config.local.yaml` (git-ignored).

## Always start here

```bash
ddev describe          # URLs, PHP/database versions, service status, database host port
ddev utility diagnose  # concise checks for Docker, ports, TLS, and Mutagen
```

Run tools through DDEV so the container's PHP and extensions are used, never the Mac's: `ddev composer ...`, `ddev drush ...`, `ddev wp ...`, `ddev php ...`, `ddev exec <cmd>`, `ddev npm ...`.

## New project

```bash
ddev config --project-type=drupal11 --docroot=web --php-version=8.3 --database=mariadb:11.8
ddev start
ddev composer create-project drupal/recommended-project   # only for a brand-new codebase
ddev launch
```

- `--project-type` is detected automatically; set it only when detection is wrong. Types include `drupal10`, `drupal11`, `wordpress`, `laravel`, `symfony`, `php`, `generic`.
- Choose the database the production host runs. Without that constraint, prefer a supported LTS: `mariadb:11.8` (DDEV's default) or `mysql:8.4`. See the `databases` skill for end-of-life versions.
- Match `php_version` to production.

## Databases

Inside DDEV containers the database host is `db`, and user, password, and database name are all `db` (MySQL/MariaDB root password is `root`). From the Mac, use the host port shown by `ddev describe`.

```bash
ddev import-db --file=dump.sql.gz      # drops and replaces the database (add --no-drop to merge)
ddev export-db --file=backup.sql.gz
ddev snapshot --name before-upgrade    # fast full backup of the db volume
ddev snapshot --list
ddev snapshot restore before-upgrade
ddev mysql                             # or: ddev psql
```

Take a snapshot before migrations, imports, `drush updb`, or any database version change. Ask the user before `ddev import-db` on a database that holds work they care about.

### Change database type or version

MySQL and MariaDB only:

```bash
ddev snapshot --name before-db-migrate
ddev utility migrate-database mysql:8.4     # exports, switches config, re-imports
ddev utility check-db-match                 # confirm volume and config agree
```

`migrate-database` does not support PostgreSQL. For a PostgreSQL major upgrade, with the user's approval:

1. `ddev snapshot --name before-pg-upgrade` and `ddev export-db --file=before-pg-upgrade.sql.gz`; check the dump is not empty.
2. Delete only the database volume: `ddev utility delete-volume <volume>` (run `docker volume ls | grep <project>` to find its name).
3. Change `database: version:` in `.ddev/config.yaml`, then `ddev start`.
4. `ddev import-db --file=before-pg-upgrade.sql.gz`, then verify the site works.

Editing `database.version` in `config.yaml` without migrating fails at start, because the existing volume holds the old version. `ddev utility get-volume-db-version` shows what the volume actually contains.

## Add-ons and services

```bash
ddev add-on search redis
ddev add-on get ddev/ddev-redis
ddev add-on list --installed
ddev restart
```

Commit the files add-ons create in `.ddev/`. Prefer official `ddev/ddev-*` add-ons.

## CMS specifics

- **Drupal:** `ddev drush cr`, `ddev drush updb -y`, `ddev drush cim -y` after pulling config changes. DDEV writes `settings.ddev.php`; keep it included from `settings.php` and never commit production credentials into it.
- **WordPress:** after importing a production database, replace the production URL with the DDEV URL from `ddev describe`: `ddev wp search-replace 'https://example.com' 'https://<project>.ddev.site' --all-tables`. DDEV manages `wp-config-ddev.php`.
- **Laravel:** `.env` uses `DB_HOST=db`, `DB_DATABASE=db`, `DB_USERNAME=db`, `DB_PASSWORD=db`.

## Performance on macOS

DDEV's `performance_mode: mutagen` (the macOS default) syncs code into the container for speed.

- After large changes outside DDEV (branch switch, `git clean`), if files seem stale: `ddev mutagen sync`; if sync is broken: `ddev mutagen reset` then `ddev start`.
- Declare upload directories (`upload_dirs` in `config.yaml`) so large media is not synced.
- `ddev utility mutagen-diagnose` explains slow syncs.

## Common failures

| Symptom | Fix |
| --- | --- |
| Port 80 or 443 already in use | `ddev utility port-diagnose`; stop the other server or set `router_http_port`/`router_https_port` |
| Browser warns about the certificate | `mkcert -install`, then `ddev restart`; `ddev utility tls-diagnose` |
| `ddev start` hangs or the db container is unhealthy | Check Docker memory (Colima 2 GB is too small); `ddev logs -s db` |
| Database version mismatch at start | `ddev utility get-volume-db-version`, then migrate as above |
| Composer or PHP errors that do not happen in production | Run through `ddev composer`; confirm `php_version` matches production |
| Xdebug not stopping at breakpoints | `ddev xdebug on`; `ddev utility xdebug-diagnose` |
