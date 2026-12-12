---
name: colima
description: Run and troubleshoot Docker on macOS with Colima instead of Docker Desktop, including VM sizing, Docker contexts, the Compose and Buildx plugins, file mounts, DNS, and disk space. Use when docker commands cannot connect to the daemon, `docker compose` or buildx is missing, containers are slow or run out of memory or disk, DDEV or Compose fails to start on a Mac, or when setting up a new Mac for containers.
---

# Colima

Colima runs a Linux VM (through Lima) with the Docker engine inside it. The `docker` CLI on the Mac talks to it through the `colima` Docker context.

## Check state first

```bash
colima status                 # running? which runtime, socket
colima list                   # profiles with CPU, memory, disk, VM type
docker context ls             # the active context is marked with *
docker compose version && docker buildx version
```

If `docker` says it cannot connect to the daemon: start Colima (`colima start`) and make sure the active context is `colima` (`docker context use colima`).

## Sizing and VM type

Configuration lives in `~/.colima/<profile>/colima.yaml`; edit it with `colima start --edit`. Changes to CPU and memory apply on restart (`colima stop && colima start`). Disk can only grow.

| Mac | VM type | Mount type |
| --- | --- | --- |
| macOS 13 or later | `vz` (add `--vz-rosetta` on Apple Silicon to run amd64 images faster) | `virtiofs` (fastest) |
| macOS 12 or older, any chip | `qemu` (only option) | `sshfs` (default) |

Changing `vmType` or `mountType` requires recreating the VM (`colima delete` then `colima start ...`), which **deletes all images, containers, and volumes** in that VM. Export databases first (see the `ddev` and `databases` skills) and confirm with the user.

Workloads need room: DDEV recommends at least 4 CPUs, 6 GB memory, and 100 GB disk. Colima's defaults (2 CPUs, 2 GB) cause out-of-memory kills, slow Composer and npm installs, and MySQL crashes.

```bash
colima stop
colima start --cpu 4 --memory 6 --disk 100 --dns 1.1.1.1
```

On macOS 13+ DDEV's recommended full form is:

```bash
colima start --cpu 4 --memory 6 --disk 100 --vm-type=vz --mount-type=virtiofs --dns=1.1.1.1 --ssh-agent
```

## Compose and Buildx plugins

Colima does not ship Docker CLI plugins. Prefer installing them with Homebrew when bottles are available:

```bash
brew install docker-compose docker-buildx
```

Docker must be able to find them. Homebrew places them in `$(brew --prefix)/lib/docker/cli-plugins` (`/usr/local/...` on Intel, `/opt/homebrew/...` on Apple Silicon). That directory, written out in full, must be listed in `cliPluginsExtraDirs` in `~/.docker/config.json`; Docker does not expand variables there. The file can hold registry credentials, so agents are blocked from reading it: give the user the exact line to add, and tell them to edit the file rather than overwrite it.

On older macOS (for example macOS 12 / Tier 3 Homebrew), bottles may be unavailable and source builds of `go` can fail. In that case download the official prebuilt binaries from the `docker/compose` and `docker/buildx` GitHub Releases (`darwin-x86_64` / `darwin-amd64` or the arm64 equivalents), place them at `~/.docker/cli-plugins/docker-compose` and `~/.docker/cli-plugins/docker-buildx`, and `chmod +x` them.

A link in `~/.docker/cli-plugins/` that points to a missing file (for example left behind by a removed Docker Desktop or Homebrew formula) breaks that plugin. Remove the broken link and replace it with a real binary.

## Mounts, sockets, and networking

- Only your home directory is shared into the VM by default. Projects elsewhere need an entry under `mounts:` in `colima.yaml`.
- Tools that look for `/var/run/docker.sock` (Testcontainers, some IDE plugins) need `export DOCKER_HOST="unix://$HOME/.colima/default/docker.sock"`.
- Published ports are forwarded to `127.0.0.1` on the Mac automatically.
- DNS failures inside containers (`Could not resolve host` during builds): start with `--dns 1.1.1.1`.

## Disk space

```bash
docker system df                     # what is using space
docker builder prune                 # build cache, usually the biggest and safe to drop
docker image prune                   # dangling images
colima ssh -- df -h /                # free space inside the VM
```

Ask before `docker system prune --volumes` or `docker volume rm`: volumes hold databases.

## Common failures

| Symptom | Fix |
| --- | --- |
| `Cannot connect to the Docker daemon` | `colima start`; `docker context use colima` |
| `docker: 'compose' is not a docker command` | Install `docker-compose` and add the plugin directory (above) |
| Containers killed, exit code 137 | Raise memory with `colima start --memory 6` after `colima stop` |
| Very slow file access in a mounted project | On macOS 13+ use `vz` + `virtiofs`; otherwise use DDEV's Mutagen mode or keep `vendor`/`node_modules` in container volumes |
| `no space left on device` | Prune build cache; grow `disk` in `colima.yaml` and restart |
| Colima will not start after a macOS update | `colima stop --force`, then `colima start`; check `~/.colima/_lima/<profile>/ha.stderr.log` |
