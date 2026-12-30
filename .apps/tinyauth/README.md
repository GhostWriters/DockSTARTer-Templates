# Tinyauth

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/tinyauth)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-tinyauthapp%2Ftinyauth-607D8B?style=flat-square&logo=github)](https://github.com/tinyauthapp/tinyauth/pkgs/container/tinyauth) [![GitHub Stars](https://img.shields.io/github/stars/tinyauthapp/tinyauth?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/tinyauthapp/tinyauth) |
| ---: | --- |

## Description

[Tinyauth](https://tinyauth.app/) is a tiny authentication and authorization
server. It adds a login screen in front of your apps through your reverse proxy,
with local users, OAuth or LDAP, and can be an OpenID Connect provider.

## Install/Setup

Tinyauth doesn't start until it has a URL and a way to log in. Set these in
`.env.app.tinyauth` first:

- `TINYAUTH_APPURL` is the address where you open Tinyauth through your reverse
  proxy, such as `https://tinyauth.example.com`. Your apps must be on subdomains
  of the same domain, such as `app.example.com`.
- `TINYAUTH_AUTH_USERS` is a list of users, separated by commas. Create one with:

  ```bash
  docker run -it --rm ghcr.io/tinyauthapp/tinyauth:v5 user create --interactive
  ```

  Don't choose the format for Docker, and keep the single quotes around the
  value: `TINYAUTH_AUTH_USERS='user:$2a$10$...'`.

If you open Tinyauth over HTTPS, set `TINYAUTH_AUTH_SECURECOOKIE='true'`.

### Reverse proxy

Follow the official guide for [Traefik](https://tinyauth.app/docs/getting-started/),
[SWAG](https://tinyauth.app/docs/guides/swag/),
[Nginx Proxy Manager](https://tinyauth.app/docs/guides/nginx-proxy-manager/) or
[Caddy](https://tinyauth.app/docs/community/caddy/). A proxy on the same Docker
network, such as our [Traefik](../traefik/README.md) and
[SWAG](../swag/README.md) templates, reaches Tinyauth at `http://tinyauth:3000`.

Only your reverse proxy should be able to reach Tinyauth, so its port is only
open on `127.0.0.1` by default. If your proxy runs on another computer, set
`TINYAUTH__IP_3000` in `.env` to an address of this computer that the proxy can
reach.

Set `TINYAUTH_AUTH_TRUSTEDPROXIES` to the address or subnet of your proxy, so
that Tinyauth sees the real addresses of visitors. Rules for IP addresses don't
work without it.

### Access controls

To choose who can open an app, add
[access controls](https://tinyauth.app/docs/guides/access-controls/) as
variables in `.env.app.tinyauth`, such as `TINYAUTH_APPS_MYAPP_USERS_ALLOW='user'`
for `myapp.example.com`. The template doesn't give Tinyauth access to Docker,
which only access controls in the labels of containers need.
