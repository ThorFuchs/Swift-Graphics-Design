#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Build/check the FEST-R0 commission. Does not resolve calendar dates or generate art."""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import date, timedelta
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BRIEF = ROOT / "Production/FEST-R0"
R2 = "Assets/CalendarArt/solar-terms/regional-landscape-studies/v0"
R1 = "Assets/CalendarArt/solar-terms/yellow-river/v1"
OUTPUT = "Assets/CalendarArt/festivals/v1"
PILOT = ("lantern", "qingming", "duanwu")
STYLES = {
    "xieyi": (
        "Xiěyì-inspired expressive Chinese brushwork. Show economical "
        "variable brush pressure, delicate watery washes and recognizable "
        "shapes in few well-placed strokes."
    ),
    "gongbi": (
        "Gōngbǐ-inspired precise Chinese brushwork. Show sensitive fine "
        "contours, well-observed structure and gentle layers of translucent "
        "pigment. Use the accepted Xiěyì full picture as a second reference "
        "for subject, camera, scale and palette. Repaint the entire scene."
    ),
}
ART = (
    "One complete original ultra-wide 3:1 Chinese painting-inspired "
    "festival banner, pictured on fine warm ivory fiber paper. Keep a "
    "coherent atmospheric composition, restrained pigment and depth. "
    "Let the main motif guide the whole picture. Use a single fully painted "
    "setting and keep the open middle light and calm. Use the attached "
    "January sample only for paper, brushwork, gentle atmosphere and "
    "technique. Follow the setting in this prompt. Present a reusable "
    "text-free painting with the composition flowing edge to edge, "
    "containing no type, script, seals, watermark, framing, date, "
    "zodiac animal or pasted pieces."
)


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_tsv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def validate_calendar(festivals, occurrences, years):
    start, end = years
    require((start, end) == (2027, 2076), "calendar snapshot interval")
    year_months = [(year, month) for year in range(start, end + 1) for month in range(1, 13)]
    allowed_urls = {
        year: (f"https://www.hko.gov.hk/en/gts/time/calendar/text/files/T{year}e.txt"
               if year in {2028, 2048, 2051}
               else f"https://www.hko.gov.hk/en/gts/time/calendar/pdf/files/{year}e.pdf")
        for year in range(start, end + 1)
    }
    by_month = defaultdict(set)
    dates = defaultdict(set)
    counts = defaultdict(Counter)
    for row in occurrences:
        day = date.fromisoformat(row["date"])
        key = row["festivalId"]
        require(key in festivals and start <= day.year <= end, "unknown festival or year")
        require(row["hkoSource"] == allowed_urls[day.year], "incorrect source for occurrence")
        require(day not in dates[key], "duplicate festival occurrence")
        dates[key].add(day)
        counts[key][day.month] += 1
        by_month[day.year, day.month].add(key)
    require(len(occurrences) == 750, "occurrence count")
    for key, entry in festivals.items():
        require(len(dates[key]) == 50, f"coverage count for {key}")
        require([counts[key][month] for month in range(1, 13)] ==
                entry["observedGregorianMonthCounts"], f"month counts for {key}")
    require(dates["chuxi"] == {d - timedelta(days=1) for d in dates["newyear"]}, "New Year eve rules")
    require(date(2028, 5, 28) in dates["duanwu"] and date(2028, 6, 27) not in dates["duanwu"],
            "2028 leap-month regression")
    require(date(2044, 7, 31) in dates["qixi"], "rare month regression")
    require({d.month for d in dates["laba"]} == {1, 12}, "Laba can cross New Year")
    groups = {level: {key for key, entry in festivals.items() if entry["catalogTier"] <= level}
              for level in (9, 12, 15)}
    require({n: len(ids) for n, ids in groups.items()} == {9: 9, 12: 12, 15: 15}, "catalog sizes")
    gaps = {n: [ym for ym in year_months if not by_month[ym] & ids] for n, ids in groups.items()}
    require({n: len(g) for n, g in gaps.items()} == {9: 184, 12: 164, 15: 33}, "coverage totals")
    require([ym for ym in year_months if not by_month[ym] & (groups[9] | {"newyear", "zhongyuan"})]
            == gaps[12], "11-motif coverage")
    required_reserves = dict(sorted(Counter(month for _, month in gaps[15]).items()))
    require(required_reserves == {3: 13, 5: 2, 6: 4, 7: 3, 9: 2, 11: 9}, "seasonal reserve distribution")
    return {"gregorianMonthSlots": len(year_months), "eventOccurrences": len(occurrences),
            "uncoveredSlotsByCatalogSize": {str(n): len(g) for n, g in gaps.items()},
            "reservesByMonthWithAllCandidates": required_reserves}


