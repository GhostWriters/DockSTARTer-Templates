# Apcupsd

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/apcupsd)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/atribe/apcupsd-influxdb-exporter?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/atribe/apcupsd-influxdb-exporter) [![GitHub Stars](https://img.shields.io/github/stars/atribe/apcupsd-influxdb-exporter?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/atribe/apcupsd-influxdb-exporter) |
| ---: | --- |

## Description

[Apcupsd](http://www.apcupsd.org/) is a dockerized Python script that will send data from apcupsd to [influxdb](../influxdb/README.md). You can then visualize the influxdb data in [Grafana](https://grafana.com/)/[Prometheus](https://prometheus.io/).

## Install/Setup

First you need to install `apcupsd` on your host. The command will vary depending on what Linux OS you are using. After you install `apcupsd` on your host, there are some changes that need to take place in your `apcupsd.conf` file. Again, the location of this file varies by OS, however, for Ubuntu based systems you can find this file in `/etc/apcupsd/`.

By default `apcupsd` is set to listen on `127.0.0.1`. DockSTARTer (DS) does not run containers in `host` mode by default so your container will not be able to communicate with your `apcupsd` service. You need to open the `apcupsd.conf` file and search for `NISIP`. You need to change the IP address listed there to your local IP. Once you do this, you need to restart your `apcupsd` service so new settings take place.

Set `APCUPSD_HOST` in `.env.app.apcupsd` to the IP address of the machine running `apcupsd`, and the `INFLUXDB_*` variables to your InfluxDB server.

The docker image DS uses makes use of `NOMPOWER` on your UPS. If your UPS **does not have** `NOMPOWER`, add a variable called `WATTS` to `.env.app.apcupsd` with the rated max power of your UPS, e.g: `WATTS='1000'`. To find whether your UPS has `NOMPOWER` or not, you can run `apcaccess | grep "NOMPOWER"`.

[Here](https://web.archive.org/web/20190819132348/https://technicalramblings.com/blog/monitoring-your-ups-stats-and-cost-with-influxdb-and-grafana-on-unraid-2019-edition/) is a great guide for exporting the influxdb data to Grafana. Just scroll down to the `UPS Dashboard` bit.
