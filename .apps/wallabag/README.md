# Wallabag

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/wallabag)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-wallabag%2Fdocker-607D8B?style=flat-square&logo=github)](https://github.com/wallabag/docker/pkgs/container/docker) [![GitHub Stars](https://img.shields.io/github/stars/wallabag/docker?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/wallabag/docker) |
| ---: | --- |

## Description

[Wallabag](https://www.wallabag.org/) is a self-hosted read-it-later app. It
saves the content of web pages, without the clutter, so that you can read them
when you have time.

## Install/Setup

Before the first start, set these in `.env.app.wallabag`:

- `SYMFONY__ENV__DOMAIN_NAME`: the address you open Wallabag at, such as
  `http://192.168.1.10:8014` or `https://wallabag.example.com`, without a slash
  at the end. Wallabag loads its styles and scripts from it, so the default only
  works in a browser on the same computer.
- `SYMFONY__ENV__SECRET`: a random string that protects logins and forms. If it's
  blank, Wallabag uses one that's publicly known, so don't leave it blank if
  others can reach Wallabag. This command makes one:

  ```bash
  openssl rand -hex 32
  ```

Then log in with the username `wallabag` and the password `wallabag`. Everyone
knows this login and it's an administrator, so change the password right away,
before you open Wallabag to the internet.

Wallabag keeps its articles in an SQLite database in
`~/.config/appdata/wallabag/data`, and downloaded images in
`~/.config/appdata/wallabag/images`. To use MariaDB or PostgreSQL instead, add
the variables from the
[image's documentation](https://github.com/wallabag/docker#environment-variables)
to `.env.app.wallabag`.

### Updates

A new version of Wallabag can need changes to the database. Back up the `data`
folder, then run this after each update. For another instance, replace the first
`wallabag` with the name of its container, such as `wallabag__second`:

```bash
docker exec -u nobody wallabag bin/console doctrine:migrations:migrate --env=prod --no-interaction
```

## Common Issues

### File permissions

The image doesn't use `PUID` and `PGID`: Wallabag always runs as the user and
group `65534`, so its folders have to belong to them. If Wallabag can't save
images or the logins for websites, run:

```bash
sudo chown -R 65534:65534 ~/.config/appdata/wallabag/{data,images}
```

### Wallabag doesn't open

The web server in the image needs IPv6. If the log of the container repeats
`socket() [::]:80 failed (97: Address family not supported by protocol)`, IPv6 is
turned off in the kernel of the computer. Turn it on again, for example by
removing `ipv6.disable=1` from the kernel's boot options, and restart.
