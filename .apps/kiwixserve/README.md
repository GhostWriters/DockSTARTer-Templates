# Kiwix-Serve

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/kiwixserve)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-kiwix%2Fkiwix--serve-607D8B?style=flat-square&logo=github)](https://github.com/kiwix/kiwix-tools/pkgs/container/kiwix-serve) [![GitHub Stars](https://img.shields.io/github/stars/kiwix/kiwix-tools?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/kiwix/kiwix-tools) |
| ---: | --- |

## Description

[Kiwix](https://www.kiwix.org/en/) lets you access free knowledge – even offline. Store Wikipedia or any website on your mobile phone or computer, easily.

## Install/Setup

Kiwix shows all `.zim` files in `~/.config/appdata/kiwixserve`, and needs at least one to start. Copy files there, or set `DOWNLOAD` in `.env.app.kiwixserve` to the URL of a file from the [Kiwix library](https://library.kiwix.org).

The container downloads that file again each time it starts, and some are over 100 GB. Clear `DOWNLOAD` once the file is there.

## Common Issues

The container runs as `PUID` and `PGID`, so its folder has to belong to them. If the log says that `/data` isn't writable, run:

```bash
sudo chown -R $USER:$USER ~/.config/appdata/kiwixserve
```
