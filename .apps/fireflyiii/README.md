# Firefly III

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/fireflyiii)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/jc5x/firefly-iii?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/fireflyiii/core) [![GitHub Stars](https://img.shields.io/github/stars/firefly-iii/docker?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/firefly-iii/docker) |
| ---: | --- |

## Description

[Firefly III](https://github.com/firefly-iii/firefly-iii) is a personal finances manager.

## Install/Setup

Change `APP_KEY` in `.env.app.fireflyiii` to a random string of exactly 32 characters before the first start, because Firefly III doesn't start with the example value. This command makes one:

```bash
head -c 32 /dev/urandom | base64 | head -c 32
```

## Common Issues

The container always runs as the user and group `33`, so its folders have to belong to them. If Firefly III can't save attachments or exports, run:

```bash
sudo chown -R 33:33 ~/.config/appdata/fireflyiii/{export,upload}
```
