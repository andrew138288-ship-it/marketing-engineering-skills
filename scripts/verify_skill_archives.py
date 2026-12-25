#!/usr/bin/env python3
"""Validate every distributable skill ZIP in skill-packages/."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_DIR = ROOT / "skill-packages"
MANIFEST = PACKAGE_DIR / "manifest.json"
REQUIRED = {"SKILL.md", "README.md", "rules.json"}


def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    expected = {item["archive"] for item in manifest["packages"]}
    archives = {path.name: path for path in PACKAGE_DIR.glob("*.zip")}
    failures: list[str] = []

    if expected != set(archives):
        failures.append(
            f"Manifest/archive mismatch. Missing: {sorted(expected - set(archives))}; "
            f"unindexed: {sorted(set(archives) - expected)}"
        )

    for name in sorted(expected & set(archives)):
        archive = archives[name]
        try:
            with ZipFile(archive) as bundle:
                corrupt = bundle.testzip()
                if corrupt:
                    failures.append(f"{name}: CRC failure in {corrupt}")
                    continue

                names = set(bundle.namelist())
                roots = {item.split("/", 1)[0] for item in names if "/" in item}
                root = next(iter(roots)) if len(roots) == 1 else None
                relative = {
                    item[len(root) + 1:] for item in names
                    if root and item.startswith(root + "/")
                } if root else names
                missing = REQUIRED - relative
                if missing:
                    failures.append(f"{name}: missing required files {sorted(missing)}")
                    continue

                with tempfile.TemporaryDirectory(prefix="skill-archive-") as temp:
                    bundle.extractall(temp)
                    package_root = Path(temp) / root if root else Path(temp)
                    tests = list(package_root.glob("test_*.py"))
                    if tests:
                        result = subprocess.run(
                            [sys.executable, "-m", "unittest", "discover", "-s", str(package_root), "-v"],
                            cwd=package_root,
                            check=False,
                        )
                        if result.returncode:
                            failures.append(f"{name}: unit tests failed")
                            continue
                print(f"PASS {name}: ZIP CRC, required files and bundled tests")
        except (BadZipFile, OSError) as exc:
            failures.append(f"{name}: {exc}")

    if failures:
        print("\\n".join(failures), file=sys.stderr)
        return 1
    print(f"Validated {len(expected)} skill archives.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
