# Pocket ID

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/pocketid)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-pocket--id%2Fpocket--id-607D8B?style=flat-square&logo=github)](https://github.com/pocket-id/pocket-id/pkgs/container/pocket-id) [![GitHub Stars](https://img.shields.io/github/stars/pocket-id/pocket-id?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/pocket-id/pocket-id) |
| ---: | --- |

## Description

[Pocket ID](https://pocket-id.org/) is a self-hosted OpenID Connect and OAuth
2.0 provider that lets users sign in to your apps with passkeys instead of
passwords.

## Install/Setup

Set these variables in `.env.app.pocketid` before the first start:

- `ENCRYPTION_KEY` is required: Pocket ID doesn't start without it. Generate one
  with `openssl rand -base64 32` and keep a copy somewhere else, because the
  data can't be read without it.
- `APP_URL` is the address that you open in the browser, such as
  `https://id.example.com`, without a path. Passkeys belong to its host name, so
  use the final address from the start.

Passkeys only work over HTTPS, so put Pocket ID behind a
[reverse proxy](https://pocket-id.org/docs/setup/reverse-proxy) and set
`TRUST_PROXY` to the proxy's address or range. The default `APP_URL`,
`http://localhost:1411`, is only for a test on the same computer.

Then open your `APP_URL` right away and create the admin account: until it
exists, anyone who can reach Pocket ID can create it.

### Data

- `${DOCKER_VOLUME_CONFIG}/pocketid/data` holds the SQLite database and the
  uploaded files. Keep it on a local disk, not on a network drive, and back it
  up together with `ENCRYPTION_KEY`.
- `${DOCKER_VOLUME_CONFIG}/pocketid/cache` holds files that Pocket ID can
  download or make again.

### Updates

The default tag, `v3`, gets every v3 release but not the next major version.
Read the [update guide](https://pocket-id.org/docs/setup/upgrading) before you
change `POCKETID__TAG`.
