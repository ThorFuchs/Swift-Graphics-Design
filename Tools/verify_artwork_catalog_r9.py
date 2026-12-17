#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay ART-R0 through ART-R8 and verify the frozen ART-R9 profile."""
from __future__ import annotations

import argparse
import json
import sys
import verify_artwork_catalog_r8 as r8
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
    "zodiac-starlight": ("northern-temperate-zodiac-evening-sky", set(range(1,13))),
}
# Every monthly artwork uses the standard dark rectangle.
RECT_OVERRIDES = {"zodiac-starlight": {}}

def verify_constellations():
    edition = r1.ASSETS / "zodiac-starlight" / "v1"
    layout = v1.read_json(edition / "constellation-layouts.json")
    catalog = v1.read_json(edition / "catalog.json")
    v1.require(layout["schema"] == "art.zodiac-decoration.v1" and
               layout["pixelSize"] == list(z.SIZE) and layout["titleSafeRect"] == list(z.TITLE_RECT),
               "R9 layout schema/coordinates")
    v1.require(layout["source"]["linesGitBlob"] == "ce64cf3c18b627f4d9749b9076cd4693b777697e" and
               layout["source"]["starsGitBlob"] == "e427a4dfd5e59dabfa6428944064d988eaae30f4" and
               (edition / "LICENSE-d3-celestial.txt").is_file(), "R9 source lock/notice")
    v1.require(len(layout["months"]) == 12, "R9 monthly geometry inventory")
    vertices = context = 0
    background_hashes = set()
    for i, (month, expected, asset) in enumerate(zip(layout["months"], z.MONTHS, catalog["assets"]), 1):
        v1.require(month["month"] == i and
                   (month["iau"], month["name"], month["nameDe"], month["glyph"]) == expected,
                   f"R9 month {i} constellation/glyph mapping")
        v1.require(month["compositeMasterSha256"] == asset["sourceSha256"] and
                   v1.HEX.fullmatch(month["backgroundSha256"]) is not None, "R9 source custody")
        background_hashes.add(month["backgroundSha256"])
        pts = [tuple(v["raDecDegrees"]) for v in month["vertices"]]
        geometry = z.plot_geometry(pts)
        recorded = month["projection"]
        for field in ("centerRaDecDegrees", "offsetPx"):
            v1.require(all(abs(a-b) < 1e-8 for a,b in zip(geometry[field],recorded[field])), "R9 projection replay")
        v1.require(abs(geometry["pixelsPerTangentUnit"]-recorded["pixelsPerTangentUnit"]) < 1e-8,
                   "R9 projection scale")
        v1.require(len(set(pts)) == len(pts) and
                   len(set(v["hip"] for v in month["vertices"])) == len(pts), "R9 unique figure points")
        v1.require(len(month["paths"]) == len(month["sourceLineCoordinates"]), "R9 line inventory")
        for path, raw in zip(month["paths"],month["sourceLineCoordinates"]):
            v1.require(len(path)>=2 and all(type(j) is int and 0<=j<len(pts) for j in path) and
                       [list(pts[j]) for j in path] == raw, "R9 line geometry correspondence")
        hips = set()
        for v in month["vertices"] + month["contextStars"]:
            p = v["raDecDegrees"]; x,y = v["pixel"]
            v1.require(-180 <= p[0] <= 180 and -90 <= p[1] <= 90 and
                       type(v["hip"]) is int and v["hip"] > 0 and v["hip"] not in hips and
                       math.isfinite(v["magnitude"]) and v["magnitude"] <= 6.1, "R9 catalogue star")
            hips.add(v["hip"])
            v1.require(tuple(v["pixel"]) == z.project(p, geometry) and
                       0 <= x < z.SIZE[0] and 0 <= y < z.SIZE[1] and z.title_clear(x,y),
                       "R9 point projection/title clearance")
            if "catalogueRaDecDegrees" in v:
                chord = math.sqrt(sum((a-b)**2 for a,b in zip(z.vector(p),z.vector(v["catalogueRaDecDegrees"]))))
                v1.require(chord < math.radians(.02), "R9 catalogue linkage")
            else:
                v1.require(z.context_alpha(x,y) > 0, "R9 context-star placement")
        vertices += len(pts)
        context += len(month["contextStars"])
    v1.require(len(background_hashes) == 12 and vertices == 147 and context == 648,
               "R9 unique masters and fixed geometry inventory")
    return vertices, context

def verify(pixel_proof=False, schema_check=False):
    baseline = r8.verify(pixel_proof, schema_check)
    summaries = list(baseline["editions"])
    delivery, sources = set(), set()
    for slug in ("botanical-watercolor", *r1.PROFILES, *r2.PROFILES, *r3.PROFILES, *r4.PROFILES, *r5.PROFILES, *r6.PROFILES, *r7.PROFILES, *r8.PROFILES):
        catalog = v1.read_json(r1.ASSETS / slug / "v1/catalog.json")
        delivery.update(a["sha256"] for a in catalog["assets"])
        sources.update(a["sourceSha256"] for a in catalog["assets"])
    reference_icc = v1.read_json(v1.EDITION / "qualification.json")["images"][0]["iccSha256"]
    for slug, profile in PROFILES.items():
        summary, new_delivery, new_sources = r1.verify_edition(
            slug, pixel_proof, schema_check, reference_icc,
            profile=profile, rect_overrides=RECT_OVERRIDES[slug])
        v1.require(summary["minimumRecordedContrast"] >= 5.0, "R9 contrast design margin")
        v1.require(delivery.isdisjoint(new_delivery) and sources.isdisjoint(new_sources),
                   "cross-edition duplicate digest")
        delivery |= new_delivery
        sources |= new_sources
        summaries.append(summary)
    constellation_count, context_count = verify_constellations()
    v1.require(len(delivery) == len(sources) == 180, "combined unique inventory")
    return {"status": "PASS", "editions": summaries, "assets": 180,
            "japaneseMonthSpecimenMetadataValidated": baseline["japaneseMonthSpecimenMetadataValidated"],
            "constellationFiguresValidated": 12, "constellationVertices": constellation_count,
            "catalogueContextStars": context_count,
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
