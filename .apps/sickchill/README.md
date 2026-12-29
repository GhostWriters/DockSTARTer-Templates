# SickChill

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/sickchill)

| **official** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/sickchill/sickchill?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/sickchill/sickchill) [![GitHub Stars](https://img.shields.io/github/stars/SickChill/sickchill?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/SickChill/sickchill) |
| ---: | --- |
| **lsio** | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/sickchill?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/sickchill) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-sickchill?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-sickchill) |

## Description

[SickChill](https://github.com/SickChill/SickChill) is an Automatic Video
Library Manager for TV Shows. It watches for new episodes of your favorite
shows, and when they are posted it does its magic.

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`SICKCHILL__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`SICKCHILL__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `official` | the developer's own [`sickchill/sickchill`](https://github.com/SickChill/SickChill/wiki/Docker) |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/deprecated_images/docker-sickchill/) `lscr.io/linuxserver/sickchill`, which supports [docker mods](https://dockstarter.com/images/linuxserver/) |

linuxserver deprecated their image in July 2025, and its `latest` tag is empty.
With `lsio`, set a version as well. Their last one is `2024.3.1`, and
[earlier ones](https://hub.docker.com/r/linuxserver/sickchill/tags) are still
available:

```bash
SICKCHILL__IMAGE_SOURCE='lsio'
SICKCHILL__TAG='2024.3.1'
```

If `SICKCHILL__TAG` is already set to one of linuxserver's own tags, such as
`version-2024.3.1`, set `SICKCHILL__IMAGE_SOURCE` to `lsio` to keep it: the
official image doesn't have those tags. It does have `2024.3.1`.

Both images keep SickChill's files in the same config folder, and both run as
your user (`PUID`/`PGID`), so its shows and settings carry over from `lsio` to
`official`. Back up the folder first: newer versions of SickChill move settings
to other places in `config.ini`, so an older version no longer finds the ones
for download clients and search providers. Newer versions also have no
notifications for Boxcar2, Growl, Pushalot and Twilio anymore.

The settings in `.env.app.sickchill` are grouped by the image they apply to; the
other image ignores them.
