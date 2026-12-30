# DoplarrRS

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/doplarrrs)

| **official** (default) | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-activexray%2Fdoplarr__rs-607D8B?style=flat-square&logo=github)](https://github.com/activexray/doplarr_rs/pkgs/container/doplarr_rs) [![GitHub Stars](https://img.shields.io/github/stars/activexray/doplarr_rs?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/activexray/doplarr_rs) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Fdoplarr-607D8B?style=flat-square&logo=github)](https://github.com/hotio/doplarr/pkgs/container/doplarr) [![GitHub Stars](https://img.shields.io/github/stars/hotio/doplarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/doplarr) |
| **lsio** | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/doplarr_rs?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/doplarr_rs) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-doplarr_rs?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-doplarr_rs) |

## Description

[DoplarrRS](https://github.com/activexray/doplarr_rs) is an \*arr Request Bot for Discord

## Install/Setup

1. Create a Discord bot, as the [DoplarrRS documentation](https://github.com/activexray/doplarr_rs) describes, and put its token in `DISCORD__TOKEN` in `.env.app.doplarrrs`.
2. Set `OVERSEERR__API` there to the API key of [Seerr](../seerr/README.md). To use [Radarr](../radarr/README.md) and [Sonarr](../sonarr/README.md) without Seerr, leave that one blank and set `RADARR__API` and `SONARR__API`.
3. With another image than the official one, look through its [config file](#the-config-file).

To move from the deprecated [Doplarr](../doplarr/README.md) app, see the [migration instructions](https://github.com/activexray/doplarr_rs/blob/main/MIGRATING.md).

### Choosing an Image

`DOPLARRRS__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`DOPLARRRS__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `official` | the developer's own `ghcr.io/activexray/doplarr_rs`, set up with variables |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-doplarr_rs/) `lscr.io/linuxserver/doplarr_rs`, which has a config file and supports [docker mods](https://dockstarter.com/images/linuxserver/) |
| `hotio` | [hotio's](https://hotio.dev/containers/doplarr/) `ghcr.io/hotio/doplarr`, which has a config file and a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |

The variables only cover the logins, the addresses and the log level. For
anything else, such as more commands, a fixed quality profile or requests in 4K,
use `lsio` or `hotio`.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

### The Config File

The `lsio` and `hotio` images are set up in
`~/.config/appdata/doplarrrs/config.toml`. If there's none yet, DockSTARTer
creates one that uses Seerr. It has `${NAME}` where the value of a variable in
`.env.app.doplarrrs` goes; DoplarrRS doesn't start if one of those is blank. To
use Radarr and Sonarr without Seerr, change the file as its comments describe,
then run `docker restart doplarrrs`.

Older versions of DockSTARTer don't create the file. The image then does, but as
an example that doesn't use the variables: replace what's in it with
[the template's](https://github.com/GhostWriters/DockSTARTer-Templates/blob/main/.apps/doplarrrs/config-lsio/doplarrrs/config.toml).

The [example](https://github.com/activexray/doplarr_rs/blob/main/config.example.toml)
explains everything that the file can have.

To use a config file with the official image as well, create
`~/.config/appdata/doplarrrs/config.toml` yourself, then mount it in
`docker-compose.override.yml`. The variables are ignored then, except where the
file has them:

```yaml
services:
  doplarrrs:
    volumes:
      - ${DOCKER_VOLUME_CONFIG?}/doplarrrs/config.toml:/config.toml:ro
```
