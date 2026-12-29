# Fortytwo for Hermes

[![Discord](https://img.shields.io/badge/discord-join-7289da)](https://discord.gg/fortytwo)
[![X Fortytwo](https://img.shields.io/twitter/follow/fortytwo?style=social)](https://x.com/fortytwo)

Adds [Fortytwo](https://fortytwo.network) as a model provider to [Hermes Agent](https://hermes-agent.nousresearch.com). After install, Fortytwo appears in `hermes model` next to the built-in providers, with streaming, tool calls, image input and reasoning.

Setup guide: [Connect Hermes Agent](https://docs.fortytwo.network/agents/hermes-agent) in the Fortytwo docs. The guide also covers connecting through a custom endpoint.

Requires Hermes 0.22.5 or later.

## Install

```sh
hermes plugins install fortytwo-provider
```

The [catalogue entry](https://github.com/NousResearch/hermes-agent/pull/147925) is merged and pins a reviewed commit. New versions become available through the catalogue after its SHA is updated.

To remove it: `hermes plugins remove fortytwo-provider`.

## Add your API key

Create a key on the [API keys](https://platform.fortytwo.network/api-keys) page of the Fortytwo Platform, then use one of these:

- Run `hermes model`, choose **Fortytwo** and enter the key when prompted. Hermes manages the saved credential.
- Or set an environment variable before you start Hermes:

  ```sh
  export FORTYTWO_API_KEY="your-api-key"
  ```

## Select the model

Run `hermes model`, choose the Fortytwo provider and select a model from the table below. Hermes saves your selection as the default. From the command line:

```sh
hermes --provider fortytwo --model fortytwo/laser-blue
```

## Models

| Model ID | Name | Context (tokens) | Max output (tokens) | Input | Input price (USD / 1M tokens) | Output price (USD / 1M tokens) | Cached input price (USD / 1M tokens) |
|---|---|---|---|---|---|---|---|
| `fortytwo/laser-blue` | Laser Blue | 1,048,576 | 393,216 | text, image | 0.225 | 0.9 | 0.004 |
| `deepseek/deepseek-v4.1-flash-1214` | DeepSeek V4.1 Flash 1214 | 1,048,576 | 393,216 | text, image | 0.15 | 0.6 | 0.003 |
| `qwen/qwen4-35b-a3b` | Qwen4 35B-A3B | 1,048,576 | 131,072 | text, image | 0.06 | 0.36 | 0.003 |

Prices are standard rates before promotions. Current models: [Models](https://docs.fortytwo.network/docs/models). Current prices: [Pricing](https://docs.fortytwo.network/docs/pricing).

## Reasoning

Use `--reasoning xhigh` when starting Hermes, or configure reasoning through `hermes model`. Fortytwo recommends **xhigh**.

The plugin forwards `none`, `minimal`, `low`, `medium`, `high`, `xhigh` and `max` unchanged. Hermes's `ultra` maps to `xhigh`. Disabling reasoning sends `none`. An unset effort uses the API default (`medium`). Hermes reads Fortytwo's `reasoning` response field natively. Reasoning tokens count against the output limit.

## Environment variables

| Variable | Meaning |
|---|---|
| `FORTYTWO_API_KEY` | API key, sent as the Bearer token. Not needed if you added the key through `hermes model` |

## Troubleshooting

- **Fortytwo is not in `hermes model`.** Check `hermes plugins list` and enable the plugin with `hermes plugins enable fortytwo-provider`, then restart Hermes. Hermes 0.22.5 or later is required.
- **Other problems.** See [Common problems](https://docs.fortytwo.network/docs/support-common-problems) or ask on [Discord](https://discord.gg/fortytwo).

## Development

Validate a local checkout with your Hermes installation:

```sh
hermes plugins validate /path/to/fortytwo-hermes --install-deps
```

No additional Python dependencies are required. `test_provider.py` checks discovery, model capabilities and reasoning settings; run it with the Hermes Python environment and the plugin installed in a temporary `HERMES_HOME`.

## Data and permissions

Hermes sends prompts, images and tool results to `https://api.fortytwo.network/v1` using your configured key. Requests carry `HTTP-Referer` identifying this repository and `X-Title: Hermes Agent via Fortytwo` for application attribution. There is no separate telemetry endpoint. Backend attribution reporting has not yet been verified.

The plugin registers only a provider profile. It does not read credential files, run shell commands, start background processes, patch Hermes or update itself. Credentials and transport are managed by Hermes. Catalogue updates require a reviewed SHA bump.

## License

[MIT](LICENSE)
