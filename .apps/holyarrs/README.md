# HolyArrs

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/holyarrs)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/holyarrs/holyarrs?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/holyarrs/holyarrs) [![GitHub Stars](https://img.shields.io/github/stars/HolyArrs/HolyArrs?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/HolyArrs/HolyArrs) |
| ---: | --- |

## Description

[HolyArrs](https://holyarrs.com/) is one self-hosted app for shows, movies and music. It takes requests, searches your indexers, sends releases to your downloader, and files them in your library with subtitles. Its developer describes it as still in beta.

## Install/Setup

### First run

Open `http://<your-server>:6262` right after the first start and create the owner account. There is no default password: until the account exists, whoever opens HolyArrs first becomes the owner. A short setup then asks for your folders, a downloader and an indexer.

HolyArrs does not download by itself. It connects to a downloader you already run, such as [qBittorrent](../qbittorrent/README.md) or [SABnzbd](../sabnzbd/README.md).

### Folders

The [HolyArrs documentation](https://docs.holyarrs.com/start/folders/) recommends one shared parent folder for downloads and media, instead of separate `/movies`, `/tv`, `/music` and `/downloads` mounts, so that imports are instant hardlinks or moves rather than full copies. The `/storage` mount of this template does that. Use paths inside it, such as `/storage/movies` and `/storage/downloads`, and give your downloader the same mount.

HolyArrs runs as your `PUID` and `PGID`, which need write access to those folders. Keep the config folder on a local disk, never on a network share.

### Host names and reverse proxies

HolyArrs answers on IP addresses and `localhost`. To sign in through another name, add it to `HOLYARRS_ALLOWED_HOSTS` in `.env.app.holyarrs`. Behind a reverse proxy, also set `HOLYARRS_TRUSTED_PROXIES`, and `HOLYARRS_URL_BASE` if you serve it under a path.

### Backups

`holyarrs.key` in the config folder unlocks the stored passwords and keys, and HolyArrs' own backups don't include it. Keep a copy of it somewhere safe.

For general assistance, visit our [support page](https://dockstarter.com/basics/support/).
