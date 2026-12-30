# Mosquitto

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/mosquitto)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/_/eclipse-mosquitto?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/_/eclipse-mosquitto) [![GitHub Stars](https://img.shields.io/github/stars/eclipse/mosquitto?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/eclipse/mosquitto) |
| ---: | --- |

## Description

Mosquitto is an open source implementation of a server for version 5.0, 3.1.1,
and 3.1 of the MQTT protocol. It also includes a C and C++ client library, and
the `mosquitto_pub` and `mosquitto_sub` utilities for publishing and
subscribing.

## Install/Setup

Mosquitto is set up in its configuration file,
`~/.config/appdata/mosquitto/mosquitto.conf`. If there's none yet, DockSTARTer
creates one. Older versions of DockSTARTer don't, and Mosquitto doesn't start
without the file, so create it yourself then:

```text
allow_anonymous true

listener 1883

listener 9001
protocol websockets

persistence true
persistence_location /mosquitto/data/
```

With this file, everyone who can reach port 1883 (MQTT) or 9001 (MQTT over
WebSockets) can connect.

### Asking for a Password

Create a user, here `myuser`. This asks for the new password. To add another user
later, leave out `-c`, which starts a new file:

```bash
docker exec -it -u "$(id -u):$(id -g)" mosquitto mosquitto_passwd -c /mosquitto/config/passwd myuser
```

In `mosquitto.conf`, change `allow_anonymous true` to:

```text
allow_anonymous false
password_file /mosquitto/config/passwd
```

Then start Mosquitto again:

```bash
docker restart mosquitto
```

### More Settings

See the [Mosquitto documentation](https://mosquitto.org/man/mosquitto-conf-5.html)
for everything that the file can have.
