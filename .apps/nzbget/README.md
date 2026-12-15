# NZBGet

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/nzbget)

| **lsio** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/nzbget?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/nzbget) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-nzbget?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-nzbget) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Fnzbget-607D8B?style=flat-square&logo=github)](https://github.com/hotio/nzbget/pkgs/container/nzbget) [![GitHub Stars](https://img.shields.io/github/stars/hotio/nzbget?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/nzbget) |
| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/nzbgetcom/nzbget?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/nzbgetcom/nzbget) [![GitHub Stars](https://img.shields.io/github/stars/nzbgetcom/nzbget?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/nzbgetcom/nzbget) |

## Description

[NZBGet](https://nzbget.com/) is a usenet downloader, written in C++ and
designed with performance in mind to achieve maximum download speed by using
very little system resources.

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`NZBGET__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`NZBGET__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-nzbget/) `lscr.io/linuxserver/nzbget`, which supports [docker mods](https://dockstarter.com/images/linuxserver/) |
| `hotio` | [hotio's](https://hotio.dev/containers/nzbget/) `ghcr.io/hotio/nzbget`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |
| `official` | the developer's own [`nzbgetcom/nzbget`](https://github.com/nzbgetcom/nzbget/blob/develop/docker/README.md) |

The settings in `.env.app.nzbget` are grouped by the image they apply to; the
other images ignore them.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.

### Default Login

Every image starts NZBGet with its stock login, username `nzbget` and password
`tegbzn6789`. Change it straight away in NZBGet's Settings → Security. With
linuxserver's or the official image you can set it instead with `NZBGET_USER`
and `NZBGET_PASS` in `.env.app.nzbget`, which apply on every start.
