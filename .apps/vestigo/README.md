# Vestigo

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/vestigo)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-cmgfender%2Fvestigo-607D8B?style=flat-square&logo=github)](https://github.com/cmgfender/playtracker/pkgs/container/vestigo) [![GitHub Stars](https://img.shields.io/github/stars/cmgfender/playtracker?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/cmgfender/playtracker) |
| ---: | --- |

## Description

[Vestigo](https://github.com/cmgfender/playtracker) is a self-hosted game
tracker. It keeps play time, sessions and achievements from Steam, Xbox,
PlayStation, Nintendo and more in one place.

## Install/Setup

Vestigo has no password at first, so anyone on your network can open and change
your library. Set `VESTIGO_PASSWORD` in `.env.app.vestigo` before starting it,
or choose one in Vestigo's settings right after.

Without a password, Vestigo answers only to IP addresses and local names. To
open it by your own domain name, set a password (recommended) or list the name
in `VESTIGO_ALLOWED_HOSTS`. Behind a reverse proxy with HTTPS, also set
`VESTIGO_SECURE_COOKIE` and `VESTIGO_TRUST_PROXY` to `'true'`.

### Screenshots and clips

To see your screenshots and clips in Vestigo, set `VESTIGO_CAPTURES_DIR` to
their folder as the container sees it. For example, `/storage/captures` is the
folder `captures` in your `DOCKER_VOLUME_STORAGE` folder. Everyone who can open
the library can see what is in it, so use a folder that holds nothing else.

### File permissions

Vestigo's files hold the sign-ins to your gaming accounts, so only the user that
runs the container can read them. Set `VESTIGO_UMASK` to `'027'` to let the
group read them too, for example to copy the backups from a share.