def build():
    data = load_json(BRIEF / "festivals.json")
    festivals = {entry["id"]: entry for entry in data["festivals"]}
    rows = load_tsv(BRIEF / "motifs.tsv")
    motifs = {row["id"]: row for row in rows}
    require(len(festivals) == len(data["festivals"]) == len(rows) == 15 and
            set(festivals) == set(motifs), "one complete brief per festival")
    for ident, entry in festivals.items():
        require(entry["names"]["zh-Hans"] == motifs[ident]["zhHans"], f"Simplified name: {ident}")
        require(all(value.strip() for value in motifs[ident].values()), f"empty motif field: {ident}")

    terms = {term["id"] for term in load_json(ROOT / R1 / "catalog.json")["terms"]}
    require({f["recurrence"]["termId"] for f in festivals.values()
             if f["recurrence"]["type"] == "solar-term-civil-date"} <= terms, "known solar-term IDs")
    coverage = validate_calendar(festivals, load_tsv(BRIEF / "occurrences-2027-2076.tsv"), data["years"])

    references = {}
    studies = load_json(ROOT / R2 / "catalog.json")["studies"]
    for style in STYLES:
        anchor, = [s for s in studies if s["id"] == "jiangnan-" + style]
        spec = anchor["artwork"]
        path = f"{R2}/{spec['path']}"
        require(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == spec["sha256"],
                f"reference drift: {path}")
        references[style] = {"role": "technique-only", "path": path, "sha256": spec["sha256"]}

    queue = list(PILOT) + [key for key in festivals if key not in PILOT]
    jobs = []
    for key in queue:
        row = motifs[key]
        for style, description in STYLES.items():
            ref = [references[style]]
            dependencies = []
            if style == "gongbi":
                dependencies = [f"festivals.xieyi.{key}"]
                ref.append({"role": "accepted-same-motif-composition",
                            "path": f"{OUTPUT}/xieyi/{key}.jpg",
                            "sha256Source": "record from accepted Xiěyì delivery bytes"})
            jobs.append({
                "id": f"festivals.{style}.{key}",
                "editionId": f"festivals.{style}",
                "festivalId": key,
                "style": style,
                "wave": "pilot" if key in PILOT else "complete",
                "action": "generate-whole-image",
                "outputPath": f"{OUTPUT}/{style}/{key}.jpg",
                "references": ref,
                "dependsOn": dependencies,
                "prompt": "\n".join((
                    ART, description,
                    f"Main subject: {row['primary']}.",
                    f"Supporting visual: {row['element']}.",
                    f"Setting: {row['landscape']}.",
                    f"Palette: {row['palette']}.",
                    row["editorial_review"],
                )),
            })
    require(len(jobs) == len({j["id"] for j in jobs}) == len({j["outputPath"] for j in jobs}) == 30,
            "unique 15 by 2 work order")
    return {"schema": "art.festival-banner-production-plan.v1", "status": "planned-not-generated",
            "expectedDeliverables": 30, "canvasPx": [2172, 724],
            "calendarValidation": coverage, "jobs": jobs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare deterministic plan with committed JSON")
    args = parser.parse_args()
    output = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    target = BRIEF / "jobs.json"
    if args.check:
        require(target.read_text(encoding="utf-8") == output, "work order drift")
    else:
        target.write_text(output, encoding="utf-8")
    print("PASS: 15 festival motifs × 2 styles, 30 jobs, 750 occurrences, 600 month slots, six reserve months.")


if __name__ == "__main__":
    main()
