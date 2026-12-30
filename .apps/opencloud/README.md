# OpenCloud

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/opencloud)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/opencloudeu/opencloud?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/opencloudeu/opencloud) [![GitHub Stars](https://img.shields.io/github/stars/opencloud-eu/opencloud?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/opencloud-eu/opencloud) |
| ---: | --- |

## Description

[OpenCloud](https://opencloud.eu/) stores, syncs and shares your files, with a
web interface and apps for desktop and mobile. It keeps the files in a folder
and doesn't need a database.

## Install/Setup

Before the first start, set `OC_URL` in `.env.app.opencloud` to the exact address
that you'll open in the browser, such as `https://192.168.1.10:9200`. It has to
start with `https://`, and you can't log in at any other address. The default,
`https://localhost:9200`, only works on the computer that runs OpenCloud, and
only while `OPENCLOUD__PORT_9200` is `9200`.

Then start OpenCloud, open that address and accept the warning about the
self-signed certificate. Log in as `admin` with the password that you set in
`IDM_ADMIN_PASSWORD`. If you left it blank, OpenCloud created one, which is in
the log of the first start:

```bash
docker logs opencloud 2>&1 | grep -m1 password
```

`IDM_ADMIN_PASSWORD` is only used on the first start. Change the password in
OpenCloud's settings after that.

### Files

All users' files are in `OPENCLOUD__VOLUME_DATADIR`, which is
`~/.config/appdata/opencloud/data` by default. To use another folder, set it
before the first start. The folder has to be on a file system with extended
attributes, such as ext4, XFS or Btrfs.

Back it up together with `~/.config/appdata/opencloud/config`, which has the
secrets that OpenCloud created.

### Reverse proxy

For a reverse proxy with a valid certificate, such as [SWAG](../swag/README.md),
set these in `.env.app.opencloud`, with your own domain, and let the proxy
forward the whole domain to `http://opencloud:9200`:

```bash
OC_INSECURE='false'
OC_URL='https://cloud.example.com'
PROXY_TLS='false'
```

### Other services

This template runs OpenCloud on its own. Online office, full text search,
antivirus and other optional services are in the
[official compose files](https://github.com/opencloud-eu/opencloud-compose).
