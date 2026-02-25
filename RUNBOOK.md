# RUNBOOK

## 1) Local start (docker compose)

```bash
cd /home/memo/dev/mission-control
cp .env.example .env
python - <<'PY'
import secrets
print(secrets.token_urlsafe(48))
PY
# paste value into LOCAL_AUTH_TOKEN in .env (>=50 chars)

docker compose -f compose.yml --env-file .env up -d --build
docker compose -f compose.yml --env-file .env ps
curl -fsS http://127.0.0.1:8000/healthz
```

UI: http://127.0.0.1:3000

## 2) Deploy securely (single host, docker)

```bash
cd /srv/mission-control
git clone https://github.com/memo-labz/mission-control.git .
cp .env.example .env
# set strong LOCAL_AUTH_TOKEN, set NEXT_PUBLIC_API_URL to your https endpoint
# set POSTGRES_PASSWORD to strong random value

docker compose -f compose.yml --env-file .env up -d --build
```

Recommended hardening:
- expose only 80/443 publicly via reverse proxy
- keep backend (8000), postgres (5432), redis (6379) private
- regular OS patching and Docker updates

## 3) OpenClaw Gateway integration

In Mission Control UI, create gateway with:
- URL: `ws://127.0.0.1:18789`
- Token: `<OPENCLAW_GATEWAY_TOKEN>`
- Workspace root: `~/.openclaw`

Generate token (example):
```bash
python - <<'PY'
import secrets
print(secrets.token_urlsafe(48))
PY
```

Store token only in:
- local `.env` (dev only, never commit)
- deployment secret manager (prod)

## 4) Rotate tokens

- Generate new token
- Update OpenClaw Gateway config first
- Update Mission Control gateway token immediately after
- Verify connectivity in Gateways page
- Revoke old token in secret store

## 5) Update from upstream safely

```bash
cd /home/memo/dev/mission-control
git fetch upstream
# inspect incoming changes
# merge into integration branch first
git checkout -b chore/upstream-sync-$(date +%F)
git merge --no-ff upstream/master
# run tests / compose smoke
git push -u origin HEAD
# open PR into main
```

If upstream introduces `.github/workflows/*`, keep or rework based on org token policy.
