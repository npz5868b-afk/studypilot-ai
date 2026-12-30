"""Verify the file fingerprints locked by the published integration bundles."""

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BUNDLES = {
    "v1": "config/integration_bundle_v1.json",
    "v2": "config/week7_v2_bundle.json",
}


def verify(bundle_path: Path) -> list[str]:
    records = json.loads(bundle_path.read_text(encoding="utf-8"))["sha256"]
    if not isinstance(records, dict) or not records:
        raise ValueError(f"No file fingerprints in {bundle_path.name}")
    failures = []
    for name, expected in sorted(records.items()):
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            failures.append(f"{name} — missing or outside the checkout")
            continue
        with path.open("rb") as stream:
            checksum = hashlib.file_digest(stream, "sha256").hexdigest()
        if checksum != expected:
            failures.append(f"{name} — checksum mismatch")
    if not failures:
        print(f"{bundle_path.name}: verified {len(records)} file fingerprints")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", choices=("all", *BUNDLES), default="all")
    version = parser.parse_args().release
    bundles = BUNDLES.values() if version == "all" else [BUNDLES[version]]
    failures = []
    for bundle in bundles:
        try:
            failures.extend(verify(ROOT / bundle))
        except (OSError, ValueError, TypeError, KeyError) as error:
            failures.append(f"{bundle} — {error}")
    for failure in failures:
        print(failure)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
