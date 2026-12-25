#!/usr/bin/env python3
"""Rebuild distributable ZIPs from version-controlled skill sources."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "skill-sources"
OUTPUT = ROOT / "skill-packages"

for source in sorted(SOURCES.iterdir()):
    if not source.is_dir():
        continue
    archive = OUTPUT / f"{source.name}-v1.0.0.zip"
    if source.name == "viral-content-engineering":
        archive = OUTPUT / f"{source.name}-v0.1.0.zip"
    with ZipFile(archive, "w", compression=ZIP_DEFLATED, compresslevel=9) as bundle:
        for path in sorted(source.rglob("*")):
            if path.is_file():
                bundle.write(path, Path(source.name) / path.relative_to(source))
    print(f"Built {archive.relative_to(ROOT)}")
