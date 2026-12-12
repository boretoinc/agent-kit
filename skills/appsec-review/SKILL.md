---
name: appsec-review
description: Conduct application security reviews, lightweight STRIDE threat modeling, OWASP Top 10 / ASVS checks, SAST/SCA/secret scan triage, and container or IaC hardening. Use when reviewing authentication, authorization, payments, file uploads, user input handling, dependencies, Docker/Terraform configs, or before shipping a new service or major feature.
---

# Application security review

Run deterministic scanners first, then review trust boundaries and business logic that scanners miss.

## Step 1: Run automated scanners

Run `scripts/quick-scan.sh` from this skill folder (or the project's CI security jobs). It detects and runs whichever of `gitleaks`, `semgrep`, `trivy`, and `osv-scanner` are installed, without failing if one is missing. Triage every finding: confirm exploitability, fix real issues, and document any justified suppression with a reason and expiry.

## Step 2: Lightweight threat model (for new services or major features)

Before diving into lines of code, write down:
- **Assets:** what data or actions matter most (credentials, PII, money, admin actions, multi-tenant isolation).
- **Trust boundaries:** where untrusted input enters (HTTP, webhooks, queues, uploaded files, third-party APIs, CI inputs).
- **Top threats (STRIDE):** Spoofing, Tampering, Repudiation (missing audit logs), Information Disclosure, Denial of Service, Elevation of Privilege.

## Step 3: Manual review checklist (OWASP Top 10 / ASVS focus)

- **Access control (highest priority):** every state-changing or sensitive read enforces both authentication *and* object-level authorization (IDOR / cross-tenant checks). Deny by default.
- **Injection:** parameterized queries everywhere; no string-interpolated SQL, shell commands, LDAP, or template expressions; safe HTML escaping / CSP for XSS.
- **SSRF & outbound calls:** validate/allowlist user-supplied URLs, block link-local/metadata IPs (`169.254.169.254`), disable unsafe redirects.
- **Auth & sessions:** strong password hashing (Argon2id/bcrypt), short-lived tokens, `HttpOnly`/`Secure`/`SameSite` cookies, CSRF protection on cookie-auth endpoints, rate limits on login/reset/OTP.
- **Secrets & crypto:** zero hardcoded secrets, no secrets in logs or URLs, standard vetted crypto libraries (no custom crypto), TLS everywhere.
- **File uploads & parsing:** validate content type and size server-side, store outside webroot with generated names, avoid unsafe deserialization and XXE.
- **Supply chain & infra:** pinned lockfiles, no high/critical reachable CVEs, non-root containers, least-privilege IAM/OIDC, no public S3/GCS buckets or `0.0.0.0/0` admin ports.

## Reporting findings

For each issue report:
1. **Severity** (`Critical`, `High`, `Medium`, `Low`) based on exploitability and impact.
2. **Location** (`file:line` or resource).
3. **Attack scenario** (how an attacker reaches and abuses it).
4. **Remediation** (minimal secure fix) + a regression test or Semgrep rule so it cannot return.

## Skillset learning

Whenever a vulnerability pattern recurs across projects, promote a custom Semgrep rule or checklist item via `kit-improve` and add an anonymized vulnerable diff to `prompts/samples/appsec-review/`.
