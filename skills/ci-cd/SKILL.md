---
name: ci-cd
description: Create or review GitHub Actions workflows for testing, building container images, and deploying to Google Cloud Run or AWS using OIDC instead of stored keys. Use when adding CI to a repo, setting up a deploy pipeline, connecting GitHub to a cloud account, or debugging a failing or slow workflow.
---

# CI/CD with GitHub Actions

Templates in `templates/`: `ci.yml` (lint, type check, test) and `deploy-cloud-run.yml` (build once, deploy by commit SHA). Adapt them; check each action for a newer major version before use.

## Rules

- **Least privilege.** Set `permissions:` at the top of every workflow. Default to `contents: read`; add `id-token: write` only in jobs that authenticate to a cloud.
- **No cloud keys in secrets.** Authenticate with OIDC:
  - Google Cloud: Workload Identity Federation with `google-github-actions/auth` (`workload_identity_provider`, `service_account`).
  - AWS: an IAM role trusting `token.actions.githubusercontent.com`, used through `aws-actions/configure-aws-credentials` (`role-to-assume`).
  - Restrict the trust condition to this repository and, for production, to the `main` branch or a protected environment.
- **Pin third-party actions to a full commit SHA**, with the version in a comment. GitHub's own `actions/*` may use a major tag.
- **Build once, deploy the same artifact.** Tag images with `${{ github.sha }}`; promote that tag from staging to production. Never rebuild for production.
- **Protect production** with a GitHub environment that requires approval, and put deploy-only variables there.
- **Cancel superseded runs** with `concurrency:` on pull requests; never cancel an in-progress production deploy.
- **Cache dependencies** through the setup action (`actions/setup-node` with `cache:`), not hand-written cache keys, unless measured otherwise.
- **Fail fast and cheap:** lint and type check before tests, tests before builds.
- **Workflows must not interpolate untrusted input** (`github.event.pull_request.title`, branch names) directly into `run:` scripts. Pass it through `env:`.

## Setting up OIDC (one time, needs the user's approval)

Google Cloud, outline only; confirm project and names with the user first (see `cloud-auth`):

1. Create a workload identity pool and a GitHub OIDC provider with an attribute condition `assertion.repository == "<owner>/<repo>"`.
2. Create a deploy service account with only the roles it needs (Cloud Run Admin, Artifact Registry Writer, and Service Account User on the runtime service account).
3. Grant `roles/iam.workloadIdentityUser` on that service account to the pool principal for the repository.
4. Store the provider resource name and service account email as repository or environment **variables** (they are not secrets).

AWS: create the GitHub OIDC identity provider once per account, then a deploy role whose trust policy limits `token.actions.githubusercontent.com:sub` to `repo:<owner>/<repo>:environment:production` (or the branch).

## Verify

- Run `actionlint` on workflow changes if it is installed.
- Open a pull request to exercise CI; deploy workflows should first run against staging.
- After a deploy, confirm the running revision serves the expected SHA (for Cloud Run: `gcloud run services describe <service> --format='value(status.latestReadyRevisionName)'`).
