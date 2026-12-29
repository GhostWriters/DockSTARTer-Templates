# Petio

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/petio)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-petio--team%2Fpetio-607D8B?style=flat-square&logo=github)](https://github.com/petio-team/petio/pkgs/container/petio) [![GitHub Stars](https://img.shields.io/github/stars/petio-team/petio?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/petio-team/petio) |
| ---: | --- |

## Description

[Petio](https://petio.tv/) is a third party companion app available to [Plex](../plex/README.md) server owners to allow their users to request, review and discover content. The app is built to appear instantly familiar and intuitive to even the most tech-agnostic users. Petio will help you manage requests from your users, connect to other third party apps such as [Sonarr](../sonarr/README.md) and [Radarr](../radarr/README.md), notify users when content is available and track request progress. Petio also allows users to discover media both on and off your server, quickly and easily find related content and review to leave their opinion for other users.

## Install/Setup

The `latest` image is only for x86. On ARM, use the `nightly` one in `.env`:

```bash
PETIO__TAG='nightly'
```

This container requires a mongodb instance that is not included in DockSTARTer. You can add mongodb to your override using the example below.

### Example Docker Compose Override

```yaml
services:
  mongo:
    container_name: mongo
    environment:
      - TZ=${TZ}
    hostname: ${DOCKER_HOSTNAME}
    image: mongo:4.4
    ports:
      - 27017:27017
    restart: unless-stopped
    user: ${PUID}:${PGID}
    volumes:
      - /etc/localtime:/etc/localtime:ro
      - ${DOCKER_VOLUME_CONFIG}/mongo:/data/configdb
      - ${DOCKER_VOLUME_CONFIG}/mongo/db:/data/db
```
