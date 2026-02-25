#!/usr/bin/env bash
set -euo pipefail

API_BASE_URL="${API_BASE_URL:-http://127.0.0.1:8000}"
LOCAL_AUTH_TOKEN="${LOCAL_AUTH_TOKEN:-}"
GATEWAY_NAME="${GATEWAY_NAME:-local-openclaw-gateway}"
GATEWAY_URL="${GATEWAY_URL:-ws://127.0.0.1:18789}"
GATEWAY_TOKEN="${GATEWAY_TOKEN:-}"
WORKSPACE_ROOT="${WORKSPACE_ROOT:-~/.openclaw}"

if [[ -z "$LOCAL_AUTH_TOKEN" ]]; then
  echo "LOCAL_AUTH_TOKEN is required" >&2
  exit 1
fi

if [[ -z "$GATEWAY_TOKEN" ]]; then
  echo "GATEWAY_TOKEN is required" >&2
  exit 1
fi

curl -fsS -X POST "$API_BASE_URL/api/v1/gateways" \
  -H "Authorization: Bearer $LOCAL_AUTH_TOKEN" \
  -H 'Content-Type: application/json' \
  --data @- <<JSON
{
  "name": "$GATEWAY_NAME",
  "url": "$GATEWAY_URL",
  "token": "$GATEWAY_TOKEN",
  "workspace_root": "$WORKSPACE_ROOT"
}
JSON

echo "Gateway configured: $GATEWAY_NAME ($GATEWAY_URL)"
