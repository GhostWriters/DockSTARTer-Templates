# NZBHydra 2

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/nzbhydra2)

| **lsio** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/nzbhydra2?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/nzbhydra2) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-nzbhydra2?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-nzbhydra2) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Fnzbhydra2-607D8B?style=flat-square&logo=github)](https://github.com/hotio/nzbhydra2/pkgs/container/nzbhydra2) [![GitHub Stars](https://img.shields.io/github/stars/hotio/nzbhydra2?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/nzbhydra2) |

## Description

[NZBHydra 2](https://github.com/theotherp/nzbhydra2) is a meta search for NZB
indexers. It provides easy access to a number of raw and newznab based indexers.
You can search all your indexers from one place and use it as an indexer source
for tools like [Sonarr](../sonarr/README.md), [Radarr](../radarr/README.md) or [CouchPotato](../couchpotato/README.md).

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`NZBHYDRA2__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`NZBHYDRA2__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-nzbhydra2/) `lscr.io/linuxserver/nzbhydra2`, which supports [docker mods](https://dockstarter.com/images/linuxserver/) |
| `hotio` | [hotio's](https://hotio.dev/containers/nzbhydra2/) `ghcr.io/hotio/nzbhydra2`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |

The settings in `.env.app.nzbhydra2` are grouped by the image they apply to; the
other image ignores them.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.
