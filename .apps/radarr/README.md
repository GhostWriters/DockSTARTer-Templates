# Radarr

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/radarr)

| **lsio** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/radarr?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/radarr) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-radarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-radarr) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Fradarr-607D8B?style=flat-square&logo=github)](https://github.com/hotio/radarr/pkgs/container/radarr) [![GitHub Stars](https://img.shields.io/github/stars/hotio/radarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/radarr) |

## Description

[Radarr](https://github.com/Radarr/Radarr) is a fork of [Sonarr](../sonarr/README.md) to work with movies
à la [Couchpotato](../couchpotato/README.md).

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`RADARR__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`RADARR__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-radarr/) `lscr.io/linuxserver/radarr`, which supports [docker mods](https://dockstarter.com/images/linuxserver/) |
| `hotio` | [hotio's](https://hotio.dev/containers/radarr/) `ghcr.io/hotio/radarr`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |

The settings in `.env.app.radarr` are grouped by the image they apply to; the
other image ignores them.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.
