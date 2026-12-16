# TubeHaus

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/tubehaus)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-biolend83%2Ftubehaus-607D8B?style=flat-square&logo=github)](https://github.com/biolend83/tubehaus/pkgs/container/tubehaus) [![GitHub Stars](https://img.shields.io/github/stars/biolend83/tubehaus?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/biolend83/tubehaus) |
| ---: | --- |

## Description

[TubeHaus](https://github.com/biolend83/tubehaus) is a self-hosted YouTube frontend (`tubehaus` + `tubehaus-web` Caddy + `bgutil-ytdlp-pot-provider`) with subscriptions, SponsorBlock, offline saving, and optional Cloudflare WARP routing.

## Install/Setup

Open the web UI at:

```text
http://<host-ip>:8080
```

Set `HT_PUBLIC_URL` in `.env.app.tubehaus` to your server's externally reachable URL (for example `http://<host-ip>:8080` or `https://tube.example.com`) so links and redirects work from remote devices. On first launch, check `docker logs tubehaus` for the initial setup code.
