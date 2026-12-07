# Jackett

[![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/jackett?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/jackett)
[![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-jackett?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-jackett)
[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/jackett)

## Description

[Jackett](https://github.com/Jackett/Jackett) works as a proxy server: it
translates queries from apps (Sonarr, SickRage, CouchPotato, Mylar, etc) into
tracker-site-specific http queries, parses the html response, then sends results
back to the requesting software. This allows for getting recent uploads (like
RSS) and performing searches. Jackett is a single repository of maintained
indexer scraping & translation logic - removing the burden from other apps.

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`JACKETT__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`JACKETT__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-jackett/) `lscr.io/linuxserver/jackett`, which supports [docker mods](https://mods.linuxserver.io/) through `DOCKER_MODS` |
| `hotio` | [hotio's](https://hotio.dev/containers/jackett/) `ghcr.io/hotio/jackett`, which has a built-in WireGuard VPN |

The settings in `.env.app.jackett` are grouped by the image they apply to; the
other image ignores them.

To send the app's traffic through WireGuard with hotio's image, put your
WireGuard config at `~/.config/appdata/jackett/wireguard/wg0.conf` (in your
`DOCKER_VOLUME_CONFIG` folder; the name follows `VPN_CONF`), then set
`VPN_ENABLED='true'` and `VPN_LAN_NETWORK` to your LAN, e.g. `192.168.1.0/24`,
so the web UI stays reachable. hotio's docs cover providers with automatic port
forwarding (`VPN_PROVIDER` `proton` or `pia`).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.

## Configuring VPN tunnel

When attempting to use private trackers the address which requested the .torrent file must also be the address that initiates the download. Often this is an issue if you have your torrent downloader behind a VPN while the Jackett instance is not behind it.

To solve this issue, either run Jackett with hotio's image and its built-in VPN
(see [Choosing an Image](#choosing-an-image)), or:

- Enable PrivoxyVPN.
- Inside the Jackett webui, set proxy type to `HTTP`
- Set Proxy URL to `servicename` example: `privoxyvpn`
- Set Proxy port to `8118`
