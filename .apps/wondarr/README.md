# Wondarr

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/wondarr)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-wulfftech%2Fwondarr-607D8B?style=flat-square&logo=github)](https://github.com/wulfftech/wondarr/pkgs/container/wondarr) [![GitHub Stars](https://img.shields.io/github/stars/wulfftech/wondarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/wulfftech/wondarr) |
| ---: | --- |

## Description

[Wondarr](https://wulfftech.github.io/wondarr/) is an \*arr for single songs.
It finds each song you want on Soulseek (slskd is bundled), YouTube Music,
torrents and usenet, checks it is the right recording, tags it and files it
into your music library.

## Install/Setup

`DOCKER_VOLUME_STORAGE` is mounted at `/storage`, as in your other DockSTARTer
apps, and `WONDARR_MEDIA_ROOT='/storage'` in `.env.app.wondarr` puts Wondarr's
library (`/storage/music`) and download folders (`/storage/downloads`) under it.
[qBittorrent](../qbittorrent/README.md), [SABnzbd](../sabnzbd/README.md) and [Plex](../plex/README.md) see the same paths, so you need no remote path
mapping or Plex path mapping, and torrent imports hard-link instead of copying.

To use another folder, change `WONDARR_MEDIA_ROOT` before Wondarr's first start,
and keep it in `/storage`. A library that already exists keeps its folder, which
you can change in Wondarr under **Settings → Library**.

Forward the Soulseek port (`WONDARR__PORT_50300`, default `50300`) on your
router for better Soulseek results. Keep the host port equal to the container
port: slskd tells the Soulseek network which port it listens on.

Then open `http://<host-ip>:1077` and follow
[First run](https://wulfftech.github.io/wondarr/getting-started/first-run/).

The login method and the path behind a reverse proxy aren't on Wondarr's Settings
page. Set them in `.env.app.wondarr`, where they are commented out, or in
Wondarr's `config.yml`. If both have a setting, the one in `.env.app.wondarr` is
used. [Configuration](https://wulfftech.github.io/wondarr/reference/configuration/)
explains all settings.

If you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).
