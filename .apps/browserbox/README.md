# BrowserBox

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/browserbox)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-browserbox%2Fbrowserbox-607D8B?style=flat-square&logo=github)](https://github.com/BrowserBox/BrowserBox/pkgs/container/browserbox) [![GitHub Stars](https://img.shields.io/github/stars/BrowserBox/BrowserBox?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/BrowserBox/BrowserBox) |
| ---: | --- |

## Description

[BrowserBox](https://browserbox.io/) is commercial self-hosted remote browser isolation software (Bring Your Own License / BYOL). Real Chromium runs inside the container on your server and streams pixels, audio, document previews, and DevTools views to any modern browser.

The container will not start without a valid license key (`LICENSE_KEY`) and explicit terms acceptance (`BBX_TEST_AGREEMENT='true'`). Get an evaluation or license at [browserbox.io/evaluate](https://browserbox.io/evaluate) or review licensing at [browserbox.io/pricing](https://browserbox.io/pricing):

- 14-day instant evaluation for eligible company domains: US$5 total for 2 concurrent sessions (includes a single-use US$5 discount code for a commercial license, valid 90 days)
- 14-day free evaluation for validated organizations (companies and universities): US$0, up to 2 concurrent sessions
- 7-day paid evaluation (any email address): US$29 per seat (1-10 seats), refunded after a commercial license payment clears
- Commercial licenses start at US$149 per seat per year (1 seat = 1 concurrent session); Non-Commercial is US$49 per seat per year with a 25-seat minimum (US$1,225/year)

## Install/Setup

1. Read both license documents before deploying:
    - DOSAYGO Terms: `https://dosaygo.com/terms.txt`
    - BrowserBox License: `https://github.com/BrowserBox/BrowserBox/blob/main/LICENSE.md`
2. Edit `.env.app.browserbox` (or `.env.app.browserbox<__instance>`):
    - Set `LICENSE_KEY` to your commercial or evaluation key.
    - Set `BBX_TEST_AGREEMENT='true'` after accepting the terms above (the container exits with code 2 while `'false'`).
    - Set `BBX_SERVICE_HOSTS` to a JSON object containing four distinct HTTPS hostnames you control (`main`, `audio`, `docs`, `devtools`).
3. Configure your TLS reverse proxy (Caddy, [Nginx](../nginx/README.md), or [Traefik](../traefik/README.md)) to terminate HTTPS for all four hostnames and forward HTTP and WebSocket traffic to BrowserBox. The template sets the container listener port from `BROWSERBOX<__INSTANCE>__PORT_8080` (default `8080`) and publishes it on the address in `BROWSERBOX<__INSTANCE>__IP_8080` (default `127.0.0.1`) so unencrypted HTTP is not exposed on external interfaces. Forward a host-local reverse proxy to `127.0.0.1:<port>`, or a reverse proxy on the same Docker network to `http://<container_name>:<port>`. Do not expose the unencrypted HTTP port directly to untrusted clients (if your reverse proxy runs on a separate trusted host, set `BROWSERBOX<__INSTANCE>__IP_8080` to this host's address on the network they share and restrict access with firewall rules). Requests whose `Host` header is not in `BBX_SERVICE_HOSTS` receive HTTP `421`.
4. Allocate at least 4 GB RAM on the host for Chromium workloads.
5. If `LOGIN_TOKEN` is left blank, BrowserBox generates a random token on first boot and writes the login URL inside the persistent `/home/bbuser` mount. Replace `<container_name>` with your instance's `BROWSERBOX<__INSTANCE>__CONTAINER_NAME` value (default `browserbox`, or e.g. `browserbox__<instance>` for named instances):

```bash
docker exec <container_name> cat /home/bbuser/.config/dosaygo/bbpro/login.link
```
