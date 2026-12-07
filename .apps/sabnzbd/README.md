# SABnzbd

[![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/sabnzbd?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/sabnzbd)
[![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-sabnzbd?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-sabnzbd)
[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/sabnzbd)

## Description

[SABnzbd](http://sabnzbd.org/) makes Usenet as simple and streamlined as
possible by automating everything we can. All you have to do is add an `.nzb.`
and SABnzbd takes over from there, where it will be automatically downloaded,
verified, repaired, extracted and filed away with zero human interaction.

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`SABNZBD__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`SABNZBD__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-sabnzbd/) `lscr.io/linuxserver/sabnzbd`, which supports [docker mods](https://mods.linuxserver.io/) through `DOCKER_MODS` |
| `hotio` | [hotio's](https://hotio.dev/containers/sabnzbd/) `ghcr.io/hotio/sabnzbd`, which has a built-in WireGuard VPN |

The settings in `.env.app.sabnzbd` are grouped by the image they apply to; the
other image ignores them.

To send the app's traffic through WireGuard with hotio's image, put your
WireGuard config at `~/.config/appdata/sabnzbd/wireguard/wg0.conf` (in your
`DOCKER_VOLUME_CONFIG` folder; the name follows `VPN_CONF`), then set
`VPN_ENABLED='true'` and `VPN_LAN_NETWORK` to your LAN, e.g. `192.168.1.0/24`,
so the web UI stays reachable. hotio's docs cover providers with automatic port
forwarding (`VPN_PROVIDER` `proton` or `pia`).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.
