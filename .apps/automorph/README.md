# AutoMorph

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/automorph)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-holjab%2Fautomorph-607D8B?style=flat-square&logo=github)](https://github.com/holjab/AutoMorph/pkgs/container/automorph) [![GitHub Stars](https://img.shields.io/github/stars/holjab/AutoMorph?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/holjab/AutoMorph) |
| ---: | --- |

## Description

[AutoMorph](https://github.com/holjab/AutoMorph) downloads Android apps, patches them with Morphe Desktop when a new version of the patches comes out, and shares the results through its web interface, Obtainium or F-Droid.

## Install/Setup

Open `http://<server-ip>:8080` and add your first app there. The [user guide](https://github.com/holjab/AutoMorph/blob/main/docs/user-guide.md) explains the web interface.

- AutoMorph starts with its own time zone set to `Etc/UTC`, which it uses instead of `TZ`. Change it in the settings of the web interface, or the daily run starts at 03:00 UTC.
- To install the patched apps from Obtainium or F-Droid, set `BASE_URL` in `.env.app.automorph` to an address that your phone can reach, such as `http://192.168.1.100:8080`.
- For email reports, set `SMTP_USERNAME` and `SMTP_PASSWORD`, then enter the mail server and the recipients in the web interface.
- If Google Play downloads fail, set `GOOPDL_ACCOUNT_EMAIL` and `GOOPDL_AAS_TOKEN`. Use a disposable Google account, never your own.

The image runs as `root`, so the files that it creates belong to `root`. They are in these folders in `${DOCKER_VOLUME_CONFIG}/automorph`:

| Folder | Contents |
| --- | --- |
| `apps` | Original and patched apps, which can take up a lot of space |
| `automorph-data` | Settings, patch options, logs and reports |
| `morphe-data` | Downloaded patches |

## Security

AutoMorph has no login: anyone who can reach its port can change its settings and start builds. Don't open the port to the internet. Set `AUTOMORPH__IP_8080='127.0.0.1'` to allow only connections from the server itself, for example from a reverse proxy that asks for a login.

## Tunnels

The Cloudflare and Pangolin containers in AutoMorph's own compose file are not included in this template. For a Cloudflare Tunnel, add [Cloudflared](../cloudflared/README.md), send the tunnel to `http://automorph:8080`, and set `CLOUDFLARE_TUNNEL_URL`. If your tunnel runs elsewhere, only set its address in `CLOUDFLARE_TUNNEL_URL`, `PANGOLIN_URL` or `TAILSCALE_FUNNEL_URL`.

For general assistance, visit our [support page](https://dockstarter.com/basics/support/).
