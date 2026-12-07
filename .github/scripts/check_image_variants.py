#!/usr/bin/env python3
"""Check the image variant files of every app template.

A variant of file <name>.yml is <name>-<value>.yml, chosen with the app's
<APP><__INSTANCE>__IMAGE_SOURCE variable. Versions of DockSTARTer without
variant support only read the untagged files, so those must always be one
complete variant: the default. The rules:

1. A varied file other than an arch file has a copy for every variant the app
    has. An empty copy means that variant doesn't use the file.
2. The untagged file is byte-identical to the default variant's copy, or is
    absent when the default's copy is empty.
3. Every varied file of an app has the same default.
4. An arch file (<app>.<arch>.yml) may be missing for a variant: that variant
    isn't available on that arch. Rule 2 applies to each arch the untagged
    files cover.

Also: 'default' is not a valid variant name (it means the same as blank),
variant names are lowercase letters and digits, and an app with variants has
an IMAGE_SOURCE variable in its .env file.
"""

import re
import sys
from pathlib import Path

ARCHES = ("x86_64", "aarch64")
VARIANT_FILE = re.compile(r"^(?P<base>.+)-(?P<value>[^-]+)\.yml$")
VALID_VALUE = re.compile(r"^[a-z0-9]+$")


def check_app(folder: Path) -> list[str]:
    app = folder.name
    errors: list[str] = []
    # variants[base file name][value] = content of the copy
    variants: dict[str, dict[str, bytes]] = {}
    for path in sorted(folder.glob("*.yml")):
        m = VARIANT_FILE.match(path.name)
        if not m or not m["base"].startswith(app):
            continue
        value = m["value"]
        if value == "default":
            errors.append(f"{path}: 'default' is reserved (it means the same as blank)")
            continue
        if not VALID_VALUE.match(value):
            errors.append(f"{path}: variant name '{value}' must be lowercase letters and digits")
            continue
        variants.setdefault(m["base"] + ".yml", {})[value] = path.read_bytes()
    if not variants:
        return errors

    values = sorted({v for copies in variants.values() for v in copies})
    arch_files = {f"{app}.{arch}.yml" for arch in ARCHES}

    # Rule 1: non-arch files have a copy for every variant.
    for base, copies in sorted(variants.items()):
        if base in arch_files:
            continue
        for value in values:
            if value not in copies:
                errors.append(f"{folder / base}: no {base[:-4]}-{value}.yml (add one, empty if '{value}' doesn't use this file)")

    # Rules 2 and 3: find the variant the untagged files match.
    candidates = set(values)
    for base, copies in sorted(variants.items()):
        untagged = folder / base
        content = untagged.read_bytes() if untagged.exists() else None
        if base in arch_files and content is None:
            continue  # no untagged file for this arch: nothing to match
        matching = set()
        for value in values:
            copy = copies.get(value)
            if copy is None:
                continue  # arch file missing for this variant (rule 4)
            if content is None and copy == b"":
                matching.add(value)
            elif content is not None and copy == content:
                matching.add(value)
        if not matching:
            errors.append(f"{untagged}: matches no variant's copy (it must equal the default's)")
        candidates &= matching

    if not errors:
        if not candidates:
            errors.append(f"{folder}: the untagged files don't all match the same variant")
        elif len(candidates) > 1:
            errors.append(f"{folder}: variants {', '.join(sorted(candidates))} are identical")

    # IMAGE_SOURCE in the app's .env.
    env = folder / ".env"
    var = f"{app.upper()}<__INSTANCE>__IMAGE_SOURCE="
    if not env.exists() or not any(line.startswith(var) for line in env.read_text(encoding="utf-8").splitlines()):
        errors.append(f"{env}: missing {var[:-1]}, needed by its image variants")

    return errors


def main() -> int:
    apps = Path(sys.argv[1] if len(sys.argv) > 1 else ".apps")
    errors = [e for folder in sorted(p for p in apps.iterdir() if p.is_dir()) for e in check_app(folder)]
    for e in errors:
        print(e)
    checked = sum(1 for p in apps.iterdir() if p.is_dir())
    print(f"Checked {checked} app folders: {len(errors)} problem(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
