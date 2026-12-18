#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify frozen ART-R1 profile contracts, plus the unchanged ART-R0 edition."""
from __future__ import annotations

import argparse
import calendar
import io
import json
import math
from pathlib import Path
import sys

import verify_artwork_catalog as v1

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "Assets/SeasonalHeaders"
SIZE = (2172, 724)
PROFILES = {
    "nordic-light": ("northern-europe-landscapes", set()),
    "polar-lights": ("arctic-seasonal-light", {1, 2, 3, 4, 8, 9, 10, 11, 12}),
}
BASE_FIELDS = {"schema", "editionId", "version", "status", "displayName",
               "role", "calendarMapping", "presentation", "distribution", "provenance", "assets"}
ENTRY_FIELDS = {"id", "month", "titles", "description", "path", "widthPx",
                "heightPx", "mediaType", "byteCount", "sha256", "sourceSha256",
                "titleTreatment"}
PRESENTATION = {
    "aspectRatio": [3, 1], "rectCoordinateSystem": "normalized-top-left-y-down",
    "focalPoint": [.5, .5], "preferredFit": "contain", "decorative": True,
    "textEmbedded": False, "colorSpace": "sRGB", "alpha": False,
    "titleTreatmentPolicy": "per-asset", "fallback": "no-artwork",
}

def title_contract(treatment, dark: bool, expected_rect=None):
    """Validate presentation and return normalized safe rectangle and encoded ink."""
    v1.require(isinstance(treatment, dict) and set(treatment) ==
               {"artworkTone", "foregroundColor", "titleSafeRect"}, "title treatment fields")
    expected_tone = "dark" if dark else "light"
    ink = "#F8FAFC" if dark else "#282D25"
    v1.require(treatment["artworkTone"] == expected_tone and
               treatment["foregroundColor"] == ink, "frozen title treatment")
    r = treatment["titleSafeRect"]
    v1.require(isinstance(r, dict) and set(r) == {"x", "y", "width", "height"},
               "rectangle fields")
    v1.require(all(type(a) in (int, float) and math.isfinite(a) for a in r.values()),
               "finite rectangle")
    x, y, w, h = (r[k] for k in ("x", "y", "width", "height"))
    v1.require(0 <= x < 1 and 0 <= y < 1 and 0 < w <= 1 and 0 < h <= 1
               and x + w <= 1 and y + h <= 1, "out-of-bounds rectangle")
    if expected_rect is None:
        expected_rect = {"x": .34, "y": .20, "width": .32, "height": .50 if dark else .60}
    v1.require(r == expected_rect,
               "frozen profile rectangle")
    return r, ink


