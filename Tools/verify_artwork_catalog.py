#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify the frozen ART-R0 candidate pack; use --pixel-proof to replay pixels."""
from __future__ import annotations

import argparse
import calendar
import hashlib
import json
from pathlib import Path
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
EDITION = ROOT / "Assets/SeasonalHeaders/botanical-watercolor/v1"
HEX = re.compile(r"[0-9a-f]{64}\Z")
EDITION_ID = "art.seasonal-header.botanical-watercolor"
SIZE = (2172, 724)
INK = (40, 45, 37)


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def object_no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key {key}")
        result[key] = value
    return result


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=object_no_duplicates)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def jpeg_info(data: bytes) -> tuple[tuple[int, int], bytes]:
    """Bounded pre-scan structural check, not a JPEG decoder."""
    require(data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9", "JPEG boundaries")
    pos = 2
    size = None
    profiles = {}
    profile_parts = None
    seen_scan = False
    while pos < len(data) - 2:
        require(data[pos] == 255, "JPEG marker")
        while pos < len(data) and data[pos] == 255:
            pos += 1
        require(pos + 3 <= len(data), "truncated JPEG")
        marker = data[pos]
        pos += 1
        length = struct.unpack_from(">H", data, pos)[0]
        require(length >= 2 and pos + length <= len(data), "JPEG segment length")
        payload = data[pos + 2:pos + length]
        pos += length
        if marker == 0xDA:
            seen_scan = True
            break
        if marker in (0xC0, 0xC2):
            require(len(payload) >= 6 and payload[0] == 8 and payload[5] == 3,
                    "expected 8-bit three-component JPEG")
            height, width = struct.unpack_from(">HH", payload, 1)
            require(size is None, "duplicate JPEG frame")
            size = (width, height)
        if marker == 0xE2 and payload.startswith(b"ICC_PROFILE\x00"):
            require(len(payload) >= 14, "truncated ICC marker")
            index, count = payload[12:14]
            require(1 <= index <= count and index not in profiles, "bad ICC sequence")
            require(profile_parts in (None, count), "bad ICC count")
            profile_parts = count
            profiles[index] = payload[14:]
    require(seen_scan and size is not None, "missing JPEG frame/scan")
    require(profile_parts is not None and len(profiles) == profile_parts, "missing ICC")
    icc = b"".join(profiles[i] for i in range(1, profile_parts + 1))
    require(len(icc) >= 128 and icc[16:20] == b"RGB " and icc[36:40] == b"acsp",
            "expected RGB ICC")
    return size, icc


def luminance(rgb):
    def linear(c):
        c /= 255
        return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    return sum(k * linear(v) for k, v in zip((.2126, .7152, .0722), rgb))


def verify(pixel_proof: bool):
    catalog = read_json(EDITION / "catalog.json")
    proof = read_json(EDITION / "qualification.json")
    require(catalog["schema"] == "rhoe.artwork-edition.v1" and catalog["editionId"] == EDITION_ID
            and catalog["version"] == "1.0.0" and catalog["status"] == "candidate",
            "edition identity/version/status")
    require(catalog["role"] == "seasonal.header" and
            catalog["distribution"] == "opt-in-repository-assets", "role/distribution")
    require(catalog["calendarMapping"] == {
        "calendar": "gregorian", "granularity": "month",
        "seasonalProfile": "temperate-central-europe", "hemisphere": "north",
        "fallback": "no-artwork", "crossMonthPolicy": "caller-selects-explicit-reference-date"
    }, "calendar mapping")
    presentation = catalog["presentation"]
    require(presentation["aspectRatio"] == [3, 1] and presentation["titleSafeRect"] ==
            {"x": .34, "y": .20, "width": .32, "height": .60}
            and presentation["colorSpace"] == "sRGB" and presentation["alpha"] is False
            and presentation["decorative"] is True and presentation["textEmbedded"] is False
            and presentation["defaultTextColor"] == "#282D25"
            and presentation["fallback"] == "no-artwork", "presentation contract")
    entries = catalog["assets"]
    witnesses = proof["images"]
    require(len(entries) == len(witnesses) == 12, "exactly twelve entries")
    delivery_shas, source_shas, paths = set(), set(), set()
    total = 0
    for month, (entry, witness) in enumerate(zip(entries, witnesses), 1):
        expected = f"images/{month:02d}-{calendar.month_name[month].lower()}.jpg"
        require(entry["month"] == witness["month"] == month and
                entry["id"] == f"{EDITION_ID}.{month:02d}" and
                entry["path"] == expected, f"month {month} identity")
        require(entry["mediaType"] == "image/jpeg" and
                (entry["widthPx"], entry["heightPx"]) == SIZE, f"month {month} format")
        require(all(entry["titles"].get(lang) for lang in ("en", "de")) and entry["description"],
                f"month {month} descriptions")
        for field in ("sha256", "sourceSha256"):
            require(isinstance(entry[field], str) and HEX.fullmatch(entry[field]) is not None,
                    f"month {month} digest syntax")
        path = EDITION / expected
        require(not path.is_symlink() and path.is_file() and path.resolve().parent == (EDITION / "images").resolve(),
                f"month {month} unsafe path")
        data = path.read_bytes()
        require(0 < len(data) <= 1_000_000 and len(data) == entry["byteCount"] == witness["deliveryBytes"],
                f"month {month} byte count/bound")
        require(sha(data) == entry["sha256"], f"month {month} checksum")
        size, icc = jpeg_info(data)
        require(size == SIZE and witness["size"] == list(SIZE) and
                sha(icc) == witness["iccSha256"], f"month {month} JPEG/ICC mismatch")
        if pixel_proof:
            from PIL import Image, ImageCms
            import io
            with Image.open(path) as image:
                image.load()
                require(image.mode == "RGB" and image.size == SIZE, f"month {month} decoder")
                require("srgb" in ImageCms.getProfileDescription(
                    ImageCms.ImageCmsProfile(io.BytesIO(image.info["icc_profile"]))).lower(),
                    f"month {month} sRGB profile")
                w, h = SIZE
                roi = image.crop((int(w*.34), int(h*.20), int(w*.66), int(h*.80)))
                ratio = (min(map(luminance, roi.getdata())) + .05) / (luminance(INK) + .05)
                require(ratio >= 4.5 and abs(round(ratio, 3) - witness["minContrastWith282d25"]) <= .002,
                        f"month {month} pixel witness")
        require(witness["minContrastWith282d25"] >= 4.5, f"month {month} contrast receipt")
        paths.add(expected)
        delivery_shas.add(entry["sha256"])
        source_shas.add(entry["sourceSha256"])
        total += len(data)
    require(len(delivery_shas) == len(source_shas) == 12, "distinct source/delivery content")
    require(paths == {f"images/{p.name}" for p in (EDITION / "images").iterdir()}, "directory inventory")
    require(total == proof["checks"]["totalDeliveryBytes"] and total <= 12_000_000, "pack byte total")
    return {"status": "PASS", "edition": EDITION_ID, "assets": 12,
            "deliveryBytes": total, "pixelProofReplayed": pixel_proof,
            "minimumRecordedContrast": min(w["minContrastWith282d25"] for w in witnesses)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pixel-proof", action="store_true", help="decode with Pillow and replay contrast")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.pixel_proof), indent=2))
    except (OSError, KeyError, TypeError, ValueError, ImportError, struct.error) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
