#!/usr/bin/env bash
# Print the active AWS and gcloud identity, target, and region. Never prints secrets.
set -u

echo "== AWS =="
if command -v aws >/dev/null 2>&1; then
  echo "profile: ${AWS_PROFILE:-<default>}"
  echo "region:  ${AWS_REGION:-${AWS_DEFAULT_REGION:-$(aws configure get region 2>/dev/null || echo '<unset>')}}"
  if identity="$(aws sts get-caller-identity --query '[Account,Arn]' --output text 2>&1)"; then
    echo "identity: $identity"
  else
    echo "identity: not logged in or expired -> aws sso login --profile ${AWS_PROFILE:-<profile>}"
  fi
else
  echo "aws CLI not installed"
fi

echo
echo "== Google Cloud =="
if command -v gcloud >/dev/null 2>&1; then
  echo "config:  ${CLOUDSDK_ACTIVE_CONFIG_NAME:-$(gcloud config configurations list --filter=is_active=true --format='value(name)' 2>/dev/null)}"
  echo "account: $(gcloud config get-value account 2>/dev/null)"
  echo "project: $(gcloud config get-value project 2>/dev/null)"
  echo "run region: $(gcloud config get-value run/region 2>/dev/null)"
  if gcloud auth print-access-token >/dev/null 2>&1; then
    echo "cli login: valid"
  else
    echo "cli login: missing or expired -> gcloud auth login"
  fi
  if gcloud auth application-default print-access-token >/dev/null 2>&1; then
    echo "ADC login: valid"
  else
    echo "ADC login: missing or expired -> gcloud auth application-default login"
  fi
else
  echo "gcloud CLI not installed"
fi
