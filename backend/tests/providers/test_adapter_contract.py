from decimal import Decimal

from app.services.providers.anthropic_adapter import AnthropicAdapter
from app.services.providers.codex_adapter import CodexAdapter


def test_anthropic_adapter_contract_and_cost() -> None:
    payload = {
        "id": "msg_123",
        "model": "claude-3-5-sonnet-20241022",
        "created_at": "2026-02-27T00:00:00Z",
        "usage": {"input_tokens": 1000, "output_tokens": 500},
    }
    adapter = AnthropicAdapter()
    usage = adapter.normalize_usage(payload)
    assert usage.provider == "anthropic"
    assert usage.request_id == "msg_123"
    assert usage.total_tokens == 1500
    cost = adapter.compute_cost(usage)
    assert cost.currency == "USD"
    assert cost.amount == Decimal("0.010500")


def test_codex_adapter_contract_and_cost() -> None:
    payload = {
        "id": "chatcmpl_123",
        "model": "gpt-5-codex",
        "created": "2026-02-27T00:00:00Z",
        "usage": {"prompt_tokens": 2000, "completion_tokens": 250},
    }
    adapter = CodexAdapter()
    usage = adapter.normalize_usage(payload)
    assert usage.provider == "openai-codex"
    assert usage.request_id == "chatcmpl_123"
    assert usage.total_tokens == 2250
    cost = adapter.compute_cost(usage)
    assert cost.currency == "USD"
    assert cost.amount == Decimal("0.004500")


def test_parity_shape() -> None:
    anthropic_usage = AnthropicAdapter().normalize_usage(
        {
            "id": "a1",
            "model": "claude",
            "created_at": "2026-02-27T00:00:00Z",
            "usage": {"input_tokens": 1, "output_tokens": 2},
        }
    )
    codex_usage = CodexAdapter().normalize_usage(
        {
            "id": "c1",
            "model": "codex",
            "created": "2026-02-27T00:00:00Z",
            "usage": {"prompt_tokens": 1, "completion_tokens": 2},
        }
    )
    assert set(anthropic_usage.__dict__.keys()) == set(codex_usage.__dict__.keys())
