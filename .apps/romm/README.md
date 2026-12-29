# RomM

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/romm)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/rommapp/romm?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/rommapp/romm) [![GitHub Stars](https://img.shields.io/github/stars/rommapp/romm?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/rommapp/romm) |
| ---: | --- |

## Description

[RomM](https://github.com/rommapp/romm) is a self-hosted ROM manager and player. It scans your game library, enriches it with metadata and artwork from providers such as IGDB and ScreenScraper, and lets you browse, download and play games from the browser.

## Install/Setup

RomM includes a bundled `romm-mariadb` database service, so no separate [MariaDB](../mariadb/README.md) app is required:

1. In `.env.app.romm-database`, set `DB_PASSWD` to a strong password.
1. In `.env.app.romm___mariadb`, set `MARIADB_ROOT_PASSWORD` to a strong root password.
1. In `.env.app.romm`, set `ROMM_AUTH_SECRET_KEY` to the output of `openssl rand -hex 32`.
1. Add metadata provider credentials (IGDB, ScreenScraper and others) in `.env.app.romm` as described in the [RomM documentation](https://docs.romm.app/latest/Getting-Started/Metadata-Providers/).
  Hasheous (ROM identification by file hash) is off by default, as it is upstream. Enabling it sends ROM hashes to the external Hasheous service.

Volumes:

- Your game library is mounted at `/romm/library` from `ROMM__VOLUME_LIBRARY` (default `${DOCKER_VOLUME_STORAGE}/romm/library`). It must follow RomM's [folder structure](https://docs.romm.app/latest/Getting-Started/Folder-Structure/).
- Uploaded saves and states, downloaded artwork, optional `config.yml` and the internal Redis cache are stored under `${DOCKER_VOLUME_CONFIG}/romm`.
- MariaDB data is stored under `${DOCKER_VOLUME_CONFIG}/romm-mariadb`.

RomM runs its own Redis/Valkey inside the container, so no separate cache container is needed.

For general assistance, visit our [support page](https://dockstarter.com/basics/support/).
