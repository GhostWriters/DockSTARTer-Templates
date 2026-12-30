# Free Games Claimer Remaster

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/freegamesclaimerremaster)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-p--adamiec%2Ffree--games--claimer--remaster-607D8B?style=flat-square&logo=github)](https://github.com/P-Adamiec/Free-Games-Claimer-Remaster/pkgs/container/free-games-claimer-remaster) [![GitHub Stars](https://img.shields.io/github/stars/P-Adamiec/Free-Games-Claimer-Remaster?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/P-Adamiec/Free-Games-Claimer-Remaster) |
| ---: | --- |

## Description

[Free Games Claimer Remaster](https://github.com/P-Adamiec/Free-Games-Claimer-Remaster)
claims the games that Steam, Epic Games, Prime Gaming, GOG, Microsoft, Ubisoft
and other stores give away. It uses a browser that you can watch, and take over
to sign in, from a web page.

## Install/Setup

The web page has no password by default, and whoever opens it can use the stores
that the browser is signed in to. So it only opens on the computer that
DockSTARTer runs on, at `http://127.0.0.1:7080`. To open it from another
computer:

1. Set `VNC_PASSWORD` in `.env.app.freegamesclaimerremaster`. VNC only uses its first 8 characters.
1. Set `FREEGAMESCLAIMERREMASTER__IP_7080=''` in `.env`, or give it one address of the computer.
1. Set `VNC_IP` to the address of the computer, for the links in notifications. If you change `FREEGAMESCLAIMERREMASTER__PORT_7080` or use a reverse proxy, set `VNC_URL` to the full address instead.

### Signing in

The bot starts its first run right away. For each store, either:

- set the login in `.env.app.freegamesclaimerremaster`, such as `EG_EMAIL` and
  `EG_PASSWORD`, or
- sign in yourself on the web page. The bot waits `VNC_LOGIN_TIMEOUT` seconds
  before it skips the store until the next run.

The browser stays signed in afterwards. Its profiles, the list of claimed games
and the screenshots of errors are in `~/.config/appdata/freegamesclaimerremaster`.

### Choosing stores

`STORES` lists the stores to run. If it's blank, these run: `steam`, `epic`,
`prime`, `gog`, `microsoft`, `ubisoft`, `aliexpress` and `legacy`. Add `fab`,
`unity`, `itchio`, `fanatical`, `indiegala` or `alienware` to use those too.
Unity needs a
[one-time setup](https://github.com/P-Adamiec/Free-Games-Claimer-Remaster#unity-one-time-setup),
and Fanatical needs your Steam account
[linked to it](https://www.fanatical.com/en/account/linked-accounts).

### Schedule

The bot runs when it starts and then every `SCHEDULER_HOURS` hours. For fixed
times, set `SCHEDULER_FIXED_TIMES`, such as `17:00,21:30`, and their time zone in
`SCHEDULER_TIMEZONE`.

The [documentation](https://github.com/P-Adamiec/Free-Games-Claimer-Remaster#configuration)
describes all settings. Websites see the time zone that DockSTARTer sets (`TZ`),
so it should be the one of your IP address.

The browser needs memory: the developer recommends at least 2 GB.
