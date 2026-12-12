#!/usr/bin/env python3
"""PreToolUse hook: block shell commands that expose secrets or create long-lived credentials.

Reads the hook event as JSON on stdin. Exit code 2 blocks the command and
sends stderr to the agent as the reason. Anything else lets it through.
This is a guard against mistakes, not a sandbox.
"""
import json
import re
import sys

SECRET_PATH = (
    r"(?:\.env(?![\w.-]*\.(?:example|sample|template|dist)\b)(?:\.[\w-]+)*(?=$|[\s'\";|&)])"
    r"|\bid_(?:rsa|ed25519|ecdsa)\b"
    r"|\.pem\b|\.p12\b"
    r"|\.aws/credentials|\.aws/sso/cache"
    r"|gcloud/(?:credentials\.db|legacy_credentials|application_default_credentials\.json)"
    r"|terraform\.tfstate"
    r"|\.netrc\b|\.pgpass\b|\.my\.cnf\b"
    r"|\.docker/config\.json)"
)

SECRET_VAR = r"\w*(?:SECRET|TOKEN|PASSWORD|PASSWD|API_KEY|PRIVATE_KEY|ACCESS_KEY)\w*"

READERS = r"\b(?:cat|less|more|head|tail|bat|grep|rg|awk|sed|cut|sort|strings|xxd|od|base64|scp|rsync|curl|open|jq|yq|python3?|node|ruby|php)\b"

RULES = [
    (
        re.compile(READERS + r"[^|;&]*" + SECRET_PATH),
        "reads a file that holds secrets (.env, keys, cloud credentials, Terraform state)",
    ),
    (
        re.compile(r"(?:^|[;&|]\s*)(?:env|printenv|export\s+-p|set)\s*(?:$|[;&|])"),
        "prints the whole environment, which can contain tokens",
    ),
    (
        re.compile(
            r"\bprintenv\s+\w*" + SECRET_VAR + r"|\b(?:echo|printf)\b[^|;&]*\$\{?\w*" + SECRET_VAR,
            re.I,
        ),
        "prints a secret environment variable",
    ),
    (
        re.compile(r"\bgcloud\s+iam\s+service-accounts\s+keys\s+create\b"),
        "creates a long-lived service-account key; use impersonation or Workload Identity instead",
    ),
    (
        re.compile(r"\baws\s+iam\s+create-access-key\b|\baws\s+configure\s+set\s+aws_secret_access_key\b"),
        "creates or stores long-lived AWS access keys; use SSO or OIDC instead",
    ),
    (
        re.compile(r"\bgit\s+add\b[^|;&]*" + SECRET_PATH),
        "stages a secret file for commit",
    ),
]


def command_from(event):
    tool_input = event.get("tool_input") or {}
    return tool_input.get("command") or event.get("command") or ""


def main():
    try:
        event = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return 0
    command = command_from(event)
    for pattern, reason in RULES:
        if pattern.search(command):
            print(
                f"Blocked by agent-kit guard-secrets: this command {reason}. "
                "Ask the user to run it themselves if it is really needed.",
                file=sys.stderr,
            )
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
