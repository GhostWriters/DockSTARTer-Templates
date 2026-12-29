# Jellyfin

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/jellyfin)

| **lsio** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/jellyfin?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/jellyfin) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-jellyfin?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-jellyfin) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Fjellyfin-607D8B?style=flat-square&logo=github)](https://github.com/hotio/jellyfin/pkgs/container/jellyfin) [![GitHub Stars](https://img.shields.io/github/stars/hotio/jellyfin?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/jellyfin) |
| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/jellyfin/jellyfin?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/jellyfin/jellyfin) [![GitHub Stars](https://img.shields.io/github/stars/jellyfin/jellyfin?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/jellyfin/jellyfin) |

## Description

[Jellyfin](http://jellyfin.org/) is a free software media system that puts you
in control of managing and streaming your media. It is an alternative to the
proprietary [Emby](../emby/README.md) and [Plex](../plex/README.md), to provide media from a dedicated server to end-user
devices via multiple apps. Jellyfin is descended from Emby's 3.5.2 release and
ported to the .NET Core framework to enable full cross-platform support. There
are no strings attached, no premium licenses or features, and no hidden agendas:
just a team who wants to build something better and work together to achieve it.

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`JELLYFIN__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`JELLYFIN__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-jellyfin/) `lscr.io/linuxserver/jellyfin`, which supports [docker mods](https://dockstarter.com/images/linuxserver/) |
| `hotio` | [hotio's](https://hotio.dev/containers/jellyfin/) `ghcr.io/hotio/jellyfin`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |
| `official` | the developer's own [`jellyfin/jellyfin`](https://jellyfin.org/docs/general/installation/container/) |

The settings in `.env.app.jellyfin` are grouped by the image they apply to; the
other images ignore them.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.

The official image runs as your user (`PUID`/`PGID`) and keeps its cache,
including transcodes, in the `cache` folder inside the config folder, as
linuxserver's does. It doesn't use `JELLYFIN__VOLUME_TRANSCODEDIR`. For hardware acceleration with the
`JELLYFIN__DEVICES` setting, also give it the devices' group in an
[override](https://dockstarter.com/overrides/introduction/), e.g. the `render`
group's ID from `getent group render`:

```yaml
services:
  jellyfin:
    group_add:
      - "105"
```
