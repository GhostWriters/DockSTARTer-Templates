# Scrutiny

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/scrutiny)

| **starosdev** (default) | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-starosdev%2Fscrutiny-607D8B?style=flat-square&logo=github)](https://github.com/Starosdev/scrutiny/pkgs/container/scrutiny) [![GitHub Stars](https://img.shields.io/github/stars/Starosdev/scrutiny?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/Starosdev/scrutiny) |
| ---: | --- |
| **analogj** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-analogj%2Fscrutiny-607D8B?style=flat-square&logo=github)](https://github.com/AnalogJ/scrutiny/pkgs/container/scrutiny) [![GitHub Stars](https://img.shields.io/github/stars/AnalogJ/scrutiny?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/AnalogJ/scrutiny) |

## Description

[Scrutiny](https://github.com/Starosdev/scrutiny) is a dashboard for the health
of your drives. It records their S.M.A.R.T. data over time and compares it with
real-world failure rates. The template can run this fork, which adds features
such as sign-in, or [the original by AnalogJ](https://github.com/AnalogJ/scrutiny).

## Install/Setup

Both images are the all-in-one (omnibus) ones, which have the web interface, the
collector and InfluxDB in one container.

### Choosing an Image

`SCRUTINY__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`SCRUTINY__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `starosdev` | [Starosdev's fork](https://github.com/Starosdev/scrutiny), `ghcr.io/starosdev/scrutiny`, with sign-in and more features |
| `analogj` | [the original](https://github.com/AnalogJ/scrutiny), `ghcr.io/analogj/scrutiny`, which has no sign-in |

Some of the settings in `.env.app.scrutiny` only apply to the `starosdev` image;
the other one ignores them.

You can move from `analogj` to `starosdev` and keep your history, as described
under [Moving from another Scrutiny](#moving-from-another-scrutiny). The other
way doesn't work: `analogj` can't use the data of `starosdev`. To switch to it,
stop Scrutiny and move both of its folders, `config` and `influxdb`, out of
`${DOCKER_VOLUME_CONFIG}/scrutiny` first, so that it starts without data.

### Choose your drives

Scrutiny only sees the drives that you give it. List them with
`sudo smartctl --scan` or `lsblk -d`, then set these variables:

```sh
SCRUTINY__DEVICES='true'
SCRUTINY__DEVICE_DEV1='/dev/sda'
SCRUTINY__DEVICE_DEV2='/dev/nvme0'
```

- Leave the `SCRUTINY__DEVICE_DEV` variables that you don't need as they are: they repeat the first one.
- For an NVMe drive, use its controller (`/dev/nvme0`), not its namespace (`/dev/nvme0n1`).
- The container doesn't start if one of the drives doesn't exist.

If you have more than four drives, add the others to
`docker-compose.override.yml`:

```yaml
services:
  scrutiny:
    devices:
      - /dev/sde
      - /dev/sdf
```

Then open `http://<host-ip>:8080`, with the port that you set in
`SCRUTINY__PORT_8080`. The drives show up once the collector has run, which it
does at startup and every day at midnight. If one is missing, see
[the device troubleshooting guide](https://github.com/Starosdev/scrutiny/blob/master/docs/TROUBLESHOOTING_DEVICE_COLLECTOR.md).

The container has the `SYS_RAWIO` capability, which `smartctl` needs to read
S.M.A.R.T. data, and `SYS_ADMIN`, which it needs for NVMe drives.

### Sign-in

Sign-in is off by default, so anyone on your network can view and change
Scrutiny. Only the `starosdev` image has it: to turn it on, set
`SCRUTINY_WEB_AUTH_ENABLED='true'` in `.env.app.scrutiny`. Unless you set
`SCRUTINY_WEB_AUTH_TOKEN` yourself, Scrutiny generates a token, which this
command shows:

```sh
docker exec scrutiny cat /opt/scrutiny/config/.auth-token
```

### Moving from another Scrutiny

The `starosdev` image takes over the data of `analogj`, but it upgrades InfluxDB
to version 2.9, and doesn't start until you confirm that you have a backup:

1. Stop the old container and back up its config and InfluxDB folders.
1. If it wasn't this template's, copy their contents to `config` and `influxdb` in `${DOCKER_VOLUME_CONFIG}/scrutiny` (`~/.config/appdata/scrutiny` by default).
1. Set `SCRUTINY_INFLUXDB_29_BACKUP_CONFIRMED='true'` in `.env.app.scrutiny`, then start the `starosdev` image.
