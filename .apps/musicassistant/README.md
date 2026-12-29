# Music Assistant

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/musicassistant)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-music--assistant%2Fserver-607D8B?style=flat-square&logo=github)](https://github.com/music-assistant/server/pkgs/container/server) [![GitHub Stars](https://img.shields.io/github/stars/music-assistant/server?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/music-assistant/server) |
| ---: | --- |

## Description

[Music Assistant](https://music-assistant.io/) is a music library manager that connects your streaming services and local music files to connected speakers and media players, including Sonos, Google Cast, AirPlay, DLNA, and [Home Assistant](../homeassistant/README.md).

## Install/Setup

Music Assistant uses network autodiscovery to find and stream audio to players on your local area network. Host networking (`network_mode: host`) is recommended.

Once started, access the initial configuration and setup wizard at `http://<server-ip>:8095`.
