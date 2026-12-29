# Requestrr

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/requestrr)

| **official** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/thomst08/requestrr?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/thomst08/requestrr) [![GitHub Stars](https://img.shields.io/github/stars/thomst08/requestrr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/thomst08/requestrr) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Frequestrr-607D8B?style=flat-square&logo=github)](https://github.com/hotio/requestrr/pkgs/container/requestrr) [![GitHub Stars](https://img.shields.io/github/stars/hotio/requestrr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/requestrr) |

## Description

[Requestrr](https://github.com/thomst08/requestrr/wiki) is a chatbot used to simplify using services like [Sonarr](../sonarr/README.md)/[Radarr](../radarr/README.md)/[Lidarr](../lidarr/README.md)/[Overseerr](../overseerr/README.md)/[Ombi](../ombi/README.md) via the use of chat!

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`REQUESTRR__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`REQUESTRR__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `official` | the developer's own image, `thomst08/requestrr` |
| `hotio` | [hotio's](https://hotio.dev/containers/requestrr/) `ghcr.io/hotio/requestrr`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |

The settings in `.env.app.requestrr` are grouped by the image they apply to.
Those under "Used with any image", such as `REQUESTRR_BASE_URL`, apply to both;
the others only to their own image.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.

The official image runs as root, so files it wrote into the config folder may be
owned by root. hotio's image runs as your user: after switching to it, change
the ownership of Requestrr's own files (for example `settings.json`) to your
user if Requestrr can't save its settings.
