# Prowlarr

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/prowlarr)

| **lsio** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/prowlarr?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/prowlarr) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-prowlarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-prowlarr) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Fprowlarr-607D8B?style=flat-square&logo=github)](https://github.com/hotio/prowlarr/pkgs/container/prowlarr) [![GitHub Stars](https://img.shields.io/github/stars/hotio/prowlarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/prowlarr) |

## Description

[Prowlarr](https://github.com/Prowlarr/Prowlarr) is an indexer manager/proxy
built on the popular arr .net/reactjs base stack to integrate with your various
PVR apps. Prowlarr supports both Torrent Trackers and Usenet Indexers. It
integrates seamlessly with [Sonarr](../sonarr/README.md), [Radarr](../radarr/README.md), [Lidarr](../lidarr/README.md), and [Readarr](../readarr/README.md) offering complete
management of your indexers with no per app Indexer setup required (we do it all).

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`PROWLARR__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`PROWLARR__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-prowlarr/) `lscr.io/linuxserver/prowlarr`, which supports [docker mods](https://dockstarter.com/images/linuxserver/) |
| `hotio` | [hotio's](https://hotio.dev/containers/prowlarr/) `ghcr.io/hotio/prowlarr`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |

The settings in `.env.app.prowlarr` are grouped by the image they apply to; the
other image ignores them.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.
