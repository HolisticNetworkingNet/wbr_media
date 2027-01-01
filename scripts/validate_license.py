"""Validate that the repository consistently presents itself as MIT-licensed."""

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    required = (
        "MIT License" in license_text,
        'license = "MIT"' in pyproject,
        "MIT License" in readme,
    )
    if not all(required):
        raise SystemExit("repository license metadata is not consistently MIT")

    forbidden = ("proprietary and confidential", "all rights reserved")
    tracked = subprocess.check_output(
        ["git", "ls-files"], cwd=ROOT, text=True
    ).splitlines()
    for relative in tracked:
        if relative == "scripts/validate_license.py":
            continue
        path = ROOT / relative
        if path.is_file() and path.suffix.lower() not in {
            ".png",
            ".jpg",
            ".jpeg",
            ".gif",
        }:
            text = path.read_text(encoding="utf-8", errors="ignore").lower()
            if any(marker in text for marker in forbidden):
                raise SystemExit(f"non-MIT licensing implication found in {relative}")

    print("MIT license metadata and notices validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
