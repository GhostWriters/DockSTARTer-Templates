#!/usr/bin/env python3
"""Check the help files (<app>.meta.toml) of every app template.

Each file must be valid TOML, and its variable tables must belong to the app:
"<APP><__INSTANCE>__NAME" for a variable in .env, or "<file>:NAME" for one in
the .env.app.<file> file of the template. A display name must be plain text in
one line, no other app's or its folder's, and the same in <app>.labels.yml, where DockSTARTer
reads it, and in the title of README.md.
"""

import re
import sys
import tomllib
from pathlib import Path

TITLE = re.compile(r"^# (.*)$", re.MULTILINE)
LABEL = re.compile(r"""^\s*com\.dockstarter\.appinfo\.displayname:\s*"(.*)"$""", re.MULTILINE)


def label_display_name(folder: Path) -> str | None:
    """Return the display name in an app's labels, or None."""
    path = folder / f"{folder.name}.labels.yml"
    found = LABEL.search(path.read_text(encoding="utf-8")) if path.exists() else None
    return found[1] if found else None


def check_display_name(name: object) -> str:
    """Return what's wrong with the displayname of an app, or ""."""
    if not isinstance(name, str) or not name or name != name.strip():
        return "must be text without spaces around it"
    if not name.isprintable() or "{{" in name or '"' in name or "\\" in name:
        return "must be plain text in one line, without style tags, double quotes and backslashes"
    return ""


def check_app(folder: Path, shown: dict[str, str]) -> list[str]:
    """Check an app's file. shown has the names taken so far, each with its app."""
    app = folder.name
    path = folder / f"{app}.meta.toml"
    label = label_display_name(folder)
    if not path.exists():
        return [] if label is None else [f"{path}: missing, for the displayname {label!r} in {app}.labels.yml"]
    try:
        with path.open("rb") as f:
            meta = tomllib.load(f)
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        return [f"{path}: {e}"]

    names = {p.name.removeprefix(".env.app.") for p in folder.glob(".env.app.*")}
    # .env.app.<app>-database is addressed as <app><__instance>-database.
    files = {n.replace(app, app + "<__instance>", 1) for n in names}
    errors: list[str] = []
    name = meta.get("app", {}).get("displayname")
    if name != label:
        errors.append(f"{path}: displayname is {name!r}, but {label!r} in {app}.labels.yml")
    if name is not None:
        if wrong := check_display_name(name):
            errors.append(f"{path}: displayname {name!r} {wrong}")
        elif (other := shown.setdefault(name.lower(), app)) != app:
            errors.append(f"{path}: the displayname {name!r} is the name of {other} too")
        readme = folder / "README.md"
        title = TITLE.search(readme.read_text(encoding="utf-8")) if readme.exists() else None
        if title and title[1] != name:
            errors.append(f"{readme}: the title is {title[1]!r}, not the displayname {name!r}")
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
    shown = {folder.name: folder.name for folder in folders}
    errors = [e for folder in folders for e in check_app(folder, shown)]
    for e in errors:
        print(e)
    print(f"Checked {len(folders)} app folders: {len(errors)} problem(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
