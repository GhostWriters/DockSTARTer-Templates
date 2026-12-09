# Contributing

All code in this repository should be neat and tidy.

More important than being beautiful is being functional. This repository is primarily shell scripts and YAML files.

We use [GitHub Actions](https://github.com/GhostWriters/DockSTARTer/actions) to run [checks](https://github.com/GhostWriters/DockSTARTer/tree/main/.github/workflows) on the code in the repository. Code must pass checks run by GitHub Actions in order to merge to the `main` branch of the repository.

Try not to [code like a cowboy](https://en.wikipedia.org/wiki/Cowboy_coding).

## Setting up your Dev Environment

You need [DockSTARTer2](https://dockstarter.com) installed, and a fork of this repository cloned onto your system. In later steps we'll refer to the location of your clone as `/path/to/your/templates-repo`.

New templates are drafted and tested as [user templates](https://dockstarter.com/advanced/user-templates/) in `~/.config/compose/user/apps`, which DockSTARTer2 uses just like the built-in ones. Once your template works, you copy it into your fork and open a pull request.

## Adding an App

So you want to add a new app to DockSTARTer2? It's pretty easy if you have a working docker compose.

1. Start a user template for your app. This creates `~/.config/compose/user/apps/<appname>` from the `.TEMPLATE` starter files:

   ```bash
   ds2 --app-template-new <appname>
   ```

   To change an existing app instead, copy its template with `ds2 --app-template-extract <appname>`.

1. Fill in the .yml files. Read through the [YAML files](#yaml-files) section to understand which files to create and how to split your container's configuration across them.
1. Test your template as suggested in the [Testing](#testing) section.
1. Write app specific documentation in the template's `README.md`.
1. Copy the finished folder into `/path/to/your/templates-repo/.apps/<appname>`, then commit it and open a pull request.

Once your pull request is merged, remove your user template, or hide it by starting its folder name with a dot, so DockSTARTer2 uses the built-in template.

### Testing

- Try adding and removing using the CLI. `ds2 -a <appname>` and `ds2 -r <appname>`
- `ds2 -c` should successfully start your new app container. Test the DockSTARTer2 created container for app specific functionality
- Try adding and removing from the GUI. (`ds2` to launch the GUI.) User templates are shown underlined.

## Shell scripts

- Remember [Shell Scripts Matter](https://dev.to/thiht/shell-scripts-matter)
- [Use the Unofficial Bash Strict Mode](http://redsymbol.net/articles/unofficial-bash-strict-mode/)
- Follow the [Shell Style Guide](https://google.github.io/styleguide/shell.xml)
- Use [Defensive BASH Programming](https://web.archive.org/web/20180917174959/http://www.kfirlavi.com/blog/2012/11/14/defensive-bash-programming/)
- Should be validated using the following tools (recommended to be installed locally):
  - [shellcheck](https://github.com/koalaman/shellcheck)
  - [shfmt](https://github.com/mvdan/sh)

## YAML files

- Should be formatted with [https://prettier.io/](https://prettier.io/)
- Should be sorted alphabetically
- Are separated into multiple files:
  - `<appname>.yml` is the main YAML template for an app and should have elements in the following order:
    - `container_name` should match `<appname>`
    - `env_file` should point at `.env.app.<appname>`
    - `environment` should contain the environment variables used by the app
      - `- TZ=${TZ}` is always included even if not needed unless some other form of timezone variable is used
    - `restart` should be `unless-stopped` or should include a comment about why another option is used
    - `volumes` should contain the volumes used by the app
      - `- /etc/localtime:/etc/localtime:ro` is always included
      - `- ${DOCKER_VOLUME_CONFIG}/<appname>:<container_config>` should be used to define the primary config directory for the app
  - `<appname>.labels.yml` sets the labels used by the app menu:
    - `com.dockstarter.appinfo.deprecated: "<true|false>"` indicates if an app is deprecated
    - `com.dockstarter.appinfo.description: "<Description>"` will show the description in the menus
    - `com.dockstarter.appinfo.nicename: "<AppName>"` must match `<appname>` exactly but can have mixed case. Ex: Portainer vs PORTAINER
  - `<appname>.hostname.yml` sets the hostname to use the `${DOCKER_HOSTNAME}` variable
  - `<appname>.storage.yml`, `<appname>.storage2.yml`, `<appname>.storage3.yml`, `<appname>.storage4.yml` mount `${DOCKER_VOLUME_STORAGE}`, `${DOCKER_VOLUME_STORAGE2}`, etc. Omit any that aren't needed
  - `<appname>.folders` lists directories (e.g. under `${DOCKER_VOLUME_CONFIG}`) to create before the app starts
  - `<appname>.devices.yml` mounts host devices (e.g. `/dev/dri` for GPU transcoding). Only needed if the app requires direct hardware access; gated by `<APPNAME>_DEVICES`, same pattern as `<APPNAME>_STORAGE_ON`
  - `<appname>.netmode.yml` contains the `<APPNAME>_NETWORK_MODE` variable
  - `<appname>.ports.yml` contains the ports used by the app. This file can be excluded if the app does not require ports
  - At least one of the following files must be included:
    - `<appname>.aarch64.yml` defines the aarch64 or arm64 image, should include an image tag (default is `latest`)
    - `<appname>.x86_64.yml` defines the x86_64 image, should include an image tag (default is `latest`)

## .env.example file

- Contains environment variables to be used in the YAML templates
- All variables should be UPPERCASE
- Variables are split into sections with a comment to indicate the section name.
- Sections should be in the following order
  - `# Global Settings`
  - `# VPN Settings`
  - `# END OF DEFAULT SETTINGS` should be the last non-blank line in the file and followed by a blank line. Variables for apps enabled by DS will be placed alphabetically beneath this like. Users may also define their own variables after this point in their .env file

## Markdown files

- Should be checked with [markdownlint](https://github.com/markdownlint/markdownlint)
  - [Rules](https://github.com/markdownlint/markdownlint/blob/master/docs/RULES.md#rules) MD013, MD033, and MD034 are exempted from linting. E.g. running from the CLI `mdl -r ~MD013,~MD033,~MD034 <.md file path>`
