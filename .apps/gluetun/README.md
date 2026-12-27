# Gluetun

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/gluetun)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/qmcgaw/gluetun?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/qmcgaw/gluetun) [![GitHub Stars](https://img.shields.io/github/stars/qdm12/gluetun?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/qdm12/gluetun) |
| ---: | --- |

## Description

[Gluetun](https://github.com/qdm12/gluetun) is a VPN client in a thin Docker
container for multiple VPN providers, written in Go, and using OpenVPN or
Wireguard, DNS over TLS, with a few proxy servers built-in.

## Install/Setup

Check the [wiki](https://github.com/qdm12/gluetun-wiki) for the relevant
environment variables for your VPN provider.

## Example

`.env` value to have Transmission use Gluetun

```env
TRANSMISSION__NETWORK_MODE='service:gluetun'
```

With a network mode set, DockSTARTer leaves out the app's own port mappings, as
compose doesn't allow them. Publish the app's ports on Gluetun instead, in
`docker-compose.override.yml` (see
[overrides](https://dockstarter.com/overrides/introduction/)):

```yaml
services:
  gluetun:
    ports:
      - ${TRANSMISSION__PORT_9091?}:9091
```

Then run `ds2 -c`. Only the web UI port needs publishing: peers reach the app
through the VPN, so an incoming peer port needs your VPN provider's port
forwarding (see the [wiki](https://github.com/qdm12/gluetun-wiki)), not a host
port. Other containers reach the app through Gluetun's name, e.g.
`gluetun:9091` in place of `transmission:9091`.
