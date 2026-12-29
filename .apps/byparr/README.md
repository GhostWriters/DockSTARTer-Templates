# Byparr

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/byparr)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-thephaseless%2Fbyparr-607D8B?style=flat-square&logo=github)](https://github.com/ThePhaseless/Byparr/pkgs/container/byparr) [![GitHub Stars](https://img.shields.io/github/stars/ThePhaseless/Byparr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/ThePhaseless/Byparr) |
| ---: | --- |

## Description

[Byparr](https://github.com/ThePhaseless/Byparr) is a self-hosted scraping engine and FastAPI-based service designed as a modern, drop-in replacement for [FlareSolverr](../flaresolverr/README.md) in the `*arr` stack (such as [Prowlarr](../prowlarr/README.md) and [Jackett](../jackett/README.md)). It utilizes `invisible_playwright` and Camoufox to bypass modern JavaScript challenges and bot protections (such as Cloudflare Turnstile, reCAPTCHA, and hCaptcha).

## Install/Setup

Access the service locally or configure indexers using:

```text
http://127.0.0.1:8191
```

Configure Byparr as a FlareSolverr indexer proxy:

- **Prowlarr** (appends `/v1` automatically): `http://byparr:8191` (Docker bridge) or `http://127.0.0.1:8191` (local host).
- **Jackett** (requires `/v1` in the URL): `http://byparr:8191/v1` (Docker bridge) or `http://127.0.0.1:8191/v1` (local host).

## Security

Byparr exposes an unauthenticated API that instructs a headless browser to retrieve arbitrary URLs. To prevent Server-Side Request Forgery (SSRF) and abuse by unauthenticated network callers, the default port mapping binds strictly to loopback (`BYPARR__IP_8191='127.0.0.1'`). If you need to access Byparr from outside the local machine, place it behind an authenticating reverse proxy (such as [Nginx](../nginx/README.md), [Traefik](../traefik/README.md), or Authelia/Authentik) or restrict network access using a firewall (such as UFW) rather than exposing the port to all interfaces.
