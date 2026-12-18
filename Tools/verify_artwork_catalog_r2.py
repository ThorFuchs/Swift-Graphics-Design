#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay ART-R0/R1 and verify the two frozen ART-R2 profiles."""
from __future__ import annotations

import argparse
import json
import sys
import verify_artwork_catalog_r1 as r1

v1 = r1.v1
PROFILES = {
    "japanese-seasons": ("temperate-japan-seasonal-landscapes", set()),
    "alpine-reverie": ("european-alpine-landscapes", set()),
}
def rect(x, y, w, h):
    return {"x": x, "y": y, "width": w, "height": h}

# Deliberately frozen per artwork, based on every decoded delivery pixel.
RECT_OVERRIDES = {
    "japanese-seasons": {
        1: rect(.36, .25, .28, .50),
        4: rect(.34, .30, .32, .40),
        10: rect(.34, .26, .32, .48),
    },
    "alpine-reverie": {
        4: rect(.34, .26, .32, .48),
        8: rect(.34, .26, .32, .48),
        10: rect(.34, .30, .32, .40),
    },
}

def verify(pixel_proof=False, schema_check=False):
    baseline = r1.verify(pixel_proof, schema_check)
    summaries = list(baseline["editions"])
    delivery, sources = set(), set()
    for slug in ("botanical-watercolor", *r1.PROFILES):
        catalog = v1.read_json(r1.ASSETS / slug / "v1/catalog.json")
        delivery.update(a["sha256"] for a in catalog["assets"])
        sources.update(a["sourceSha256"] for a in catalog["assets"])
    reference_icc = v1.read_json(v1.EDITION / "qualification.json")["images"][0]["iccSha256"]
    for slug, profile in PROFILES.items():
        summary, new_delivery, new_sources = r1.verify_edition(
            slug, pixel_proof, schema_check, reference_icc,
            profile=profile, rect_overrides=RECT_OVERRIDES[slug])
        v1.require(delivery.isdisjoint(new_delivery) and sources.isdisjoint(new_sources),
                   "cross-edition duplicate digest")
        delivery |= new_delivery
        sources |= new_sources
        summaries.append(summary)
    v1.require(len(delivery) == len(sources) == 60, "combined unique inventory")
    return {"status": "PASS", "editions": summaries, "assets": 60,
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
