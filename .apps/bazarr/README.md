# Bazarr

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/bazarr)

| **lsio** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/bazarr?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/bazarr) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-bazarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-bazarr) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Fbazarr-607D8B?style=flat-square&logo=github)](https://github.com/hotio/bazarr/pkgs/container/bazarr) [![GitHub Stars](https://img.shields.io/github/stars/hotio/bazarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/bazarr) |

## Description

[Bazarr](https://www.bazarr.media/) is a companion application to [Sonarr](../sonarr/README.md) and [Radarr](../radarr/README.md). It can manage and download subtitles based on your requirements. You define your preferences by TV show or movie and Bazarr takes care of everything for you.

[Bazarr+](../bazarrplus/README.md), an independent fork that also translates subtitles, is an app of its own.

## Install/Setup

By default, the DockSTARTer configuration of Bazarr will map to the following volumes:

```yaml
- ${DOCKER_VOLUME_STORAGE}:/storage
```

If you have any media outside of those locations, you'll need to create an [override](https://dockstarter.com/overrides/introduction/) specifically for those volumes.

### Choosing an Image

`BAZARR__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`BAZARR__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-bazarr/) `lscr.io/linuxserver/bazarr`, which supports [docker mods](https://dockstarter.com/images/linuxserver/) |
| `hotio` | [hotio's](https://hotio.dev/containers/bazarr/) `ghcr.io/hotio/bazarr`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |

The settings in `.env.app.bazarr` are grouped by the image they apply to; the
other image ignores them.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.
