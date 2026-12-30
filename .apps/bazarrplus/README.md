# Bazarr+

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/bazarrplus)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-lavx%2Fbazarr-607D8B?style=flat-square&logo=github)](https://github.com/LavX/bazarr/pkgs/container/bazarr) [![GitHub Stars](https://img.shields.io/github/stars/LavX/bazarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/LavX/bazarr) |
| ---: | --- |

## Description

[Bazarr+](https://lavx.github.io/bazarr/) finds subtitles for movies, TV and
sports, with or without a library. It's an independent fork of
[Bazarr](../bazarr/README.md) that adds searching for any title, translation,
its own subtitle editor, and more than one [Sonarr](../sonarr/README.md) or
[Radarr](../radarr/README.md) server.

## Install/Setup

Open `http://<host-ip>:6767`, with the port that you set in
`BAZARRPLUS__PORT_6767`, and follow the set-up wizard. Set a password there or in
Bazarr+'s settings: without one, anyone on your network can use it.

Without a login, Bazarr+ answers only to IP addresses and local names. To open it
by your own domain name, set a login (recommended) or list the name in
`BAZARR_ALLOWED_HOSTS` in `.env.app.bazarrplus`.

`DOCKER_VOLUME_STORAGE` is mounted at `/storage`, as in your other DockSTARTer
apps, so Bazarr+ sees the same paths as Sonarr and Radarr.

Some subtitle providers need [FlareSolverr](../flaresolverr/README.md). Enable
it as well, then set `FLARESOLVERR_URL='http://flaresolverr:8191/v1'` in
`.env.app.bazarrplus`.

### Moving from Bazarr

Bazarr+ takes over Bazarr's settings, history and database, but Bazarr can't use
them anymore afterwards. So give Bazarr+ a copy, before you start it for the
first time:

1. Stop Bazarr: `docker stop bazarr`
1. Copy its folder: `cp -a ~/.config/appdata/bazarr/. ~/.config/appdata/bazarrplus`
1. In DockSTARTer, disable Bazarr and enable BazarrPlus, then start your apps.
1. Look at **Subtitle Hub** in Bazarr+: a subtitle provider that Bazarr+ doesn't have, such as Podnapisi, is gone from your list.

To go back, disable BazarrPlus and enable Bazarr again. Its folder is as you left
it. Both use port 6767 by default, so change `BAZARRPLUS__PORT_6767` if you want
to run them side by side.

The [migration guide](https://lavx.github.io/bazarr/guides/migration.html) tells
you what changes.

### Letting Bazarr+ run other containers

Its Plugin Hub can start and stop FlareSolverr, AI Harness and Whisper GPU
containers by itself. For that, Bazarr+ needs access to Docker, which gives it
full control of your system, so the template leaves it off. To turn it on, set
`BAZARR_MANAGED_CONTAINERS='true'` in `.env.app.bazarrplus` and add this to
`docker-compose.override.yml`, with the number that
`stat -c '%g' /var/run/docker.sock` shows instead of `999`:

```yaml
services:
  bazarrplus:
    group_add:
      - "999"
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock
```

[Managed services](https://github.com/LavX/bazarr/blob/master/docs/managed-services.md)
has the details, and describes a safer way with a socket proxy.
