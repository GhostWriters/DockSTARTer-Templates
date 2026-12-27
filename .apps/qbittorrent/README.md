# qBittorrent

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/qbittorrent)

| **lsio** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/qbittorrent?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/qbittorrent) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-qbittorrent?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-qbittorrent) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Fqbittorrent-607D8B?style=flat-square&logo=github)](https://github.com/hotio/qbittorrent/pkgs/container/qbittorrent) [![GitHub Stars](https://img.shields.io/github/stars/hotio/qbittorrent?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/qbittorrent) |
| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/qbittorrentofficial/qbittorrent-nox?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/qbittorrentofficial/qbittorrent-nox) [![GitHub Stars](https://img.shields.io/github/stars/qbittorrent/docker-qbittorrent-nox?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/qbittorrent/docker-qbittorrent-nox) |

## Description

The [qBittorrent](https://www.qbittorrent.org/) project aims to provide an
open-source software alternative to µTorrent. qBittorrent is based on the Qt
toolkit and libtorrent-rasterbar library.

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`QBITTORRENT__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`QBITTORRENT__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-qbittorrent/) `lscr.io/linuxserver/qbittorrent`, which supports [docker mods](https://dockstarter.com/images/linuxserver/) |
| `hotio` | [hotio's](https://hotio.dev/containers/qbittorrent/) `ghcr.io/hotio/qbittorrent`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |
| `official` | the developer's own [`qbittorrentofficial/qbittorrent-nox`](https://github.com/qbittorrent/docker-qbittorrent-nox) |

The settings in `.env.app.qbittorrent` are grouped by the image they apply to; the
other images ignore them.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.

hotio's image picks its libtorrent version with `LIBTORRENT` (`v1` or `v2`).

The official image shows qBittorrent's legal notice in its log at every start
until you confirm it by setting `QBT_LEGAL_NOTICE='confirm'` in
`.env.app.qbittorrent`:

> qBittorrent is a file sharing program. When you run a torrent, its data will
> be made available to others by means of upload. Any content you share is your
> sole responsibility.

On its first start, the official image prints a temporary web UI password to
its log (`docker logs qbittorrent`). Its stop time is 30 minutes, as
qBittorrent's docs recommend, so it has time to save its data.
