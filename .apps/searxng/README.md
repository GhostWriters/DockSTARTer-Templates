# SearXNG

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/searxng)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/searxng/searxng?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/searxng/searxng) [![GitHub Stars](https://img.shields.io/github/stars/searxng/searxng?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/searxng/searxng) |
| ---: | --- |

## Description

[SearXNG](https://docs.searxng.org/) is a free internet metasearch engine which aggregates results from more than 70 search services. Users are neither tracked nor profiled.

## Install/Setup

On first startup, SearXNG automatically generates `/etc/searxng/settings.yml` (including a random `secret_key`) inside your config directory.

- Set `SEARXNG_BASE_URL` in `.env.app.searxng` to match the URL you use to access SearXNG (for example `https://search.example.com/`).
- You can optionally set `SEARXNG_SECRET` in `.env.app.searxng` (for example generated with `openssl rand -hex 32`) or customize engines and formats (such as enabling `json` output for API clients) in `settings.yml`.
