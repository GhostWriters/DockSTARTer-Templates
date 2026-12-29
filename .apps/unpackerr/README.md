# Unpackerr

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/unpackerr)

| **official** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/golift/unpackerr?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/golift/unpackerr) [![GitHub Stars](https://img.shields.io/github/stars/Unpackerr/unpackerr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/Unpackerr/unpackerr) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Funpackerr-607D8B?style=flat-square&logo=github)](https://github.com/hotio/unpackerr/pkgs/container/unpackerr) [![GitHub Stars](https://img.shields.io/github/stars/hotio/unpackerr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/unpackerr) |

## Description

Unpackerr runs as a daemon on your download host. It checks for completed
downloads and extracts them so [Radarr](../radarr/README.md), [Lidarr](../lidarr/README.md), [Sonarr](../sonarr/README.md), and [Readarr](../readarr/README.md) may import
them. There are a handful of options out there for extracting and deleting files
after your client downloads them. I just didn't care for any of them, so I wrote
my own. I wanted a small single-binary with reasonable logging that can extract
downloaded archives and clean up the mess after they've been imported.

## Install/Setup

Unpackerr has a web page on port 5656. Log in as `admin`; the first start writes
the password to the log:

```bash
docker logs unpackerr
```

Change it under Settings > Web server. If you lost it, reset it and start
Unpackerr again; this prints a new one:

```bash
docker stop unpackerr
docker run --rm --user "$(id -u):$(id -g)" -v ~/.config/appdata/unpackerr:/config golift/unpackerr --reset
docker start unpackerr
```

Set up Sonarr, Radarr, Lidarr and Readarr either on that page or in
`.env.app.unpackerr`, where each one needs its API key. A setting with a value in
`.env.app.unpackerr` can't be changed on the page; a blank one can.

`UN_FOLDER_0_PATH` is for archives that none of these apps handle: Unpackerr
extracts everything that arrives in that folder. Leave it blank if you don't need
that.

### Choosing an Image

`UNPACKERR__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`UNPACKERR__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `official` | the developer's own [`golift/unpackerr`](https://unpackerr.zip/docs/install/docker) |
| `hotio` | [hotio's](https://hotio.dev/containers/unpackerr/) `ghcr.io/hotio/unpackerr` |

hotio stopped updating their image in August 2026, at version 0.15.2. Later
versions fix ways for a harmful archive to write files outside of its folder.
hotio's image also has no web page, and this template has no settings for its VPN.

Both images keep their files in the same config folder and use the same
`.env.app.unpackerr`. A few things differ when you go from `hotio` to `official`;
back up the config folder first:

- `UNPACKERR__TAG`: the images have different tags, apart from `latest`.
- `UN_WHISPARR_0_URL` and `UN_WHISPARR_0_API_KEY`: use
  `UN_RADARR_whisparr_URL` and `UN_RADARR_whisparr_API_KEY` instead.
- `UN_DELETE_DELAY`: use `UN_SONARR_0_DELETE_DELAY` and the same for the other
  apps.
- `UN_FOLDERS_INTERVAL`: use `UN_FOLDER_0_INTERVAL`.

To go back to `hotio`, restore that backup, or delete `unpackerr.conf` in the config
folder: hotio's image doesn't start with a file that the official image has
changed.
