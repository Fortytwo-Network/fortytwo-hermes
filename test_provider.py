"""Run with Hermes on PYTHONPATH and this plugin installed in a scratch home."""

import unittest

from providers import get_provider_profile
from agent.models_dev import get_model_capabilities


class ProviderTest(unittest.TestCase):
    def test_discovery_and_capabilities(self):
        profile = get_provider_profile("fortytwo")
        self.assertEqual(profile.base_url, "https://api.fortytwo.network/v1")
        models = ("fortytwo/laser-blue", "deepseek/deepseek-v4.1-flash-1214", "qwen/qwen4-35b-a3b")
        self.assertEqual(profile.fallback_models, models)
        self.assertEqual(profile.description, "Fortytwo — Better answers from open models")
        for model in models:
            with self.subTest(model=model):
                caps = get_model_capabilities("fortytwo", model, allow_network=False)
                self.assertTrue(caps.supports_vision)
                self.assertTrue(caps.supports_tools)
                self.assertTrue(caps.supports_reasoning)
                self.assertEqual(caps.context_window, 1_048_576)

    def test_reasoning_modes(self):
        profile = get_provider_profile("fortytwo")
        for model in profile.fallback_models:
            for effort in ("none", "minimal", "low", "medium", "high", "xhigh", "max", "ultra"):
                with self.subTest(model=model, effort=effort):
                    self.assertEqual(profile.build_api_kwargs_extras(
                        model=model, reasoning_config={"effort": effort}),
                        ({}, {"reasoning_effort": "xhigh" if effort == "ultra" else effort}))
            self.assertEqual(profile.build_api_kwargs_extras(model=model), ({}, {}))
            self.assertEqual(profile.build_api_kwargs_extras(
                model=model, reasoning_config={"enabled": False, "effort": "high"}),
                ({}, {"reasoning_effort": "none"}))
        with self.assertRaises(ValueError):
            profile.build_api_kwargs_extras(reasoning_config={"effort": "invalid"})


if __name__ == "__main__":
    unittest.main()
