#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay ART-R0/R1/R2/R3 and verify the two frozen ART-R4 profiles."""
from __future__ import annotations

import argparse
import json
import sys
import verify_artwork_catalog_r3 as r3

r2 = r3.r2
r1 = r3.r1
v1 = r3.v1
PROFILES = {
    "woodland-whispers": ("temperate-european-woodland-motifs", set()),
    "celestial-nocturne": ("north-hemisphere-decorative-celestial-motifs", set(range(1, 13))),
}

# Exact per-artwork rectangles frozen against the decoded delivery JPEG.
RECT_OVERRIDES = {
    "woodland-whispers": {
        1: r2.rect(.34, .30, .32, .40),
        4: r2.rect(.36, .30, .28, .40),
        5: r2.rect(.34, .25, .32, .50),
        7: r2.rect(.34, .30, .32, .40),
        8: r2.rect(.34, .25, .32, .50),
        9: r2.rect(.34, .25, .32, .50),
        10: r2.rect(.36, .30, .28, .40),
        11: r2.rect(.36, .20, .28, .60),
    },
    "celestial-nocturne": {},
}

def verify(pixel_proof=False, schema_check=False):
    baseline = r3.verify(pixel_proof, schema_check)
    summaries = list(baseline["editions"])
    delivery, sources = set(), set()
    for slug in ("botanical-watercolor", *r1.PROFILES, *r2.PROFILES, *r3.PROFILES):
        catalog = v1.read_json(r1.ASSETS / slug / "v1/catalog.json")
        delivery.update(a["sha256"] for a in catalog["assets"])
        sources.update(a["sourceSha256"] for a in catalog["assets"])
    reference_icc = v1.read_json(v1.EDITION / "qualification.json")["images"][0]["iccSha256"]
    for slug, profile in PROFILES.items():
        summary, new_delivery, new_sources = r1.verify_edition(
            slug, pixel_proof, schema_check, reference_icc,
            profile=profile, rect_overrides=RECT_OVERRIDES[slug])
        v1.require(summary["minimumRecordedContrast"] >= 5.0, "R4 contrast design margin")
        v1.require(delivery.isdisjoint(new_delivery) and sources.isdisjoint(new_sources),
                   "cross-edition duplicate digest")
        delivery |= new_delivery
        sources |= new_sources
        summaries.append(summary)
    v1.require(len(delivery) == len(sources) == 108, "combined unique inventory")
    return {"status": "PASS", "editions": summaries, "assets": 108,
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
