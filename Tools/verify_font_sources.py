#!/usr/bin/env python3
"""Verify provisioned public upstream files against the expected R0 source lock.

No network, no font installation, no admission claim. The caller prepares
<root>/<family-id>/<filename> from the explicit URL or pinned archive member.
"""
import argparse
import hashlib
import json
from pathlib import Path

LOCK = Path(__file__).resolve().parents[1] / "Design/FontSources.lock.json"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--tier", choices=["core", "all"], default="all")
    args = parser.parse_args()
    lock = json.loads(LOCK.read_text())
    root = args.root.resolve(strict=True)
    total = fonts = size = 0
    for family in lock["families"]:
        if args.tier == "core" and family["tier"] != "core":
            continue
        for item in family["files"]:
            name = item["filename"]
            if Path(name).name != name or name in (".", ".."):
                raise ValueError("invalid filename")
            path = root / family["id"] / name
            if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(root):
                raise ValueError("missing or unsafe source: " + str(path))
            if path.stat().st_size != item["bytes"]:
                raise ValueError("size mismatch: " + str(path))
            with path.open("rb") as f:
                digest = hashlib.file_digest(f, "sha256").hexdigest()
            if digest != item["sha256"]:
                raise ValueError("hash mismatch: " + str(path))
            total += 1
            if item["kind"] == "font":
                fonts += 1
                size += item["bytes"]
    print(json.dumps({"status": "PASS_SOURCE_BYTES_ONLY", "tier": args.tier,
                      "verifiedResources": total, "fontFiles": fonts,
                      "fontBytes": size, "runtimeAdmission": False}, indent=2))

if __name__ == "__main__":
    main()
