# Notifiarr

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/notifiarr)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/golift/notifiarr?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/golift/notifiarr) [![GitHub Stars](https://img.shields.io/github/stars/Notifiarr/notifiarr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/Notifiarr/notifiarr) |
| ---: | --- |

## Description

[Notifiarr](https://notifiarr.com/) is the client for Notifiarr.com. It connects
[Radarr](../radarr/README.md), [Sonarr](../sonarr/README.md),
[Plex](../plex/README.md) and other media apps, and the health of your server,
to notifications on Discord.

## Install/Setup

You need an account on [notifiarr.com](https://notifiarr.com/).

1. Open `http://<host-ip>:5454`, with the port that you set in `NOTIFIARR__PORT_5454`.
1. Enter the **Global** API key from your profile on notifiarr.com.
1. Log in with your notifiarr.com email address and password.
1. Click your username, then **Trust Profile**, to set a local password.

Notifiarr.com recognizes the client by `NOTIFIARR__HOSTNAME`. Changing it later
adds a second client to your account. With `NOTIFIARR__NETWORK_MODE='host'`, the
client uses the name of the host instead.

You can also set the API key and Plex in `.env.app.notifiarr`. A setting there
replaces the one from the web page, even if it is blank, so keep the `#` in front
of the ones that you don't use.

The [wiki](https://notifiarr.wiki/pages/client/afterInstall/) describes the other
settings, such as the webhook that Plex needs.

### Monitoring the Server

These extras need more access to your system, so the template leaves them off.
Add the ones that you want to `docker-compose.override.yml`.

The health of drives (`smartctl`) and RAID controllers (`MegaCli`) needs root and
privileged mode, which gives Notifiarr full control of your system:

```yaml
services:
  notifiarr:
    privileged: true
    user: root
```

The number of logged-in users needs `/var/run/utmp`. Only add it if
`test -f /var/run/utmp && echo yes` shows `yes`: newer systems, such as Debian 13
and Ubuntu 25.04, don't have that file, and the container can fail to start.

```yaml
services:
  notifiarr:
    volumes:
      - /var/run/utmp:/var/run/utmp:ro
```

To monitor an Nvidia GPU, install the
[NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html),
set `NOTIFIARR__TAG='cuda'` and add:

```yaml
services:
  notifiarr:
    gpus: all
```
