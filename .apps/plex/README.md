# Plex

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/plex)

| **lsio** (default) | [![Docker Pulls](https://img.shields.io/docker/pulls/linuxserver/plex?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/linuxserver/plex) [![GitHub Stars](https://img.shields.io/github/stars/linuxserver/docker-plex?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/linuxserver/docker-plex) |
| ---: | --- |
| **hotio** | [![GitHub Container Registry](https://img.shields.io/badge/ghcr.io-hotio%2Fplex-607D8B?style=flat-square&logo=github)](https://github.com/hotio/plex/pkgs/container/plex) [![GitHub Stars](https://img.shields.io/github/stars/hotio/plex?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/hotio/plex) |
| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/plexinc/pms-docker?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/plexinc/pms-docker) [![GitHub Stars](https://img.shields.io/github/stars/plexinc/pms-docker?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/plexinc/pms-docker) |

## Description

[Plex](https://plex.tv/) organizes video, music and photos from personal media
libraries and streams them to smart TVs, streaming boxes and mobile devices.
This container is packaged as a standalone Plex Media Server. has always been a
top priority. Straightforward design and bulk actions mean getting things done
faster.

## Install/Setup

This application does not have any specific setup instructions documented. If
you need assistance setting up this application please visit our
[support page](https://dockstarter.com/basics/support/).

### Choosing an Image

`PLEX__IMAGE_SOURCE` in `.env` picks which image runs (for an instance,
`PLEX__<INSTANCE>__IMAGE_SOURCE`):

| Value | Image |
| --- | --- |
| blank or `default` | the template's default image |
| `lsio` | [linuxserver's](https://docs.linuxserver.io/images/docker-plex/) `lscr.io/linuxserver/plex`, which supports [docker mods](https://dockstarter.com/images/linuxserver/) |
| `hotio` | [hotio's](https://hotio.dev/containers/plex/) `ghcr.io/hotio/plex`, which has a [built-in WireGuard VPN](https://dockstarter.com/images/hotio/) |
| `official` | the developer's own [`plexinc/pms-docker`](https://github.com/plexinc/pms-docker) |

The settings in `.env.app.plex` are grouped by the image they apply to; the
other images ignore them.

To send the app's traffic through hotio's VPN, see
[hotio's images](https://dockstarter.com/images/hotio/).

Each image may keep the app's own settings in a different place inside the
config folder, so back up the folder before switching an app that's already set
up, and check its settings afterwards.

The images name some settings differently:

| Purpose | linuxserver | hotio | official |
| --- | --- | --- | --- |
| Claim the server | `PLEX_CLAIM` | `PLEX_CLAIM_TOKEN` | `PLEX_CLAIM` |
| Updates | `VERSION` (`docker`, `latest`, `public`, `plexpass`) | `PLEX_BETA_INSTALL` (`false`, `true` for the Plex Pass beta, or a URL to a Plex `.deb`) | `PLEX__TAG`: `public` or `plexpass` install that release at start |
| Advertised URLs | none | `PLEX_ADVERTISE_URL` (every start) | `ADVERTISE_IP` (first start only) |
| Networks without sign-in | none | `PLEX_NO_AUTH_NETWORKS` (every start) | `ALLOWED_NETWORKS` (first start only) |

### Common Issue: Playback fails for certain media

One possible resolution to this issue is to remove the codecs folder:

```bash
find "~/.config/appdata/plex/Library/Application Support/Plex Media Server/Codecs"* -type d -exec rm -rv {} +
```

Or place a custom init script in your config (ex:
`~/.config/appdata/plex/custom-cont-init.d/00-plex-remove-codecs`):

```bash
#!/usr/bin/with-contenv bash
set -euo pipefail
IFS=$'\n\t'

echo "Remove codecs: start"

find "/config/Library/Application Support/Plex Media Server/Codecs/"* -type d -exec rm -rv {} +

echo "Remove codecs: end"
```

This will run every time the container restarts.

### Common Issue: Cannot Claim Server on First Run

If you are starting the Plex container for the first time and cannot claim your
server to set it up there are 3 methods you can try to resolve the issue:

#### 1. Set the PLEX_CLAIM variable

With hotio's image the variable is `PLEX_CLAIM_TOKEN` instead (see
[Choosing an Image](#choosing-an-image)).

```bash
docker stop plex
docker rm plex
```

```bash
# removes the config folder for plex
# !WARNING! do NOT do this if you have already setup your plex server and are having issues connecting to it, skip to option 3 instead
rm -rf ~/.config/appdata/plex
```

```bash
sudo nano ~/.config/compose/.env.app.plex
# with the nano file editor open locate the PLEX_CLAIM variable
# go to https://www.plex.tv/claim/ in your browser and get the claim token set your PLEX_CLAIM variable
# the token expires in 5 minutes, so we'll want to get the rest done quickly
# ctrl+x to save and exit nano
```

```bash
ds2 -c up plex
```

Then try again to claim the server by visiting
`http://yourserverip:32400/web/index.html`

#### 2. Host Network Mode

If the first method does not work, edit your `.env` and set
`PLEX__NETWORK_MODE=host`. Run `ds2 -c` and then attempt to claim your server.
After claiming your server set `PLEX__NETWORK_MODE=` (back to blank).

#### 3. Claim helper script

If the first and second methods both have not worked this script should make it
happen.

```bash
docker exec -it plex /bin/bash
```

```bash
# download the script
curl -L -o plex-claim-server.sh https://github.com/uglymagoo/plex-claim-server/raw/master/plex-claim-server.sh
```

```bash
# make the script executable
chmod +x plex-claim-server.sh
```

```bash
# go to https://www.plex.tv/claim/ in your browser and get the claim token and replace PLEX_CLAIM with this token in the next command, please use use the double quotes around your claim token
./plex-claim-server.sh "PLEX_CLAIM"
```

```bash
# fix permissions
chown abc:abc "/config/Library/Application Support/Plex Media Server/Preferences.xml"
```

```bash
# leave the container
exit
```

```bash
docker restart plex
```

### How To Run Plex Different Pass Versions

Edit `~/.config/compose/.env.app.plex` and set:

```bash
VERSION=plexpass
```

With hotio's image, set `PLEX_BETA_INSTALL='true'` instead to install the Plex
Pass beta.

Then run:

```bash
ds2 -c up plex
```

### Rebuilding From Scratch

Thankfully, some of this information is well documented (but not easily found)
over on Plex's website here!

- Moving an installation to another system:
  [https://support.plex.tv/articles/201370363-move-an-install-to-another-system/](https://support.plex.tv/articles/201370363-move-an-install-to-another-system/)
- Where is the Plex Media Server data directory?
  [https://support.plex.tv/articles/202915258-where-is-the-plex-media-server-data-directory-located/](https://support.plex.tv/articles/202915258-where-is-the-plex-media-server-data-directory-located/)

### Hardware Transcoding

If you would like to have Plex use a GPU that is attached to your DockSTARTer
host, you can do this using an
[override](https://dockstarter.com/overrides/introduction/) like so:

```yaml
plex:
  devices:
    - /dev/dri:/dev/dri
```

Refer to this forum post for details:
[Using Hardware Acceleration in Docker](https://forums.plex.tv/t/using-hardware-acceleration-in-docker/229702/3)

### Using fast or large storage for specific Plex configs

By default Plex will Cache, Log, Transcode, and store metadata to the config
folder for Plex (usually `~/.config/appdata/plex/`). You may wish to use other
disks that are faster, or have more space available for these things. You can do
this using an [override](https://dockstarter.com/overrides/introduction/) like
so:

```yaml
plex:
  volumes:
    - "/mnt/fastDisk/cache:/config/Library/Application Support/Plex Media Server/Cache"
    - "/mnt/bigDisk/logs:/config/Library/Application Support/Plex Media Server/Logs"
    - "/mnt/bigDisk/media:/config/Library/Application Support/Plex Media Server/Media"
    - "/mnt/bigDisk/metadata:/config/Library/Application Support/Plex Media Server/Metadata"
    - "/mnt/fastDisk/transcode:/config/Library/Application Support/Plex Media Server/Cache/Transcode/Sessions"
```

These volumes are all optional. If your config folder runs on an SSD with enough
space you might not need any of them. If your config is stored on an SSD with
very little space, you might only relocate the ones above that mention
`bigDisk`. If your config is stored on a slower disk with plenty of space you
might only relocate the ones above that mention `fastDisk`.
