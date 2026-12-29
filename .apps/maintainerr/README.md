# Maintainerr

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/maintainerr)

| **official** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-maintainerr%2Fmaintainerr-607D8B?style=flat-square&logo=github)](https://github.com/Maintainerr/Maintainerr/pkgs/container/maintainerr) [![GitHub Stars](https://img.shields.io/github/stars/Maintainerr/Maintainerr?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/Maintainerr/Maintainerr) |
| ---: | --- |

## Description

[Maintainerr](https://github.com/maintainerr/maintainerr) is an automated media management tool designed to help users free up storage space on their media servers by identifying and removing unwatched or unwanted content. It integrates with platforms like [Plex](../plex/README.md), [Overseerr](../overseerr/README.md), [Radarr](../radarr/README.md), [Sonarr](../sonarr/README.md), [Jellyseerr](../jellyseerr/README.md), and [Tautulli](../tautulli/README.md), allowing users to set customizable rules for detecting media that is taking up space but not being used. Maintainerr can automatically create collections of such media, display them on the Plex home screen for a specified period before deletion, and then remove or unmonitor the files from your server. The application aims to simplify server maintenance by automating the cleanup process, making it easy to reclaim disk space without manual intervention.

## Install/Setup

When installing the Maintainerr container, it will create its data directory in `appdata` as the root user. If you see errors like:

> Could not create or access (files in) the data directory. Please make sure the necessary permissions are set

You will need to change the ownership of the directory to your user account. To do this, run:

```bash
sudo chown -R $USER:$USER ~/.config/appdata/maintainerr
```

Restart your container by running:

```bash
docker restart maintainerr
```

Setting the correct ownership will let you edit the files as needed and will help ensure the application runs properly, without permission issues.

If you need further assistance setting up this application, please visit the official
[GitHub repository](https://github.com/maintainerr/maintainerr) or our
[support page](https://dockstarter.com/basics/support/).
