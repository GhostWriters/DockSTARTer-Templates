# DonutSync

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/donutsync)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/donutbrowser/donut-sync?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/donutbrowser/donut-sync) [![GitHub Stars](https://img.shields.io/github/stars/donutbrowser/donutbrowser?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/donutbrowser/donutbrowser) |
| ---: | --- |

## Description

[Donut Sync](https://donutbrowser.com/docs/self-hosting) is the sync server of [Donut Browser](https://github.com/donutbrowser/donutbrowser), an open-source (AGPL-3.0) anti-detect browser. It syncs profiles, proxies, groups and extensions between your devices. The data is end-to-end encrypted, and the server keeps it in an S3-compatible bucket.

## Install/Setup

DonutSync includes a bundled `donutsync-s3` storage service ([rclone](https://rclone.org/commands/rclone_serve_s3/)), so no separate S3 app is required:

1. In `.env.app.donutsync-storage`, set `S3_ACCESS_KEY_ID` and `S3_SECRET_ACCESS_KEY` to keys of your choice.
1. In `.env.app.donutsync`, set `SYNC_TOKEN` to the output of `openssl rand -hex 32`.
1. In `.env.app.donutsync`, set `S3_PUBLIC_ENDPOINT` to the storage address that your devices can open, such as `http://192.168.1.10:9000`. Donut Browser uploads and downloads files straight from storage, so port `9000` must be reachable from your devices too.
1. In Donut Browser, open **Account → Self-hosted** while signed out, enter `http://your-server:3929` as the Server URL and the `SYNC_TOKEN` as the Sync Token, then click **Test connection** and save.

Both ports speak plain HTTP, which is fine on your own network. To sync over the internet, put both behind an HTTPS reverse proxy, then use the `https://` addresses for `S3_PUBLIC_ENDPOINT` and the Server URL.

`DONUTSYNC__NETWORK_MODE` applies to both containers. With `host`, or the network of another container, set `S3_ENDPOINT` to `http://localhost:9000`.

Check that the server is up with `curl http://localhost:3929/readyz`, which returns `{"status":"ready","s3":true,...}`.

Volumes:

- The synced data is stored under `${DOCKER_VOLUME_CONFIG}/donutsync-s3/data`, and the storage cache under `${DOCKER_VOLUME_CONFIG}/donutsync-s3/cache`.

To use Cloudflare R2, Backblaze B2, AWS S3 or another S3 provider instead of the bundled storage, see the [self-hosting guide](https://donutbrowser.com/docs/self-hosting).

For general assistance, visit our [support page](https://dockstarter.com/basics/support/).
