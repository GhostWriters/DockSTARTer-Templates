# Seerr

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/seerr)

| **hotio** (default) | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Fseerr-607D8B?style=flat-square&logo=github)](https://github.com/hotio/seerr/pkgs/container/seerr) [![GitHub Stars](https://img.shields.io/github/stars/hotio/seerr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/seerr) |
| ---: | --- |
| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-seerr--team%2Fseerr-607D8B?style=flat-square&logo=github)](https://github.com/seerr-team/seerr/pkgs/container/seerr) [![GitHub Stars](https://img.shields.io/github/stars/seerr-team/seerr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/seerr-team/seerr) |

## Description

[Seerr](https://seerr.dev/) is a request management and media discovery tool built to work with your existing [Plex](../plex/README.md) or [Jellyfin](../jellyfin/README.md) ecosystem.

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`SEERR__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`SEERR__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `hotio` | [hotio's](https://hotio.dev/containers/seerr/) `ghcr.io/hotio/seerr`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |
| `official` | the developer's own [`ghcr.io/seerr-team/seerr`](https://docs.seerr.dev/getting-started/docker) |

The VPN settings in `.env.app.seerr` only apply to hotio's image; the official
image ignores them.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Both images keep Seerr's files in the same config folder, and both run as your
user (`PUID`/`PGID`), so its settings carry over when you switch. Back up the
folder first anyway.
