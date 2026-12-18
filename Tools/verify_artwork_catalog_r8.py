#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay ART-R0 through ART-R7 and verify the frozen ART-R8 profile."""
from __future__ import annotations

import argparse
import json
import sys
import verify_artwork_catalog_r7 as r7

r6 = r7.r6

r5 = r6.r5
r4 = r5.r4

r3 = r4.r3

r2 = r3.r2
r1 = r3.r1
v1 = r3.v1
PROFILES = {
    "gentle-wildlife": ("central-europe-native-wildlife-vignettes", set()),
}
# Every monthly artwork uses the standard light rectangle.
RECT_OVERRIDES = {"gentle-wildlife": {}}

def verify(pixel_proof=False, schema_check=False):
    baseline = r7.verify(pixel_proof, schema_check)
    summaries = list(baseline["editions"])
    delivery, sources = set(), set()
    for slug in ("botanical-watercolor", *r1.PROFILES, *r2.PROFILES, *r3.PROFILES, *r4.PROFILES, *r5.PROFILES, *r6.PROFILES, *r7.PROFILES):
        catalog = v1.read_json(r1.ASSETS / slug / "v1/catalog.json")
        delivery.update(a["sha256"] for a in catalog["assets"])
        sources.update(a["sourceSha256"] for a in catalog["assets"])
    reference_icc = v1.read_json(v1.EDITION / "qualification.json")["images"][0]["iccSha256"]
    for slug, profile in PROFILES.items():
        summary, new_delivery, new_sources = r1.verify_edition(
            slug, pixel_proof, schema_check, reference_icc,
            profile=profile, rect_overrides=RECT_OVERRIDES[slug])
        v1.require(summary["minimumRecordedContrast"] >= 5.0, "R8 contrast design margin")
        v1.require(delivery.isdisjoint(new_delivery) and sources.isdisjoint(new_sources),
                   "cross-edition duplicate digest")
        delivery |= new_delivery
        sources |= new_sources
        summaries.append(summary)
    v1.require(len(delivery) == len(sources) == 168, "combined unique inventory")
    return {"status": "PASS", "editions": summaries, "assets": 168,
            "japaneseMonthSpecimenMetadataValidated": baseline["japaneseMonthSpecimenMetadataValidated"],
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
