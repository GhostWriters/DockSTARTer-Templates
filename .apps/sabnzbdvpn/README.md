---
status: deprecated
---
# SABnzbdVPN

## DEPRECATED

DEPRECATION NOTICE: This image is deprecated as of 2026-12-07. binhex has
[archived it](https://github.com/binhex/documentation/blob/master/docker/various/ARCHIVE.md), and it will be removed from the registry on
2027-03-01. Use [SABnzbd](../sabnzbd/README.md) with hotio's image, which has a built-in WireGuard VPN (see its Choosing an Image section), or with [Gluetun](../gluetun/README.md).

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/sabnzbdvpn)

| **binhex** | [![Docker Pulls](https://img.shields.io/docker/pulls/binhex/arch-sabnzbdvpn?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/binhex/arch-sabnzbdvpn) [![GitHub Stars](https://img.shields.io/github/stars/binhex/arch-sabnzbdvpn?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/binhex/arch-sabnzbdvpn) |
| ---: | --- |

## Description

SABnzbd is a Docker build script for Arch Linux base with
[SABnzbd](http://sabnzbd.org/), [Privoxy](http://www.privoxy.org/) and
[OpenVPN](https://openvpn.net/) all included in one image.

The support forum for SABnzbdVPN is located
[here](https://forums.unraid.net/topic/44119-support-binhex-sabnzbdvpn/).

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### SABnzbdVPN WebUI Access

If you're attempting to get access to the SABnzbdVPN WebUI remotely outside of
your home network using [SWAG](../swag/README.md) you must
follow the steps outlined in
[VPN Information](https://dockstarter.com/advanced/vpn-info/).
