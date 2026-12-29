#!/usr/bin/env python3
"""Check the image table in the README.md of every app template.

The table is above the '## Description' heading and has one row for each image
that the app can use:

    | **<source>** | <badges> |
    | ---: | --- |

The rules, for apps that aren't deprecated:

1. README.md has this table.
2. Every row has a badge or link that names an image, and all of those in one
    row name the same image: the one in the app's arch files.
3. Every image that the app can use has its own row.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ARCHES = ("x86_64", "aarch64")
SEPARATOR = "| ---: | --- |"
ROW = re.compile(r"^\| \*\*[^*|]+\*\*(?: \(default\))? \| (?P<badges>.+) \|$")
DEPRECATED = re.compile(r"""com\.dockstarter\.appinfo\.deprecated:\s*["']?true""")
SERVICE = re.compile(r"^  (\S+):\s*$")
IMAGE = re.compile(r"^    image:\s*[\"']?([^\s\"']+)")
# Each pattern finds an image's name in a badge or link.
NAMES = (
    re.compile(r"img\.shields\.io/docker/pulls/([^?)]+)"),
    re.compile(r"hub\.docker\.com/(?:r/)?([^?)]+)"),
    re.compile(r"gitlab\.com/([^?)]+)/container_registry"),
)
GHCR_BADGE = re.compile(r"img\.shields\.io/badge/ghcr\.io-(.+?)-[0-9A-Fa-f]{6}[?)]")
GHCR_LINK = re.compile(
    r"github\.com/(?:(?:users|orgs)/([^/)]+)/packages/container/package|([^/)]+)/[^/)]+/pkgs/container)/([^?)]+)"
)


def image_name(image: str) -> str:
    """Return the image without its registry and tag, as <owner>/<name>."""
    parts = image.split(":", 1)[0].lower().strip("/").split("/")
    if len(parts) > 1 and "." in parts[0]:
        parts = parts[1:]
    if len(parts) > 1 and parts[0] in ("library", "_"):
        parts = parts[1:]
    return "/".join(parts)


def used_images(folder: Path) -> dict[str, set[str]]:
    """Return the images of the app's own service in its arch files, by variant."""
    app = folder.name
    images: dict[str, set[str]] = {}
    for arch in ARCHES:
        for path in sorted(folder.glob(f"{app}.{arch}*.yml")):
            variant = path.stem.partition("-")[2]
            service = None
            for line in path.read_text(encoding="utf-8").splitlines():
                if m := SERVICE.match(line):
                    service = m[1]
                elif service == f"{app}<__instance>" and (m := IMAGE.match(line)):
                    images.setdefault(variant, set()).add(image_name(m[1]))
    if len(images) > 1:
        images.pop("", None)  # the files without a variant are a copy of the default
    return images


def named_images(badges: str) -> set[str]:
    """Return the images that the badges and links of a row name."""
    names = {image_name(unquote(name)) for pattern in NAMES for name in pattern.findall(badges)}
    names |= {image_name(f"{account or owner}/{name}") for account, owner, name in GHCR_LINK.findall(badges)}
    names |= {
        image_name(unquote(label).replace("--", "-").replace("__", "_"))
        for label in GHCR_BADGE.findall(badges)
    }
    return names


def check_app(folder: Path) -> list[str]:
    app = folder.name
    labels = folder / f"{app}.labels.yml"
    if not labels.exists() or DEPRECATED.search(labels.read_text(encoding="utf-8")):
        return []
    readme = folder / "README.md"
    if not readme.exists():
        return [f"{readme}: missing"]

    top = readme.read_text(encoding="utf-8").split("\n## Description", 1)[0].splitlines()
    if SEPARATOR not in top:
        return [f"{readme}: no image table above '## Description' (see .apps/.TEMPLATE/README.md)"]

    errors: list[str] = []
    images = used_images(folder)
    found: set[str] = set()
    for line in top:
        if not line.startswith("|") or line == SEPARATOR:
            continue
        row = ROW.match(line)
        if not row:
            errors.append(f"{readme}: a row of the image table must look like '| **<source>** | <badges> |': {line[:60]}")
            continue
        source = line.split("|")[1].strip()
        names = named_images(row["badges"])
        if not names:
            errors.append(f"{readme}: the row {source} has no badge or link that names its image")
            continue
        variants = {variant for variant, used in images.items() if names <= used}
        if not variants:
            used = ", ".join(sorted({name for used in images.values() for name in used}))
            errors.append(f"{readme}: the row {source} names {', '.join(sorted(names))}, but the app uses {used}")
        found |= variants
    if not errors:
        for variant in sorted(images.keys() - found):
            errors.append(f"{readme}: no row for {', '.join(sorted(images[variant]))}")
    return errors


def main() -> int:
    apps = Path(sys.argv[1] if len(sys.argv) > 1 else ".apps")
    folders = sorted(p for p in apps.iterdir() if p.is_dir() and not p.name.startswith("."))
    errors = [e for folder in folders for e in check_app(folder)]
    for e in errors:
        print(e)
    print(f"Checked {len(folders)} app folders: {len(errors)} problem(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
