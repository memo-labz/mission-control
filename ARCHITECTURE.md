# ARCHITECTURE

## Components

- **Frontend (Next.js)**: operator UI on port 3000
- **Backend (FastAPI)**: API/auth/orchestration on port 8000
- **PostgreSQL**: durable state
- **Redis + RQ worker**: async jobs/webhook dispatch
- **OpenClaw Gateway**: external runtime endpoint over WebSocket

## Gateway integration model

Mission Control stores per-gateway connection settings (URL + optional token) and connects over WS/WSS.

Local default:
- `ws://127.0.0.1:18789`

Auth model:
- Mission Control authenticates to Gateway using gateway token (when configured)
- Operator auth into Mission Control uses `AUTH_MODE` (`local` or `clerk`)

## Data flow

1. Operator action in UI (frontend)
2. Backend API validates operator auth/permissions
3. Backend resolves target gateway and builds RPC request
4. Gateway returns status/result over WS
5. Backend records activity for audit surfaces

## Security boundaries

- Browser never talks directly to Gateway
- Gateway token is never committed and should be stored as runtime secret
- TLS (`wss://`) required for non-local traffic
