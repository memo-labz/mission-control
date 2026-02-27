from .anthropic_adapter import AnthropicAdapter
from .codex_adapter import CodexAdapter

ADAPTERS = {
    "anthropic": AnthropicAdapter(),
    "openai-codex": CodexAdapter(),
}


def get_adapter(provider: str):
    return ADAPTERS[provider]
