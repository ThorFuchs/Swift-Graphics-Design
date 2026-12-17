#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay ART-R0 through ART-R9 and verify the frozen ART-R10 profile."""
from __future__ import annotations

import argparse
import json
import sys
import verify_artwork_catalog_r9 as r9
r8 = r9.r8
import render_zodiac_overlay as z
import math

r7 = r8.r7

r6 = r7.r6

r5 = r6.r5
r4 = r5.r4

r3 = r4.r3

r2 = r3.r2
r1 = r3.r1
v1 = r3.v1
PROFILES = {
    "zodiac-celestial-figures": ("northern-temperate-zodiac-evening-sky-figural", set(range(1,13))),
}
# Every monthly artwork uses the standard dark rectangle.
RECT_OVERRIDES = {"zodiac-celestial-figures": {}}

def verify_figurative_provenance():
    parent = r1.ASSETS / "zodiac-starlight" / "v1"
    edition = r1.ASSETS / "zodiac-celestial-figures" / "v1"
    p = v1.read_json(edition / "figurative-provenance.json")
    cat = v1.read_json(edition / "catalog.json")
    geo = v1.read_json(parent / "constellation-layouts.json")
    v1.require(p["schema"]=="art.zodiac-figural-provenance.v1" and
               p["geometryEditionId"]=="art.seasonal-header.zodiac-starlight" and
               p["geometryPath"]=="../../zodiac-starlight/v1/constellation-layouts.json" and
               p["geometryCommit"]=="5c3891a6e242a4bd0fff2d5d8fdaa0d9284e47d4" and
               p["geometrySha256"]==v1.sha((parent/"constellation-layouts.json").read_bytes()),
               "R10 exact ART-R9 geometry reference")
    v1.require((edition/"LICENSE-d3-celestial.txt").read_bytes()==
               (parent/"LICENSE-d3-celestial.txt").read_bytes(), "R10 data license")
    v1.require(len(p["months"])==len(cat["assets"])==len(geo["months"])==12,
               "R10 source provenance inventory")
    new_grounds=set(); overlays=set(); masters=set()
    for i, (m,a,b) in enumerate(zip(p["months"],cat["assets"],geo["months"]),1):
        v1.require(m["month"]==a["month"]==b["month"]==i and
                   (m["iau"], m["glyph"])==(b["iau"],b["glyph"]) and m["figure"],
                   "R10 month/constellation/glyph mapping")
        v1.require(m["parentWatercolorSha256"]==b["backgroundSha256"] and
                   m["parentChartCompositeSha256"]==b["compositeMasterSha256"] and
                   m["compositeMasterSha256"]==a["sourceSha256"] and
                   m["overlayTitleZoneAlphaClear"] is True,
                   "R10 parent/source custody")
        for field in ("figurativeWatercolorSha256","radiantOverlaySha256","compositeMasterSha256"):
            v1.require(v1.HEX.fullmatch(m[field]) is not None, "R10 source/overlay digest")
        v1.require(m["figurativeWatercolorSha256"]!=m["parentWatercolorSha256"] and
                   m["compositeMasterSha256"]!=m["parentChartCompositeSha256"],
                   "R10 distinct figurative variant")
        new_grounds.add(m["figurativeWatercolorSha256"]); overlays.add(m["radiantOverlaySha256"]); masters.add(m["compositeMasterSha256"])
    v1.require(len(new_grounds)==len(overlays)==len(masters)==12, "R10 distinct source inventory")

def verify(pixel_proof=False, schema_check=False):
    baseline = r9.verify(pixel_proof, schema_check)
    summaries = list(baseline["editions"])
    delivery, sources = set(), set()
    for slug in ("botanical-watercolor", *r1.PROFILES, *r2.PROFILES, *r3.PROFILES, *r4.PROFILES, *r5.PROFILES, *r6.PROFILES, *r7.PROFILES, *r8.PROFILES, *r9.PROFILES):
        catalog = v1.read_json(r1.ASSETS / slug / "v1/catalog.json")
        delivery.update(a["sha256"] for a in catalog["assets"])
        sources.update(a["sourceSha256"] for a in catalog["assets"])
    reference_icc = v1.read_json(v1.EDITION / "qualification.json")["images"][0]["iccSha256"]
    for slug, profile in PROFILES.items():
        summary, new_delivery, new_sources = r1.verify_edition(
            slug, pixel_proof, schema_check, reference_icc,
            profile=profile, rect_overrides=RECT_OVERRIDES[slug])
        v1.require(summary["minimumRecordedContrast"] >= 5.0, "R10 contrast design margin")
        v1.require(delivery.isdisjoint(new_delivery) and sources.isdisjoint(new_sources),
                   "cross-edition duplicate digest")
        delivery |= new_delivery
        sources |= new_sources
        summaries.append(summary)
    verify_figurative_provenance()
    v1.require(len(delivery) == len(sources) == 192, "combined unique inventory")
    return {"status": "PASS", "editions": summaries, "assets": 192,
            "japaneseMonthSpecimenMetadataValidated": baseline["japaneseMonthSpecimenMetadataValidated"],
            "constellationFiguresValidated": baseline["constellationFiguresValidated"],
            "constellationVertices": baseline["constellationVertices"],
            "catalogueContextStars": baseline["catalogueContextStars"],
            "figuralGeometryReferenceValidated": 12,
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
