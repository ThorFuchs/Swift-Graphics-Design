#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay ART-R0/R1/R2/R3/R4/R5 and verify the frozen ART-R6 profile."""
from __future__ import annotations

import argparse
import json
import sys
import verify_artwork_catalog_r5 as r5

r4 = r5.r4

r3 = r4.r3

r2 = r3.r2
r1 = r3.r1
v1 = r3.v1
PROFILES = {
    "twelve-faces-of-fuji": ("central-japan-fuji-kawaguchiko-cycle", set()),
}
SLUG = "twelve-faces-of-fuji"

# One fixed upper-right title rectangle for all twelve months.
TITLE_RECT = r2.rect(.65, .12, .17, .28)
RECT_OVERRIDES = {SLUG: {month: TITLE_RECT for month in range(1, 13)}}
JA_MONTHS = ["一月", "二月", "三月", "四月", "五月", "六月", "七月", "八月", "九月", "十月", "十一月", "十二月"]

def verify_japanese_specimen():
    edition = r1.ASSETS / SLUG / "v1"
    metadata = v1.read_json(edition / "japanese-titles.json")
    expected = {
        "status": "typography-specimen-candidate",
        "locale": "ja-JP", "script": "Jpan",
        "writingMode": "vertical-rl", "direction": "top-to-bottom",
        "textRole": "localized Gregorian reference month",
        "fontSpecimen": "Hiragino Mincho ProN W3 (local system font, not distributed)",
        "foregroundColor": "#282D25", "titleSafeRect": TITLE_RECT,
        "monthTitles": [{"month": i+1, "text": text} for i, text in enumerate(JA_MONTHS)],
        "fallback": "external localized title or no artwork; no baked text or invented glyphs",
        "preview": "japanese-title-preview.jpg",
    }
    v1.require(metadata == expected, "Japanese month specimen metadata")
    preview = edition / metadata["preview"]
    v1.require(preview.is_file() and not preview.is_symlink(), "Japanese specimen file")
    size, icc = v1.jpeg_info(preview.read_bytes())
    ref = v1.read_json(v1.EDITION / "qualification.json")["images"][0]["iccSha256"]
    v1.require(size == (1496, 1712) and v1.sha(icc) == ref, "Japanese specimen JPEG/ICC")

def verify(pixel_proof=False, schema_check=False):
    baseline = r5.verify(pixel_proof, schema_check)
    summaries = list(baseline["editions"])
    delivery, sources = set(), set()
    for slug in ("botanical-watercolor", *r1.PROFILES, *r2.PROFILES, *r3.PROFILES, *r4.PROFILES, *r5.PROFILES):
        catalog = v1.read_json(r1.ASSETS / slug / "v1/catalog.json")
        delivery.update(a["sha256"] for a in catalog["assets"])
        sources.update(a["sourceSha256"] for a in catalog["assets"])
    reference_icc = v1.read_json(v1.EDITION / "qualification.json")["images"][0]["iccSha256"]
    for slug, profile in PROFILES.items():
        summary, new_delivery, new_sources = r1.verify_edition(
            slug, pixel_proof, schema_check, reference_icc,
            profile=profile, rect_overrides=RECT_OVERRIDES[slug])
        v1.require(summary["minimumRecordedContrast"] >= 5.0, "R6 contrast design margin")
        v1.require(delivery.isdisjoint(new_delivery) and sources.isdisjoint(new_sources),
                   "cross-edition duplicate digest")
        delivery |= new_delivery
        sources |= new_sources
        summaries.append(summary)
    v1.require(len(delivery) == len(sources) == 144, "combined unique inventory")
    verify_japanese_specimen()
    return {"status": "PASS", "editions": summaries, "assets": 144,
            "japaneseMonthSpecimenMetadataValidated": True,
            "deliveryBytes": sum(e["deliveryBytes"] for e in summaries),
            "minimumRecordedContrast": min(e["minimumRecordedContrast"] for e in summaries),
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