def verify_edition(slug, pixel_proof, schema_check, reference_icc, *, profile=None, rect_overrides=None):
    season, dark_months = PROFILES[slug] if profile is None else profile
    rect_overrides = {} if rect_overrides is None else rect_overrides
    edition = ASSETS / slug / "v1"
    catalog = v1.read_json(edition / "catalog.json")
    proof = v1.read_json(edition / "qualification.json")
    identifier = "art.seasonal-header." + slug
    v1.require(set(catalog) == BASE_FIELDS and catalog["schema"] == "rhoe.artwork-edition.v2"
               and catalog["editionId"] == identifier and catalog["version"] == "1.0.0"
               and catalog["status"] == "candidate" and catalog["role"] == "seasonal.header"
               and catalog["distribution"] == "opt-in-repository-assets", "edition identity/version")
    v1.require(catalog["calendarMapping"] == {
        "calendar": "gregorian", "granularity": "month", "seasonalProfile": season,
        "hemisphere": "north", "fallback": "no-artwork",
        "crossMonthPolicy": "caller-selects-explicit-reference-date"
    }, "calendar mapping")
    v1.require(catalog["presentation"] == PRESENTATION, "edition presentation")
    v1.require(catalog["provenance"]["sourceMastersDistributed"] is False
               and catalog["provenance"]["promptRecord"] == "prompts.md"
               and catalog["provenance"]["licenseReview"] == "repository-maintainer-review-required-before-release"
               and (edition / "prompts.md").is_file(), "provenance policy")
    if schema_check:
        import jsonschema
        schema = v1.read_json(ROOT / "Design/artwork-edition.v2.schema.json")
        jsonschema.Draft202012Validator.check_schema(schema)
        jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(catalog)
    entries = catalog["assets"]
    witnesses = proof["images"]
    v1.require(len(entries) == len(witnesses) == 12, "exact inventory")
    v1.require(proof["status"] == "candidate" and proof["checks"]["titleSafeRegionMinContrastThreshold"] == 4.5,
               "candidate/contrast threshold")
    actual_paths, delivery, sources = set(), set(), set()
    total = 0
    for month, (a, q) in enumerate(zip(entries, witnesses), 1):
        expected = f"images/{month:02d}-{calendar.month_name[month].lower()}.jpg"
        v1.require(set(a) == ENTRY_FIELDS and a["month"] == q["month"] == month
                   and a["id"] == f"{identifier}.{month:02d}" and a["path"] == expected,
                   f"month {month} identity")
        v1.require(set(a["titles"]) == {"en", "de"} and all(a["titles"].values()) and a["description"],
                   f"month {month} description")
        v1.require(a["mediaType"] == "image/jpeg" and (a["widthPx"], a["heightPx"]) == SIZE,
                   f"month {month} format")
        rect, ink = title_contract(a["titleTreatment"], month in dark_months, rect_overrides.get(month))
        v1.require(q["titleSafeRect"] == rect and q["foregroundColor"] == ink and
                   math.isfinite(q["minContrast"]) and q["minContrast"] >= 4.5, "invalid pixel witness")
        for field in ("sha256", "sourceSha256"):
            v1.require(isinstance(a[field], str) and v1.HEX.fullmatch(a[field]) is not None, "digest syntax")
        path = edition / expected
        v1.require(path.is_file() and not path.is_symlink() and path.resolve().parent ==
                   (edition / "images").resolve(), "unsafe path")
        data = path.read_bytes()
        v1.require(0 < len(data) <= 1_000_000 and len(data) == a["byteCount"] == q["deliveryBytes"]
                   and v1.sha(data) == a["sha256"], "delivery integrity")
        size, icc = v1.jpeg_info(data)
        v1.require(size == SIZE and q["size"] == list(SIZE) and
                   v1.sha(icc) == q["iccSha256"] == reference_icc, "JPEG/ICC mismatch")
        if pixel_proof:
            from PIL import Image, ImageCms
            with Image.open(path) as image:
                image.load()
                v1.require(image.mode == q["mode"] == "RGB" and image.size == SIZE, "JPEG decoder")
                v1.require("srgb" in ImageCms.getProfileDescription(
                    ImageCms.ImageCmsProfile(io.BytesIO(image.info["icc_profile"]))).lower(), "sRGB profile")
                w, h = SIZE
                roi = image.crop((math.floor(w*rect["x"]), math.floor(h*rect["y"]),
                                  math.ceil(w*(rect["x"]+rect["width"])), math.ceil(h*(rect["y"]+rect["height"]))))
                fg = v1.luminance(tuple(bytes.fromhex(ink[1:])))
                lowest = min((max(l, fg) + .05) / (min(l, fg) + .05)
                             for l in map(v1.luminance, roi.getdata()))
                v1.require(lowest >= 4.5 and abs(round(lowest, 3) - q["minContrast"]) <= .002,
                           f"month {month} pixel witness replay")
        actual_paths.add(expected)
        delivery.add(a["sha256"])
        sources.add(a["sourceSha256"])
        total += len(data)
    v1.require(actual_paths == {f"images/{p.name}" for p in (edition / "images").iterdir()},
               "directory inventory")
    minimum = min(q["minContrast"] for q in witnesses)
    v1.require(len(delivery) == len(sources) == 12 and total == proof["checks"]["totalDeliveryBytes"]
               and minimum == proof["checks"]["minimumRecordedContrast"], "inventory/contrast summary")
    return {"edition": identifier, "assets": 12, "deliveryBytes": total,
            "minimumRecordedContrast": minimum, "lightAssets": 12-len(dark_months),
            "darkAssets": len(dark_months)}, delivery, sources


def verify(pixel_proof=False, schema_check=False):
    first = v1.verify(pixel_proof)
    old = v1.read_json(v1.EDITION / "catalog.json")
    receipt = v1.read_json(v1.EDITION / "qualification.json")
    delivery = {a["sha256"] for a in old["assets"]}
    sources = {a["sourceSha256"] for a in old["assets"]}
    if schema_check:
        import jsonschema
        schema = v1.read_json(ROOT / "Design/artwork-edition.schema.json")
        jsonschema.Draft202012Validator.check_schema(schema)
        jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(old)
    editions = [first]
    for slug in PROFILES:
        summary, new_delivery, new_sources = verify_edition(
            slug, pixel_proof, schema_check, receipt["images"][0]["iccSha256"])
        v1.require(delivery.isdisjoint(new_delivery) and sources.isdisjoint(new_sources),
                   "cross-edition duplicate digest")
        delivery |= new_delivery
        sources |= new_sources
        editions.append(summary)
    v1.require(len(delivery) == len(sources) == 36, "combined unique inventory")
    return {"status": "PASS", "editions": editions, "assets": 36,
            "deliveryBytes": sum(e["deliveryBytes"] for e in editions),
            "minimumRecordedContrast": min(e["minimumRecordedContrast"] for e in editions),
            "pixelProofReplayed": pixel_proof, "schemaValidated": schema_check}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pixel-proof", action="store_true")
    parser.add_argument("--schema", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.pixel_proof, args.schema), indent=2))
    except Exception as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
