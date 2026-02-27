from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
from typing import Any, Protocol


@dataclass(frozen=True)
class NormalizedUsage:
    provider: str
    model: str
    request_id: str
    timestamp: datetime
    input_tokens: int
    output_tokens: int
    total_tokens: int


@dataclass(frozen=True)
class CostResult:
    currency: str
    amount: Decimal


class ProviderAdapter(Protocol):
    provider: str

    def normalize_usage(self, payload: dict[str, Any]) -> NormalizedUsage: ...
    def compute_cost(self, usage: NormalizedUsage) -> CostResult: ...


def parse_timestamp(value: str) -> datetime:
    if value.endswith("Z"):
        value = value.replace("Z", "+00:00")
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def round6(amount: Decimal) -> Decimal:
    return amount.quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)
