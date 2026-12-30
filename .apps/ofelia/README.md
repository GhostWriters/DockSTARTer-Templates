# Ofelia

[![Compose Templates](https://img.shields.io/static/v1?style=flat-square&color=607D8B&label=compose&message=templates)](https://github.com/GhostWriters/DockSTARTer-Templates/tree/main/.apps/ofelia)

| **official** | [![Docker Pulls](https://img.shields.io/docker/pulls/mcuadros/ofelia?style=flat-square&color=607D8B&label=docker%20pulls&logo=docker)](https://hub.docker.com/r/mcuadros/ofelia) [![GitHub Stars](https://img.shields.io/github/stars/mcuadros/ofelia?style=flat-square&color=607D8B&label=github%20stars&logo=github)](https://github.com/mcuadros/ofelia) |
| ---: | --- |

## Description

[Ofelia](https://github.com/mcuadros/ofelia) is a job scheduler for Docker, made
to replace cron. It runs commands on a schedule, inside running containers or in
new ones.

## Install/Setup

Ofelia has no web page. Its jobs are in its configuration file,
`~/.config/appdata/ofelia/config.ini`. If there's none yet, DockSTARTer creates
one with a job that writes the date to Ofelia's log once a day. Older versions
of DockSTARTer don't, and Ofelia doesn't start without at least one job, so
create the file yourself then:

```ini
[job-local "heartbeat"]
schedule = @daily
command = date
```

Add your own jobs to it. For example, this one runs a command inside the running
container `mycontainer` every night at 1:30:

```ini
[job-exec "my-job"]
schedule = 0 30 1 * * *
container = mycontainer
command = touch /tmp/example
```

The first number in `schedule` is the seconds. Once you have a job of your own,
you can remove `heartbeat`. After a change, run `docker restart ofelia`.

See Ofelia's [jobs reference](https://github.com/mcuadros/ofelia/blob/v0.3.23/docs/jobs.md)
for the other kinds of jobs and all their settings.

### Using Labels Instead

Ofelia can read its jobs from the labels of your containers, but then it ignores
`config.ini`. To use labels, create an
[override](https://dockstarter.com/overrides/introduction/) that changes
Ofelia's command and adds the labels to the other container, here `myapp`:

```yaml
services:
  ofelia:
    command: daemon --docker
    depends_on:
      - myapp
  myapp:
    labels:
      ofelia.enabled: "true"
      ofelia.job-exec.my-job.schedule: "0 30 1 * * *"
      ofelia.job-exec.my-job.command: "touch /tmp/example"
```

Ofelia reads the labels only when it starts, so restart it after changing them.

### Security

Ofelia has access to the Docker socket, which lets it control every container
and, through them, the computer. Anyone who can change `config.ini` can do the
same.
