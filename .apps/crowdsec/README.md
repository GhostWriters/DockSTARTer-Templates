# CrowdSec

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/crowdsec)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/crowdsecurity/crowdsec?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/crowdsecurity/crowdsec) [![GitHub Stars](https://img.shields.io/github/stars/crowdsecurity/crowdsec?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/crowdsecurity/crowdsec) |
| ---: | --- |

## Description

[CrowdSec](https://www.crowdsec.net/) reads the logs of your system and apps to
find attacks, and decides which addresses to block. It shares them with other
users and gets their blocklist in return.

## Install/Setup

CrowdSec only finds attacks and doesn't block anything by itself. Set up both:

1. [The logs](#logs) that it reads.
1. [A bouncer](#bouncers) that does the blocking.

### Logs

CrowdSec reads no logs until you tell it which ones. Install the collection for
each app in `.env.app.crowdsec`. You can find them on the
[CrowdSec Hub](https://hub.crowdsec.net/):

```bash
COLLECTIONS='crowdsecurity/nginx'
```

`crowdsecurity/linux`, for the system and SSH, is already installed.

Then create a file for each source in
`~/.config/appdata/crowdsec/config/acquis.d`. The computer's `/var/log` is
mounted at the same path in the container, so this `system.yaml` reads the
system's logs:

```yaml
filenames:
  - /var/log/auth.log
  - /var/log/syslog
labels:
  type: syslog
```

The folder belongs to `root`, so use `sudo` to create the files. After a change,
run `docker restart crowdsec`. `docker exec crowdsec cscli metrics` shows the
logs that it reads.

For logs in other places, add an
[override](https://dockstarter.com/overrides/introduction/), such as this one
for [SWAG](../swag/README.md):

```yaml
services:
  crowdsec:
    volumes:
      - ${DOCKER_VOLUME_CONFIG}/swag/log/nginx:/logs/swag:ro
```

Its file in `acquis.d`:

```yaml
filenames:
  - /logs/swag/*.log
labels:
  type: nginx
```

If your system has no `/var/log/auth.log`, its logs are only in the systemd
journal. To read that, set `CROWDSEC__TAG='latest-debian'` and add this
override:

```yaml
services:
  crowdsec:
    volumes:
      - /var/log/journal:/run/log/journal:ro
```

If the computer has no `/var/log/journal` folder, it only keeps its journal until
it restarts. Use `/run/log/journal:/run/log/journal:ro` instead.

Its file in `acquis.d`:

```yaml
source: journalctl
journalctl_filter:
  - "_SYSTEMD_UNIT=ssh.service"
labels:
  type: syslog
```

### Bouncers

A [bouncer](https://docs.crowdsec.net/u/bouncers/intro) blocks the addresses in
your firewall or reverse proxy. Make a key for it, which is only shown once:

```bash
docker exec crowdsec cscli bouncers add my-bouncer
```

You can also choose the key yourself, with a `BOUNCER_KEY_<name>` variable in
`.env.app.crowdsec`.

The bouncer connects to `http://crowdsec:8080` from another DockSTARTer app, or
to `http://127.0.0.1:8080` from the computer itself.

### Ports

| Port | Use |
| --- | --- |
| `8080` | Local API, for bouncers and other agents |
| `6060` | Metrics for [Prometheus](../prometheus/README.md), at `/metrics` |

Both are only open on the computer itself. Other DockSTARTer apps can still
reach them. If a bouncer or an agent on another computer needs the local API,
set `CROWDSEC__IP_8080` to the address of this computer on your network. The
metrics have no login, so leave `CROWDSEC__IP_6060` as it is.

### Sharing

By default, CrowdSec sends the addresses of attackers, with the time and the
scenario that found them, to its [Central API](https://docs.crowdsec.net/docs/central_api/intro).
It gets the community blocklist in return. To turn off both, set
`DISABLE_ONLINE_API='true'` in `.env.app.crowdsec`.
