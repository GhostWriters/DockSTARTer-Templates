# Homeio

[Homeio](https://homeio.app/) is an open-source web desktop for a self-hosted
home server. It includes a Docker app store, file manager and backup tools.

## Install/Setup

Set a unique hexadecimal `DB_PASSWORD` in
`.env.app.homeio-database` before starting (generate one with
`openssl rand -hex 32`). Open Homeio at port 12026 and create the admin account.

The Docker socket gives Homeio administrative access to the Docker host. Keep
the interface on a trusted network. Homeio protects its own Compose project,
including other DockSTARTer-managed apps in that project. Use DockSTARTer to
control those apps and Homeio for apps installed through its own store.

The data directory is mounted at the same absolute path on both sides so
containers installed by Homeio can access their host bind mounts. Keep the
database password and back up the data, stacks and PostgreSQL folders before
removing the template. Reuse the same database password when re-adding it.

Host-specific features such as native network management require a native
Homeio installation. Usage telemetry is disabled by default in this template.
