# Prometheus

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/prometheus)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/prom/prometheus?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/prom/prometheus/) [![GitHub Stars](https://img.shields.io/github/stars/prometheus/prometheus?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/prometheus/prometheus) |
| ---: | --- |

## Description

[Prometheus](https://prometheus.io) is a systems and service monitoring system.
It collects metrics from configured targets at given intervals, evaluates rule
expressions, displays the results, and can trigger alerts if some condition is
observed to be true.

## Install/Setup

Prometheus is set up in its configuration file, `~/.config/appdata/prometheus/etc/prometheus.yml`. If there's none yet, DockSTARTer creates one that makes Prometheus monitor itself. Older versions of DockSTARTer don't, and Prometheus doesn't start without the file, so create it yourself then:

```yaml
scrape_configs:
  - job_name: prometheus
    static_configs:
      - targets: ["localhost:9090"]
```

See the [Prometheus documentation](https://prometheus.io/docs/prometheus/latest/configuration/configuration/) for everything that it can have. After a change, run `docker restart prometheus`.

## Common Issues

The container runs as `PUID` and `PGID`, so its folders have to belong to them. If the log says `permission denied`, run:

```bash
sudo chown -R $USER:$USER ~/.config/appdata/prometheus
```
