#!/usr/bin/env python3
"""Check the folder files of every app template.

<app>.folders has a folder on each line and nothing else. It's all that DockSTARTer, and
versions of DockSTARTer2 without support for the other file, read. <app>.folders.toml
names the folders of it that belong to a user other than PUID and PGID:

    [[folders]]
    user = "UID:GID"
    paths = ["FOLDER", "FOLDER"]

The rules:

1. A folder is a full path, and is listed once in a file.
2. Each [[folders]] has paths and a user, which is made of numbers or variables.
3. The folders in <app>.folders.toml are in <app>.folders too.
4. Variables are ${NAME} or ${NAME?}, and global ones or those in the app's .env file.
"""

import re
import sys
import tomllib
from pathlib import Path

VARIABLE = re.compile(r"\$\{([^}?]*)\??\}")
VARIABLE_LINE = re.compile(r"^\s*([\w<>]+)\s*=", re.MULTILINE)


def variables(path: Path) -> set[str]:
    return set(VARIABLE_LINE.findall(path.read_text(encoding="utf-8"))) if path.exists() else set()


def read_table(path: Path) -> tuple[list[str], list[str], list[str]]:
    """Return the folders and the users in path, and what's wrong with it."""
    try:
        content = tomllib.loads(path.read_text(encoding="utf-8"))
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        return [], [], [str(e)]
    groups = content.pop("folders", None)
    errors = [f"'{key}' isn't valid, only [[folders]] is" for key in content]
    if not groups or not isinstance(groups, list) or not all(isinstance(group, dict) for group in groups):
        return [], [], [*errors, "it has no [[folders]]"]
    folders: list[str] = []
    users: list[str] = []
    for group in groups:
        errors += [f"'{key}' isn't valid, only user and paths are" for key in group if key not in ("user", "paths")]
        paths = group.get("paths")
        if isinstance(paths, list) and paths and all(isinstance(path, str) for path in paths):
            folders += paths
        else:
            errors.append("a [[folders]] has no list of folders in paths")
        if "user" in group:
            users.append(str(group["user"]))
        else:
            errors.append("a [[folders]] has no user")
    return folders, users, errors


def check_app(app: Path, known: set[str]) -> list[str]:
    known = known | variables(app / ".env")
    errors: list[str] = []

    def check(path: Path, folders: list[str], users: list[str]) -> set[str]:
        """Add what's wrong with the folders and users in path to errors. Return the folders."""
        found: set[str] = set()
        for folder in folders:
            if not folder.startswith(("/", "${")) or folder != folder.strip():
                errors.append(f"{path}: '{folder}' isn't a full path")
            name = VARIABLE.sub(r"${\1}", folder)
            if name in found:
                errors.append(f"{path}: '{name}' is listed twice")
            found.add(name)
        for user in users:
            if not re.fullmatch(r"\d+(:\d+)?", VARIABLE.sub("0", user)):
                errors.append(f"{path}: the user '{user}' isn't valid, use UID or UID:GID")
        for text in [*folders, *users]:
            for variable in VARIABLE.findall(text):
                if variable not in known:
                    errors.append(f"{path}: '{variable}' isn't a global variable or one in {app.name}'s .env")
            if "$" in VARIABLE.sub("", text):
                errors.append(f"{path}: '{text}' has a variable that isn't ${{NAME}} or ${{NAME?}}")
        return found

    plain = app / f"{app.name}.folders"
    lines = plain.read_text(encoding="utf-8").splitlines() if plain.exists() else []
    listed = check(plain, [line for line in lines if line], [])

    table = app / f"{app.name}.folders.toml"
    if table.exists():
        folders, users, problems = read_table(table)
        errors += [f"{table}: {problem}" for problem in problems]
        for name in sorted(check(table, folders, users) - listed):
            errors.append(f"{table}: '{name}' isn't in {plain.name} too")
    return errors


def main() -> int:
    apps = Path(sys.argv[1] if len(sys.argv) > 1 else ".apps")
    known = variables(apps.parent / ".env")
    folders = [p for p in sorted(apps.iterdir()) if p.is_dir() and not p.name.startswith(".")]
    errors = [e for folder in folders for e in check_app(folder, known)]
    for e in errors:
        print(e)
    print(f"Checked {len(folders)} app folders: {len(errors)} problem(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
