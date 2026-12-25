#!/usr/bin/env python3
"""Rebuild all distributable ZIPs from version-controlled skill sources.

On the first run, recover source trees from valid legacy ZIPs when their
source directory is not yet checked in. New packages should always add their
source directory and manifest entry.
"""
from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "skill-sources"
OUTPUT = ROOT / "skill-packages"
MANIFEST = OUTPUT / "manifest.json"

SOURCES.mkdir(exist_ok=True)
OUTPUT.mkdir(exist_ok=True)

import json
manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
versions = {item["id"]: item["version"] for item in manifest["packages"]}

# Recover missing source trees from the existing distributable packages.
for package_id in versions:
    destination = SOURCES / package_id
    archive = OUTPUT / f"{package_id}-v{versions[package_id]}.zip"
    if destination.exists() or not archive.exists():
        continue
    destination.mkdir(parents=True)
    with ZipFile(archive) as bundle:
        for member in bundle.infolist():
            parts = PurePosixPath(member.filename).parts
            if not parts or parts[0] != package_id or len(parts) < 2:
                continue
            target = destination.joinpath(*parts[1:])
            if member.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(bundle.read(member))
    print(f"Recovered source tree {destination.relative_to(ROOT)}")

# Rebuild every package deterministically from its source directory.
for package_id, version in versions.items():
    source = SOURCES / package_id
    if not source.is_dir():
        raise SystemExit(f"Missing source directory: {source}")
    archive = OUTPUT / f"{package_id}-v{version}.zip"
    with ZipFile(archive, "w", compression=ZIP_DEFLATED, compresslevel=9) as bundle:
        for path in sorted(source.rglob("*")):
            if path.is_file():
                bundle.write(path, PurePosixPath(package_id) / path.relative_to(source))
    print(f"Built {archive.relative_to(ROOT)}")
