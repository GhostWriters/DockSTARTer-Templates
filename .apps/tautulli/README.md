# Tautulli

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/tautulli)

| **lsio** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/tautulli?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/tautulli) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-tautulli?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-tautulli) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Ftautulli-607D8B?style=flat-square&logo=github)](https://github.com/hotio/tautulli/pkgs/container/tautulli) [![GitHub Stars](https://img.shields.io/github/stars/hotio/tautulli?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/tautulli) |
| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-tautulli%2Ftautulli-607D8B?style=flat-square&logo=github)](https://github.com/Tautulli/Tautulli/pkgs/container/tautulli) [![GitHub Stars](https://img.shields.io/github/stars/Tautulli/Tautulli?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/Tautulli/Tautulli) |

## Description

[Tautulli](http://tautulli.com/) is a python based web application for
monitoring, analytics and notifications for [Plex Media Server](../plex/README.md).

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`TAUTULLI__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`TAUTULLI__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-tautulli/) `lscr.io/linuxserver/tautulli`, which supports [docker mods](https://dockstarter.com/images/linuxserver/) |
| `hotio` | [hotio's](https://hotio.dev/containers/tautulli/) `ghcr.io/hotio/tautulli`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |
| `official` | the developer's own [`ghcr.io/tautulli/tautulli`](https://docs.tautulli.com/installation) |

The settings in `.env.app.tautulli` are grouped by the image they apply to; the
other images ignore them.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.
