---
name: compliance-readiness
description: Assess or prepare a project for common compliance and security-governance controls (SOC 2, ISO 27001, GDPR/PII handling, audit logging, change management, vendor/SaaS risk). Use when adding audit trails, reviewing access controls for an audit, preparing evidence for SOC 2, checking PII data flows, or answering "are we ready for compliance X?".
---

# Compliance readiness

This skill maps engineering practices to auditor-ready evidence. It does **not** certify compliance—use it to close gaps and assemble proof.

## How to work a compliance request

1. Identify the target framework(s) and the specific control families in scope.
2. For each control, gather **evidence** from the repo, CI, cloud config, and runbooks—not just verbal claims.
3. Report: `Met` / `Partial` / `Missing`, with file/path or screenshot reference, residual risk, and a concrete remediation.

## High-frequency engineering controls

| Control family | What good looks like | Where to look |
| --- | --- | --- |
| **Change management** | PRs required to `main`, reviews enforced, CI green before merge, deploy via CI (not laptop) | Branch protection, CODEOWNERS, Actions workflows |
| **Access control** | SSO + MFA, least privilege, no shared admin accounts, short-lived cloud creds (OIDC/SSO) | IAM policies, IdP settings, `cloud-auth` / `ci-cd` skills |
| **Secrets management** | Secrets in a vault/secret manager, rotated, never in git; `gitleaks` in CI | Secret manager, `.gitignore`, CI scans |
| **Audit logging** | Auth events, admin actions, data exports, and privilege changes logged with actor, time, target, outcome; logs retained and tamper-resistant | App logging, CloudTrail/Cloud Audit Logs, SIEM |
| **Vulnerability management** | Dependency & container scans in CI, SLAs for Critical/High, tracked remediation | `trivy`/`osv-scanner`/`semgrep` jobs, ticket history |
| **Encryption** | TLS in transit, encryption at rest for data stores and backups | Cloud DB settings, load balancers, bucket policies |
| **Backup & recovery** | Automated backups, tested restores, documented RPO/RTO | Backup jobs, restore runbook, last test date |
| **Vendor / subprocessors** | Inventory of SaaS with data access, DPAs where needed | Vendor list, contracts |
| **Incident response** | Written IR plan, on-call, severity definitions, postmortems | IR doc, paging config, recent postmortems |

## GDPR / PII checklist (when personal data is processed)

- Data inventory: what PII is collected, why (lawful basis), where stored, who can access it.
- Minimization: collect only what is needed; retention limits and deletion jobs exist.
- Subject rights: export and erase flows are implemented and tested.
- Transfers: know whether data leaves the region and under what mechanism.
- Breach process: detection, 72-hour assessment path, notification owners.

Never dump real PII into agent memory, chat logs, or the kit. Use synthetic fixtures for tests and demos.

## Evidence pack tips

When preparing for an audit, collect dated artifacts: branch-protection screenshots, sample merged PRs with reviews, CI security-scan runs, access reviews, backup-restore test notes, and the IR plan. Prefer machine-generated reports over narratives.

## Skillset learning

When an auditor or customer asks for a control this skill missed, add the control and the evidence pattern via `kit-improve` so the next readiness pass includes it.
