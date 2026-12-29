# Octo

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/octo)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-winters27%2Focto-607D8B?style=flat-square&logo=github)](https://github.com/winters27/octo/pkgs/container/octo) [![GitHub Stars](https://img.shields.io/github/stars/winters27/octo?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/winters27/octo) |
| ---: | --- |

## Description

[Octo](https://github.com/winters27/octo) turns [Navidrome](../navidrome/README.md) into a self-hosted music service — search beyond your library, stream anything instantly, and keep what you love, powered by `octo-yt-dlp-shim`, `slskd`, and `octo-sonic`.

## Install/Setup

Point your Subsonic client (or Octo Web UI) to the port configured by `OCTO__PORT_8080` (default `5274`):

```text
http://<host-ip>:5274
```

1. Ensure the music directory configured in `OCTO__VOLUME_MUSIC` exists on the host before starting.
1. Configure `Subsonic__Url` in `.env.app.octo` (for example `http://navidrome:4533` if Navidrome runs on the same Docker network).
1. Set `SLSKD_SLSK_USERNAME` and `SLSKD_SLSK_PASSWORD` in `.env.app.octo-shared` for your Soulseek network account, and set `SLSKD_USERNAME` and `SLSKD_PASSWORD` in `.env.app.octo___slskd` for the `slskd` Web UI (required for `slskd` to start).

`slskd` binds its Web UI to `127.0.0.1:5030` by default (clear `OCTO___SLSKD__IP_5030` to open it from other computers) and shares your music folder with Soulseek peers on port `50300`.
