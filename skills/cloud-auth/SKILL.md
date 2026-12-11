---
name: cloud-auth
description: Log in to AWS or Google Cloud (Cloud Run, Artifact Registry, ECR) from the CLI, check which account, project, and region are active, and switch between them safely. Use before any aws or gcloud command that deploys or changes resources, when a CLI reports expired or missing credentials, or when setting up a new machine or project.
---

# Cloud CLI authentication

Goal: every cloud command runs as the intended identity, in the intended account or project and region, using short-lived credentials.

## Always start here

Run `scripts/whoami.sh` from this skill folder. It prints the active AWS and gcloud identity, project, and region without printing secrets. If anything is wrong or expired, fix it with the steps below before running other commands. Tell the user which identity and target you are about to use before any change.

## AWS (IAM Identity Center / SSO)

One-time setup per account and role:

```bash
aws configure sso            # creates a named profile in ~/.aws/config
```

Daily use:

```bash
aws sso login --profile <profile>
export AWS_PROFILE=<profile>
aws sts get-caller-identity  # confirm account and role
```

- Set the profile per project instead of globally: put `export AWS_PROFILE=<profile>` and `export AWS_REGION=<region>` in the project's `.envrc` (direnv), and keep `.envrc` out of git if it reveals anything sensitive.
- `ExpiredToken` or `Token has expired` means run `aws sso login --profile <profile>` again. Do not create access keys as a workaround.
- Never run `aws configure` with long-lived access keys. If a project's docs require them, flag it to the user.

ECR login for Docker:

```bash
aws ecr get-login-password --region <region> \
  | docker login --username AWS --password-stdin <account-id>.dkr.ecr.<region>.amazonaws.com
```

## Google Cloud (gcloud, Cloud Run)

There are two separate logins. Use the one the tool needs:

| Command | Used by |
| --- | --- |
| `gcloud auth login` | The `gcloud` CLI itself |
| `gcloud auth application-default login` | Client libraries, Terraform, local apps (Application Default Credentials) |

Keep one named configuration per project so switching is explicit:

```bash
gcloud config configurations create <name>
gcloud config set account <email>
gcloud config set project <project-id>
gcloud config set run/region <region>
gcloud config configurations activate <name>    # switch later
```

Per project, prefer `export CLOUDSDK_ACTIVE_CONFIG_NAME=<name>` in `.envrc` over changing the global active configuration.

Prefer service-account impersonation over downloaded keys:

```bash
gcloud run deploy <service> --impersonate-service-account=<sa>@<project>.iam.gserviceaccount.com ...
```

Never create or download service-account JSON keys unless the user explicitly asks; flag any project that depends on them.

Artifact Registry login for Docker:

```bash
gcloud auth configure-docker <region>-docker.pkg.dev
```

Cloud Run runs `linux/amd64` images. On Apple Silicon, build with `docker build --platform linux/amd64` or use `gcloud run deploy --source .`, which builds remotely.

## CI

Do not reuse these local logins in CI. Use OIDC federation; see the `ci-cd` skill.
