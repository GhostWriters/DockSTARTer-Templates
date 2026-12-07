# Bazarr

[![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/bazarr?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/bazarr)
[![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-bazarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-bazarr)
[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/bazarr)

## Description

[Bazarr](https://www.bazarr.media/) is a companion application to Sonarr and Radarr. It can manage and download subtitles based on your requirements. You define your preferences by TV show or movie and Bazarr takes care of everything for you.

## Install/Setup

By default, the DockSTARTer configuration of Bazarr will map to the following volumes:

```yaml
- ${DOCKER_VOLUME_STORAGE}:/storage
```

If you have any media outside of those locations, you'll need to create an override using [override](https://dockstarter.com/overrides/introduction) specifically for those volumes.

### Choosing an Image

`BAZARR__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`BAZARR__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-bazarr/) `lscr.io/linuxserver/bazarr`, which supports [docker mods](https://mods.linuxserver.io/) through `DOCKER_MODS` |
| `hotio` | [hotio's](https://hotio.dev/containers/bazarr/) `ghcr.io/hotio/bazarr`, which has a built-in WireGuard VPN |

The settings in `.env.app.bazarr` are grouped by the image they apply to; the
other image ignores them.

To send the app's traffic through WireGuard with hotio's image, put your
WireGuard config at `~/.config/appdata/bazarr/wireguard/wg0.conf` (in your
`DOCKER_VOLUME_CONFIG` folder; the name follows `VPN_CONF`), then set
`VPN_ENABLED='true'` and `VPN_LAN_NETWORK` to your LAN, e.g. `192.168.1.0/24`,
so the web UI stays reachable. hotio's docs cover providers with automatic port
forwarding (`VPN_PROVIDER` `proton` or `pia`).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.
