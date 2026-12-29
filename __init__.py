"""Fortytwo provider for Hermes, using the public provider-profile API."""

from providers import register_provider
from providers.base import ProviderProfile

MODELS = ("fortytwo/laser-blue", "deepseek/deepseek-v4.1-flash-1214", "qwen/qwen4-35b-a3b")
EFFORTS = ("none", "minimal", "low", "medium", "high", "xhigh", "max")


class FortytwoProfile(ProviderProfile):
    def build_api_kwargs_extras(self, *, reasoning_config=None, **context):
        if reasoning_config is None:
            return {}, {}
        if reasoning_config.get("enabled") is False:
            return {}, {"reasoning_effort": "none"}
        effort = reasoning_config.get("effort")
        if effort is None:
            return {}, {}
        if effort == "ultra":
            effort = "xhigh"
        if effort not in EFFORTS:
            raise ValueError(f"Unsupported reasoning effort: {effort}")
        return {}, {"reasoning_effort": effort}


register_provider(FortytwoProfile(
    name="fortytwo",
    display_name="Fortytwo",
    description="Fortytwo — Better answers from open models",
    signup_url="https://platform.fortytwo.network",
    env_vars=("FORTYTWO_API_KEY",),
    base_url="https://api.fortytwo.network/v1",
    api_mode="chat_completions",
    fallback_models=MODELS,
    supports_streaming=True,
    supports_vision=True,
    default_headers={
        "HTTP-Referer": "https://github.com/Fortytwo-Network/fortytwo-hermes",
        "X-Title": "Hermes Agent via Fortytwo",
    },
    model_capabilities={model: {
        "supports_reasoning": True,
        "supports_vision": True,
        "supports_tools": True,
        "context_window": 1_048_576,
    } for model in MODELS},
))
