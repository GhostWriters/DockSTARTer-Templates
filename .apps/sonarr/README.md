# Sonarr

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/sonarr)

| **lsio** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/sonarr?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/sonarr) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-sonarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-sonarr) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Fsonarr-607D8B?style=flat-square&logo=github)](https://github.com/hotio/sonarr/pkgs/container/sonarr) [![GitHub Stars](https://img.shields.io/github/stars/hotio/sonarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/sonarr) |

## Description

[Sonarr](https://sonarr.tv/) formerly (NZBdrone) is a PVR for usenet and
bittorrent users. It can monitor multiple RSS feeds for new episodes of your
favorite shows and will grab, sort and rename them. It can also be configured to
automatically upgrade the quality of files already downloaded when a better
quality format becomes available.

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`SONARR__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`SONARR__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-sonarr/) `lscr.io/linuxserver/sonarr`, which supports [docker mods](https://dockstarter.com/images/linuxserver/) |
| `hotio` | [hotio's](https://hotio.dev/containers/sonarr/) `ghcr.io/hotio/sonarr`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |

The settings in `.env.app.sonarr` are grouped by the image they apply to; the
other image ignores them.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.
