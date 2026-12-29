# Homeio

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/homeio)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-doctor--io%2Fhomeio-607D8B?style=flat-square&logo=github)](https://github.com/doctor-io/homeio/pkgs/container/homeio) [![GitHub Stars](https://img.shields.io/github/stars/doctor-io/homeio?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/doctor-io/homeio) |
| ---: | --- |

## Description

[Homeio](https://homeio.app/) is an open-source web desktop for a self-hosted
home server. It includes a Docker app store, file manager and backup tools.

## Install/Setup

Set a unique hexadecimal `DB_PASSWORD` in
`.env.app.homeio-database` before starting (generate one with
`openssl rand -hex 32`). The web interface binds to `127.0.0.1:12026` by
default. Use [Docker Engine 28 or newer](https://docs.docker.com/engine/network/port-publishing/)
for loopback-only publishing; earlier versions may expose localhost-published
ports to peers on the same local network.

For a headless server, open an SSH tunnel from your computer:

```sh
ssh -L 12026:127.0.0.1:12026 user@server
```

Visit <http://127.0.0.1:12026> and create the admin account. After setup,
you can set `HOMEIO__IP_3000` to the server's trusted LAN IPv4 address
in DockSTARTer and recreate the containers. Do not expose it directly to the
internet; prefer the SSH tunnel, VPN or a trusted HTTPS connection.

The Docker socket gives Homeio administrative access to the Docker host. Keep
the interface on a trusted network and run only trusted containers on this host.
Homeio protects its own Compose project,
including other DockSTARTer-managed apps in that project. Use DockSTARTer to
control those apps and Homeio for apps installed through its own store.

The `HOMEIO__VOLUME_DATA_ROOT` directory is mounted at the same absolute path
on both sides so containers installed by Homeio can access their host bind
mounts. Keep the database password and back up the data, stacks and PostgreSQL
folders before removing the template. Reuse the same database password when
re-adding it.

Host-specific features such as native network management require a native
Homeio installation. Usage telemetry is disabled by default in this template,
which also locks **Settings → Advanced → Usage Stats** in Homeio. To choose
there instead, set `HOMEIO_TELEMETRY='true'` in `.env.app.homeio`.
