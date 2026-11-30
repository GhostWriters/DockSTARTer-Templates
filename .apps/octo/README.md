# Octo

[![GitHub Stars](https://img.shields.io/github/stars/winters27/octo?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/winters27/octo)
[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/octo)

## Description

[Octo](https://github.com/winters27/octo) is a Subsonic proxy for Navidrome that adds YouTube Music (`octo-yt-dlp-shim`), Soulseek (`slskd`), and sonic audio analysis (`octo-sonic`) for search, streaming, downloading, and radio.

## Install/Setup

Point your Subsonic client (or Octo Web UI) to:

```text
http://<host-ip>:5274
```

Configure `Subsonic__Url` in `.env.app.octo` (for example `http://navidrome:4533` if Navidrome runs on the same Docker network). `slskd` is available on port `5030` (default credentials `slskd` / `slskd`).
