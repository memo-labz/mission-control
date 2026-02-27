# Provider adapter framework

This framework standardizes provider usage and cost data into a shared contract.

## Contract
- `provider`
- `model`
- `request_id`
- `timestamp` (UTC)
- `input_tokens`
- `output_tokens`
- `total_tokens`

## Initial adapters
- Anthropic (`AnthropicAdapter`)
- OpenAI Codex (`CodexAdapter`)

## Adding a new adapter
1. Implement `normalize_usage(payload)` and `compute_cost(usage)`.
2. Register in `backend/app/services/providers/registry.py`.
3. Add fixture + contract tests in `backend/tests/providers/test_adapter_contract.py`.
4. Ensure parity with existing adapter shape and deterministic cost rounding.
