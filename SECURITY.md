# SECURITY

## Secret handling

- Never commit `.env`, `*.pem`, private keys, tokens, or credentials.
- Keep secrets only in:
  - local `.env` for development
  - deployment secret manager / vault for production

## Token guidance

- `LOCAL_AUTH_TOKEN`: >=50 chars, random
- Gateway token: >=50 chars, random
- Rotate at least every 90 days or immediately on suspected exposure

## Threat model (high level)

- **Credential leakage**: mitigated by `.gitignore`, review policy, secret scanning
- **MITM on gateway link**: use `wss://` outside localhost, validate certificates
- **Privilege misuse**: branch protection + PR review + audit trail in Mission Control

## Operational controls

- Enable branch protection on `main`
- Require PR reviews before merge
- Require status checks before merge
- Enable Dependabot updates
- Keep base images and dependencies patched
