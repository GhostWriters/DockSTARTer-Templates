#!/usr/bin/env python3
"""Check the help files (<app>.meta.toml) of every app template.

Each file must be valid TOML, and its variable tables must belong to the app:
"<APP><__INSTANCE>__NAME" for a variable in .env, or "<file>:NAME" for one in
the .env.app.<file> file of the template.
"""

import sys
import tomllib
from pathlib import Path


def check_app(folder: Path) -> list[str]:
    app = folder.name
    path = folder / f"{app}.meta.toml"
    if not path.exists():
        return []
    try:
        with path.open("rb") as f:
            meta = tomllib.load(f)
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        return [f"{path}: {e}"]

    names = {p.name.removeprefix(".env.app.") for p in folder.glob(".env.app.*")}
    # .env.app.<app>-database is addressed as <app><__instance>-database.
    files = {n.replace(app, app + "<__instance>", 1) for n in names}
    errors: list[str] = []
    for key in meta:
        if key == "app" or key.startswith(f"{app.upper()}<__INSTANCE>__"):
            continue
        file, sep, name = key.partition(":")
        if not (sep and name and file in files):
            errors.append(f"{path}: '{key}' isn't a variable of this app")
    return errors


def main() -> int:
    apps = Path(sys.argv[1] if len(sys.argv) > 1 else ".apps")
    folders = [p for p in sorted(apps.iterdir()) if p.is_dir() and not p.name.startswith(".")]
    errors = [e for folder in folders for e in check_app(folder)]
    for e in errors:
        print(e)
    print(f"Checked {len(folders)} app folders: {len(errors)} problem(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
