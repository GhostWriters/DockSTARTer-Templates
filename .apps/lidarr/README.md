# Lidarr

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/lidarr)

| **lsio** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/lidarr?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/lidarr) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-lidarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-lidarr) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Flidarr-607D8B?style=flat-square&logo=github)](https://github.com/hotio/lidarr/pkgs/container/lidarr) [![GitHub Stars](https://img.shields.io/github/stars/hotio/lidarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/lidarr) |

## Description

[Lidarr](https://lidarr.audio/) is a music collection manager for Usenet and
BitTorrent users. It can monitor multiple RSS feeds for new tracks from your
favorite artists and will grab, sort and rename them. It can also be configured
to automatically upgrade the quality of files already downloaded when a better
quality format becomes available.

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`LIDARR__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`LIDARR__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-lidarr/) `lscr.io/linuxserver/lidarr`, which supports [docker mods](https://dockstarter.com/images/linuxserver/) |
| `hotio` | [hotio's](https://hotio.dev/containers/lidarr/) `ghcr.io/hotio/lidarr`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |

The settings in `.env.app.lidarr` are grouped by the image they apply to; the
other image ignores them.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.
