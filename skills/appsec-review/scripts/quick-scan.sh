#!/usr/bin/env bash
# Run whichever local security scanners are installed against a target directory (default: .).
# Non-destructive, local static analysis only.
set -u

TARGET="${1:-.}"
echo "Scanning: $TARGET"
echo

run_if_present() {
  local name="$1"; shift
  echo "== $name =="
  if command -v "$name" >/dev/null 2>&1; then
    "$@" || true
  else
    echo "$name not installed (skipping)"
  fi
  echo
}

run_if_present gitleaks gitleaks detect --source "$TARGET" --no-banner --redact
run_if_present semgrep semgrep scan --config auto --quiet "$TARGET"
run_if_present osv-scanner osv-scanner scan -r "$TARGET"
run_if_present trivy trivy fs --scanners vuln,secret,misconfig --severity HIGH,CRITICAL "$TARGET"
