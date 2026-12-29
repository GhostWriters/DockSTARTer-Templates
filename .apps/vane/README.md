# Vane

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/vane)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/itzcrazykns1337/vane?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/itzcrazykns1337/vane) [![GitHub Stars](https://img.shields.io/github/stars/ItzCrazyKns/Vane?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/ItzCrazyKns/Vane) |
| ---: | --- |

## Description

[Vane](https://github.com/ItzCrazyKns/Vane) (formerly Perplexica) is a privacy-focused AI answering engine and open-source alternative to Perplexity. It searches the web via [SearXNG](../searxng/README.md) and uses local (Ollama) or cloud LLMs to provide cited answers.

## Install/Setup

Vane requires a SearXNG instance with JSON output enabled:

1. Enable `searxng` in DockSTARTer (or point `SEARXNG_API_URL` in `.env.app.vane` to your existing SearXNG URL, default `http://searxng:8080`).
1. Ensure `json` is enabled under `search.formats` in SearXNG's `settings.yml`:

```yaml
search:
  formats:
    - html
    - json
```

1. Open Vane at `http://localhost:3000` (or your configured port) and configure your LLM provider (Ollama, OpenAI, Anthropic, Groq, etc.) in the web UI.
