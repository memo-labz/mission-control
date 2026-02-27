from __future__ import annotations

from decimal import Decimal
from typing import Any

from .contracts import CostResult, NormalizedUsage, parse_timestamp, round6


class AnthropicAdapter:
    provider = "anthropic"

    # per 1M tokens
    INPUT_RATE = Decimal("3.00")
    OUTPUT_RATE = Decimal("15.00")

    def normalize_usage(self, payload: dict[str, Any]) -> NormalizedUsage:
        usage = payload.get("usage") or {}
        input_tokens = int(usage.get("input_tokens", 0))
        output_tokens = int(usage.get("output_tokens", 0))
        return NormalizedUsage(
            provider=self.provider,
            model=str(payload["model"]),
            request_id=str(payload.get("id") or payload.get("request_id")),
            timestamp=parse_timestamp(str(payload.get("created_at") or payload.get("timestamp"))),
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=input_tokens + output_tokens,
        )

    def compute_cost(self, usage: NormalizedUsage) -> CostResult:
        amount = (
            Decimal(usage.input_tokens) * self.INPUT_RATE / Decimal(1_000_000)
            + Decimal(usage.output_tokens) * self.OUTPUT_RATE / Decimal(1_000_000)
        )
        return CostResult(currency="USD", amount=round6(amount))
