---
status: deprecated
---
# PrivoxyVPN

## DEPRECATED

DEPRECATION NOTICE: This image is deprecated as of 2026-12-07. binhex has
[archived it](https://github.com/binhex/documentation/blob/master/docker/various/ARCHIVE.md), and it will be removed from the registry on
2027-03-01. Use [Gluetun](../gluetun/README.md):

- Its HTTP proxy (`HTTPPROXY='on'`, port 8888) replaces Privoxy. Gluetun
  publishes the port on the host, so set `HTTPPROXY_USER` and
  `HTTPPROXY_PASSWORD` to require a login.
- For SOCKS, its Shadowsocks server (`SHADOWSOCKS='on'` and a
  `SHADOWSOCKS_PASSWORD`, port 8388) needs a Shadowsocks client: it isn't plain
  SOCKS5 like MicroSocks.

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/privoxyvpn)

| **binhex** | [![Docker Pulls](https://img.shields.io/docker/pulls/binhex/arch-privoxyvpn?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/binhex/arch-privoxyvpn) [![GitHub Stars](https://img.shields.io/github/stars/binhex/arch-privoxyvpn?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/binhex/arch-privoxyvpn) |
| ---: | --- |

## Description

PrivoxyVPN is an Arch Linux based Docker Image with
[Privoxy](http://privoxy.org/), [MicroSocks](https://github.com/rofl0r/microsocks), [OpenVPN](https://openvpn.net/) and [WireGuard](https://www.wireguard.com/).

The support forum for PrivoxyVPN is located
[here](https://forums.unraid.net/topic/78028-support-binhex-privoxyvpn/).

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).
