# Paperless-ngx

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/paperlessngx)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-paperless--ngx%2Fpaperless--ngx-607D8B?style=flat-square&logo=github)](https://github.com/paperless-ngx/paperless-ngx/pkgs/container/paperless-ngx) [![GitHub Stars](https://img.shields.io/github/stars/paperless-ngx/paperless-ngx?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/paperless-ngx/paperless-ngx) |
| ---: | --- |

## Description

[Paperless-ngx](https://docs.paperless-ngx.com/) is a community-supported
open-source document management system that transforms your physical
documents into a searchable online archive so you can keep less paper.

## Install/Setup

This app includes the required PostgreSQL and Redis services. Before you start
it:

1. In `.env.app.paperlessngx-database`, set `PAPERLESS_DBPASS` to a strong password.
1. In `.env.app.paperlessngx`, set `PAPERLESS_SECRET_KEY` to the output of `openssl rand -hex 32`. Paperless-ngx 3 doesn't start without it.

Then open `http://<host-ip>:8000` and create your account.

[Configuration](https://docs.paperless-ngx.com/configuration/) explains all
settings. You can add any of them to `.env.app.paperlessngx`.

### Storing Your Documents Somewhere Else

These variables in `.env` set the folders on your system. By default, they are in
Paperless-ngx's config folder:

| Variable | Folder |
| --- | --- |
| `PAPERLESSNGX__VOLUME_MEDIA` | your documents |
| `PAPERLESSNGX__VOLUME_CONSUME` | where you put new documents to import |
| `PAPERLESSNGX__VOLUME_EXPORT` | exported documents |

For example, `PAPERLESSNGX__VOLUME_MEDIA="${DOCKER_VOLUME_STORAGE?}/paperlessngx/media"`
stores your documents in your storage folder. If you already have documents, stop
Paperless-ngx and move everything in the old folder to the new one first.

If the consume folder is on a network share, set
`PAPERLESS_CONSUMER_POLLING_INTERVAL` to a number of seconds, such as `60`. The
system may not report new files there.

The database and the search index stay in the config folder.

### Upgrading from Version 2

Version 3 can only upgrade from 2.20.15. If your version is older, set
`PAPERLESSNGX__TAG='2.20.15'` in `.env` and start Paperless-ngx once. Then set
`PAPERLESS_SECRET_KEY`, set the tag back to `latest`, and start it again. The
[migration guide](https://docs.paperless-ngx.com/migration-v3/) lists what else
has changed.
