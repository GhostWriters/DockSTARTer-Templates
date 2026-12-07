# Requestrr

[![Docker Pulls](https://img.shields.io/docker/pulls/thomst08/requestrr?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/thomst08/requestrr)
[![GitHub Stars](https://img.shields.io/github/stars/thomst08/requestrr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/thomst08/requestrr)
[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/requestrr)

## Description

[Requestrr](https://github.com/thomst08/requestrr/wiki) is a chatbot used to simplify using services like Sonarr/Radarr/Lidarr/Overseerr/Ombi via the use of chat!

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`REQUESTRR__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`REQUESTRR__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `thomst08` | thomst08's `thomst08/requestrr`, the developer's own image |
| `hotio` | [hotio's](https://hotio.dev/containers/requestrr/) `ghcr.io/hotio/requestrr`, which has a built-in WireGuard VPN |

The settings in `.env.app.requestrr` are grouped by the image they apply to.
Those under "Used with any image", such as `REQUESTRR_BASE_URL`, apply to both;
the others only to their own image.

To send the app's traffic through WireGuard with hotio's image, put your
WireGuard config at `~/.config/appdata/requestrr/wireguard/wg0.conf` (in your
`DOCKER_VOLUME_CONFIG` folder; the name follows `VPN_CONF`), then set
`VPN_ENABLED='true'` and `VPN_LAN_NETWORK` to your LAN, e.g. `192.168.1.0/24`,
so the web UI stays reachable. hotio's docs cover providers with automatic port
forwarding (`VPN_PROVIDER` `proton` or `pia`).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.

thomst08's image runs as root, so files it wrote into the config folder may be
owned by root. hotio's image runs as your user: after switching to it, change
the ownership of Requestrr's own files (for example `settings.json`) to your
user if Requestrr can't save its settings.
