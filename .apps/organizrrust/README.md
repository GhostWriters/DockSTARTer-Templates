# Organizr (Rust)

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/organizrrust)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/tronyx/organizr-rust?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/tronyx/organizr-rust) [![GitHub Stars](https://img.shields.io/github/stars/tronyx/organizr-rust?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/tronyx/organizr-rust) |
| ---: | --- |

## Description

[Organizr (Rust)](https://github.com/tronyx/organizr-rust) is one start page for your home server. It shows your applications as tabs, and your login decides which ones you see. It's a rewrite of PHP [Organizr](../organizr/README.md) in Rust that keeps its API, and it's still beta software.

## Install/Setup

1. Get the set-up code from the container's log: `docker logs organizrrust 2>&1 | grep "set-up code"`
1. Open `http://<host-ip>:8080`, with the port that you set in `ORGANIZRRUST__PORT_8080`.
1. Follow the set-up wizard. If you're coming from PHP Organizr, choose **Move from PHP Organizr** in it instead of a new install. [Moving from PHP Organizr](https://github.com/tronyx/organizr-rust/blob/develop/docs/moving-from-php.md) has the steps.

Behind a reverse proxy, set `ORGANIZR_TRUSTED_PROXIES` in `.env.app.organizrrust` to the proxy's address. [Reverse proxy](https://github.com/tronyx/organizr-rust/blob/develop/docs/reverse-proxy.md) has the details.

[Configuration](https://github.com/tronyx/organizr-rust/blob/develop/docs/configuration.md) explains all variables. Don't blank the ones that have a default value: Organizr doesn't start without most of them. To use [PostgreSQL](../postgres/README.md), choose it in the set-up wizard.

## Common Issues

If the log says `cannot write to the data folder`, don't use the command that it suggests. DockSTARTer runs Organizr as your user, not as `65532`, so give the folder to your user instead:

```bash
sudo chown -R $USER:$USER ~/.config/appdata/organizrrust
```
