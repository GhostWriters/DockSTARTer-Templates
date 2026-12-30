# qbit_manage

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/qbitmanage)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-stuffanthings%2Fqbit__manage-607D8B?style=flat-square&logo=github)](https://github.com/StuffAnThings/qbit_manage/pkgs/container/qbit_manage) [![GitHub Stars](https://img.shields.io/github/stars/StuffAnThings/qbit_manage?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/StuffAnThings/qbit_manage) |
| ---: | --- |

## Description

[qbit_manage](https://github.com/StuffAnThings/qbit_manage) automates tedious
tasks in [qBittorrent](../qbittorrent/README.md). It sets tags, categories and
share limits, removes unregistered torrents, finds torrents without hard links,
and cleans up orphaned files.

## Install/Setup

### Web UI

The web UI is on port `8181` and always needs a login. By default, only the
computer that runs DockSTARTer can open it, at <http://127.0.0.1:8181>. To open
it from other devices, set `QBITMANAGE__IP_8181` to the computer's LAN address.
Don't expose it directly to the internet.

[Tautulli](../tautulli/README.md), [Calibre](../calibre/README.md) and
[Headphones](../headphones/README.md) use port `8181` by default too. To run
one of them side by side with qbit_manage, change `QBITMANAGE__PORT_8181`.

To choose the login yourself, set `QBT_WEB_USERNAME` and `QBT_WEB_PASSWORD` in
`.env.app.qbitmanage` before the first start. Otherwise, qbit_manage makes one.
To read it:

```sh
docker exec qbitmanage cat /config/qbm_initial_password.txt
```

### Configuration

qbit_manage creates `config.yml` in `~/.config/appdata/qbitmanage` when it
starts, next to the example `config.yml.sample`. Edit it in the web UI or by
hand. Until it has at least one category or tracker, the scheduled runs stop with
an error. For the qBittorrent app of DockSTARTer, use:

```yaml
qbt:
  host: "qbittorrent:8080"
  user: "<your qBittorrent user name>"
  pass: "<your qBittorrent password>"

directory:
  root_dir: "/storage/<your torrents folder>"
```

- If you changed `QBITTORRENT__PORT_8080`, use that port in `host`.
- `DOCKER_VOLUME_STORAGE` is mounted at `/storage`, as in the qBittorrent app, so both see the same paths. `remote_dir` isn't needed.
- All commands are off by default. Turn them on in `.env.app.qbitmanage`, or in the `commands` section of `config.yml`, which replaces those variables.
- Some commands remove torrents and files. Try them with `QBT_DRY_RUN='true'` first and read the log.

A new qBittorrent version often isn't supported right away. qbit_manage then
stops its runs, and the log names the newest version that it's compatible with.
Set `QBITTORRENT__TAG` to that version, such as `5.3.1`, until qbit_manage is
updated. You can also turn the check off with `QBT_SKIP_QB_VERSION_CHECK='true'`
in `.env.app.qbitmanage`, at your own risk.

See the [configuration guide](https://github.com/StuffAnThings/qbit_manage/wiki/Config-Setup)
for all settings.

### Saving torrent files in the recycle bin

The optional `torrents_dir` setting needs qBittorrent's config folder. To mount
it, add this to `docker-compose.override.yml`, then set `torrents_dir` to the
`BT_backup` folder inside `/qbittorrent`:

```yaml
services:
  qbitmanage:
    volumes:
      - ${DOCKER_VOLUME_CONFIG?}/qbittorrent:/qbittorrent:ro
```
