# Contributing

All code in this repository should be neat and tidy.

More important than being beautiful is being functional. This repository is primarily YAML and environment files.

We use [GitHub Actions](https://github.com/GhostWriters/DockSTARTer-Templates/actions) to run [checks](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.github/workflows) on the code in the repository. Code must pass checks run by GitHub Actions in order to merge to the `main` branch of the repository.

Try not to [code like a cowboy](https://en.wikipedia.org/wiki/Cowboy_coding).

## Setting up your Dev Environment

You need [DockSTARTer2](https://dockstarter.com) installed, and a fork of this repository cloned onto your system. In later steps we'll refer to the location of your clone as `/path/to/your/templates-repo`.

New templates are drafted and tested as [user templates](https://dockstarter.com/advanced/user-templates/) in `~/.config/compose/user/apps`, which DockSTARTer2 uses just like the built-in ones. Once your template works, you copy it into your fork and open a pull request.

## Adding an App

So you want to add a new app to DockSTARTer2? It's pretty easy if you have a working docker compose.

1. Start a user template for your app with `ds2 --app-template-new <appname>`. This creates `~/.config/compose/user/apps/<appname>` from the `.TEMPLATE` starter files. To change an existing app instead, copy its template with `ds2 --app-template-extract <appname>`.
1. Fill in the .yml files. Read through the [YAML files](#yaml-files) section to understand which files to create and how to split your container's configuration across them.
1. Fill in the variables and the other files the app needs. See [Variable files](#variable-files) and [Other files](#other-files).
1. Test your template as suggested in the [Testing](#testing) section.
1. Write app specific documentation in the template's `README.md`.
1. Copy the finished folder into `/path/to/your/templates-repo/.apps/<appname>`, then commit it and open a pull request.

Once your pull request is merged, remove your user template, or hide it by starting its folder name with a dot, so DockSTARTer2 uses the built-in template.

### Testing

- Try adding and removing using the CLI. `ds2 -a <appname>` and `ds2 -r <appname>`
- `ds2 -c` should successfully start your new app container. Test the DockSTARTer2 created container for app specific functionality
- Try adding and removing from the GUI. (`ds2` to launch the GUI.) User templates are shown underlined.

## YAML files

- Should be formatted with [https://prettier.io/](https://prettier.io/)
- Should be sorted alphabetically
- Are separated into multiple files:
  - `<appname>.yml` is the main YAML template for an app and should have elements in the following order:
    - `container_name` uses the `<APPNAME>__CONTAINER_NAME` variable, which should be `<appname><__instance>`
    - `env_file` should point at `.env.app.<appname>`
    - `environment` should contain the environment variables used by the app
      - `- TZ=${TZ}` is always included even if not needed unless some other form of timezone variable is used
    - `restart` uses the `<APPNAME>__RESTART` variable, which should be `unless-stopped`
    - `volumes` should contain the volumes used by the app
      - `- /etc/localtime:/etc/localtime:ro` is always included
      - `- ${DOCKER_VOLUME_CONFIG}/<appname>:<container_config>` should be used to define the primary config directory for the app
  - `<appname>.labels.yml` sets the labels used by the app menu:
    - `com.dockstarter.appinfo.deprecated: "<true|false>"` indicates if an app is deprecated
    - `com.dockstarter.appinfo.description: "<Description>"` will show the description in the menus
    - `com.dockstarter.appinfo.displayname: "<App Name>"` is the app's own name, such as `Home Assistant`, for the menus and the headings in the `.env` files. Leave it out if it only differs from the `nicename` in upper and lower case. Put it in `<appname>.meta.toml` too
    - `com.dockstarter.appinfo.nicename: "<AppName>"` must match `<appname><__Instance>` exactly but can have mixed case and no spaces. Ex: `Portainer<__Instance>`
  - `<appname>.hostname.yml` sets the hostname from the `<APPNAME>__HOSTNAME` variable
  - `<appname>.storage.yml`, `<appname>.storage2.yml`, `<appname>.storage3.yml`, `<appname>.storage4.yml` mount `${DOCKER_VOLUME_STORAGE}`, `${DOCKER_VOLUME_STORAGE2}`, etc. Omit any that aren't needed
  - `<appname>.devices.yml` mounts host devices (e.g. `/dev/dri` for GPU transcoding). Only needed if the app requires direct hardware access; used when `<APPNAME>__DEVICES` is on
  - `<appname>.netmode.yml` uses the `<APPNAME>__NETWORK_MODE` variable. It replaces the hostname and ports files when that variable is set
  - `<appname>.ports.yml` contains the ports used by the app. This file can be excluded if the app does not require ports
  - At least one of the following files must be included:
    - `<appname>.aarch64.yml` defines the aarch64 or arm64 image, should include an image tag (default is `latest`)
    - `<appname>.x86_64.yml` defines the x86_64 image, should include an image tag (default is `latest`)

### Placeholders

An app can be added more than once, for example as `radarr` and `radarr__4k`, so every name in a template carries a placeholder for the instance. Keep them as they are; DockSTARTer2 fills them in.

| Placeholder | Used in | `radarr` | `radarr__4k` |
| --- | --- | --- | --- |
| `<__instance>` | Service names, folders, `.env.app` files | nothing | `__4k` |
| `<__INSTANCE>` | Variable names | nothing | `__4K` |
| `<__Instance>` | `nicename` and hostnames | nothing | `__4k`, first letter capitalized |

### Image variants

An app can offer more than one image, chosen with its `<APPNAME>__IMAGE_SOURCE` variable:

- Each file that differs has one copy per image, named `<file>-<variant>.yml`, such as `radarr.x86_64-hotio.yml`. An empty copy means the image doesn't need that file.
- The file without a variant in its name must be identical to the default image's copy.
- Config files (see [Config files](#config-files)) can differ too, in a folder for each image that needs them, named `config-<variant>`. An image without one gets no files.
- Run `python3 .github/scripts/check_image_variants.py .apps` to check the rules.

## Variable files

- `.env` holds the variables that DockSTARTer2 and the `.yml` files use, named `<APPNAME><__INSTANCE>__<NAME>` in uppercase. `<APPNAME><__INSTANCE>__ENABLED='false'` comes first, the rest is sorted alphabetically
- `.env.app.<appname>` holds the variables passed to the container, under the names the image expects
- An app with several containers can also have `.env.app.<appname>-<name>` for variables that containers share, and `.env.app.<appname>___<service>` for those of one container
- Port variables are named after the port inside the container (`<APPNAME><__INSTANCE>__PORT_8080`) and default to that same port
- Where a port shouldn't be open on every address of the computer by default, or needs a certain one, add a variable with the same number for the address (`<APPNAME><__INSTANCE>__IP_8080='127.0.0.1'`) and use it in `<appname>.ports.yml`: `${<APPNAME><__INSTANCE>__IP_8080?}:${<APPNAME><__INSTANCE>__PORT_8080?}:8080`. Blank means every address. If several ports share an address, let the others refer to the first one's variable. Other ports don't need one
- Put values in single quotes. Use double quotes when a value refers to another variable, such as `"${GLOBAL_LAN_NETWORK?}"`
- Give a variable whose use isn't obvious a one-line comment above it

## Config files

If an app doesn't start until it has a certain file in its config folder, put that file in the folder `config` of the template. That folder stands for `${DOCKER_VOLUME_CONFIG}`, and has these folders in it:

| Folder in the template | Folder that the files are copied to |
| --- | --- |
| `config/<appname>` | `${DOCKER_VOLUME_CONFIG}/<appname><__instance>` |
| `config/<appname>-<name>` | `${DOCKER_VOLUME_CONFIG}/<appname><__instance>-<name>`, for an app with more than one container |

So `.apps/prometheus/config/prometheus/etc/prometheus.yml` becomes `~/.config/appdata/prometheus/etc/prometheus.yml`. When DockSTARTer starts the app, it copies each file that isn't there yet, exactly as it is, and never replaces one.

- Only add what the app doesn't start without: no examples, and nothing that the app creates itself
- Give the files the app's own default settings, and nothing secret. Placeholders and variables aren't filled in, but some apps can read variables in their config files
- Mount the folder that a file is in, not the file itself: Docker creates a folder in place of a file that doesn't exist
- Older versions of DockSTARTer don't copy the files, so show what's in them in the app's `README.md`, with the path to create them at

## Other files

- `<appname>.folders` lists directories (e.g. under `${DOCKER_VOLUME_CONFIG}`) to create before the app starts, one on each line and nothing else. They can use the variables in `.env`, not those in `.env.app.<appname>`, and belong to `PUID` and `PGID`
- `<appname>.folders.toml` is a last resort, for an image that can't run as `PUID` and `PGID`: neither through its variables, for which some have to start with `user: root`, nor with `user: ${PUID?}:${PGID?}`. One that runs as `root` doesn't need it, as `root` can write to any directory. It names the directories that must belong to another `user`, written as `UID:GID`, or only `UID` for the group `PGID`. Keep them in `<appname>.folders` too, and put the `chown` command in the app's `README.md`: DockSTARTer and older versions of DockSTARTer2 don't read this file. Run `python3 .github/scripts/check_folders.py .apps` to check both files

  ```toml
  [[folders]]
  user = "33:33" # the user that the image runs as
  paths = ["${DOCKER_VOLUME_CONFIG}/<appname><__instance>/upload"]
  ```

- `<appname>.meta.toml` holds the help texts and the lists of values that DockSTARTer2 shows for the app and its variables. `displayname = "<App Name>"` in its `[app]` section has to be the same as in `<appname>.labels.yml`, where DockSTARTer reads it. Run `python3 .github/scripts/check_meta_toml.py .apps` to check it
- `<appname>.migrate` renames variables from earlier versions of a template. Each line has the new name followed by the old names, separated by `|`. When you rename a variable, add a line for it here
- `README.md` is the app's page on the documentation site. Its title is the app's `displayname`, if it has one, and texts that mention the app use that name too. Write the name out: GitHub and the documentation site don't fill in placeholders such as `<App Name>`. Copy its start from `.apps/.TEMPLATE/README.md`: above `## Description` it has the Compose Templates badge and a table with one row for each image that the app can use. The badges in a row name the image from the `.x86_64.yml` and `.aarch64.yml` files. For an image on `ghcr.io`, use the GitHub Container Registry badge, as in `.apps/homeio/README.md`. Run `python3 .github/scripts/check_readme_images.py .apps` to check it. When you mention another app that we have a template for, link its first mention to that app's page, such as `[Sonarr](../sonarr/README.md)`; the documentation site and DockSTARTer2 change these links so that they work there too

## Markdown files

- Should be checked with [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2), which reads the settings in `.markdownlint.yml`: `markdownlint-cli2 "**/*.md"`
