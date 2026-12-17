#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Build/check the SOLAR-R3 work order. Never generates or qualifies artwork."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "Production/SOLAR-R3"
ANCHORS = "Assets/CalendarArt/solar-terms/regional-landscape-studies/v0"
TARGET = "Assets/CalendarArt/solar-terms/regional-landscapes/v1"
REGIONS = ("yellow-river", "jiangnan", "lingnan")
STYLES = ("xieyi", "gongbi")
SCENES = {
    "yellow-river": "Same low viewpoint across broad Sanmenxia Yellow River wetland; low layered ochre loess hills, distant sandy bank, broad open river and readable low horizon. No gorge, steep peaks or frozen whole river.",
    "jiangnan": "Same low viewpoint across Hangzhou West Lake towards Gushan low wooded silhouette, slender Bai Causeway line, tiny distant arched bridge subtly right of center, damp layered hills, tranquil lake. No huge pagoda or invented skyline.",
    "lingnan": "Same low viewpoint across Xinghu Star Lake in Zhaoqing, overlapping rounded steep forested limestone crags, recognizable relative contours, open calm reflections, subtropical greenery. No ice, snow, tropical fantasy or gigantic mountains.",
}
STYLE = {
    "xieyi": "Xieyi-inspired expressive economical brushwork: variable ink strokes, soft washed pigments, wet-dry gradation, poetic suggestion, spare well-observed foreground details. Not blurry, messy or cartoonish.",
    "gongbi": "Gongbi-inspired meticulous delicate contour, fine botanical and feather detail, subtle layered translucent pigment, controlled edges and precise nature observation. Repaint partner as a complete picture, not a filter or trace.",
}
GLOBAL = (
    "Original single unified wide 3:1 Chinese painting-inspired calendar artwork on fine warm ivory fiber paper. "
    "Art-first, luminous gentle palette, quiet and airy but painted central landscape; first solar term vignette at outer left, "
    "second at outer right, organically joined through water, air and light. Sparse graceful objects at natural scale; "
    "no conspicuous central object, hard boundaries, blank text panel, separate tiles, glued motifs, fake text, month labels, "
    "numbers, calligraphy, signature, seals, zodiac animal, festival props, logo, frame, photo realism, harsh contrast or triggering fauna. "
    "Keep recognizable viewpoint, landmark silhouettes and relative scale from actual January reference. Only depict the target "
    "month's local seasonal conditions; never copy winter flowers or weather by default. A single whole-painting ImageGen output."
)
def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def require(ok, message):
    if not ok:
        raise ValueError(message)

def build():
    studies = read(f"{ANCHORS}/catalog.json")["studies"]
    refs = {(r["region"], r["style"]): r for r in studies}
    require(set(refs) == {(r,s) for r in REGIONS for s in STYLES} and len(studies)==6, "anchor matrix")
    solar = read("Assets/CalendarArt/solar-terms/yellow-river/v1/catalog.json")
    terms = {t["id"]: t for t in solar["terms"]}
    months = {m["month"]: m for m in solar["gregorianMonths"]}
    require(set(months)==set(range(1,13)), "solar month coverage")
    for m in range(1,13):
        expected = ((23,24) if m==1 else (2*m-3,2*m-2))
        require(tuple(terms[months[m][side]]["termOrdinal"] for side in ("leftTerm","rightTerm")) == expected, f"term pairing month {m}")
    with (P/"seasonal-motifs.tsv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    motifs = {(r["region"],int(r["month"])):r for r in rows}
    require(len(rows)==33 and set(motifs)=={(r,m) for r in REGIONS for m in range(2,13)}, "33 new scene briefs")
    require(all(all(v and v.strip() for v in row.values()) for row in rows), "empty scene field")
    jobs = []
    for m in range(1,13):
        # Three expressive jobs, then three precise paired jobs.
        for s in STYLES:
            for r in REGIONS:
                anchor = refs[r,s]
                path = f"{ANCHORS}/{anchor['artwork']['path']}"
                require(hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==anchor["artwork"]["sha256"], f"anchor drift: {path}")
                target = f"{TARGET}/{r}/{s}/{m:02}.jpg"
                pair = [terms[months[m][side]] for side in ("leftTerm","rightTerm")]
                edition = f"solar-regional.{r}.{s}"
                j = {"id":f"{edition}.{m:02}", "editionId":edition,
                     "region":r,"style":s,"month":m,"leftTerm":pair[0]["id"],"rightTerm":pair[1]["id"],
                     "outputPath":target,
                     "januaryAnchor":{"path":path,"sha256":anchor["artwork"]["sha256"]}}
                if m==1:
                    j.update(action="reuse-byte-exact", status="planned-reuse", sourceSha256=anchor["sourceSha256"],
                             leftMotif=anchor["leftMotifBrief"],rightMotif=anchor["rightMotifBrief"],
                             landscape=anchor["landscapeBrief"],palette=anchor["paletteBrief"],
                             historicalPromptPath=f"{ANCHORS}/prompts.md")
                else:
                    scene = motifs[r,m]
                    j.update(action="generate-whole-image",status="pending",leftMotif=scene["left"],
                             rightMotif=scene["right"],landscape=scene["landscape"],palette=scene["palette"],
                             evidence=scene["evidence"], dependsOn=[])
                    if s=="gongbi":
                        j["dependsOn"]=[f"solar-regional.{r}.xieyi.{m:02}"]
                        j["pairedReferencePath"]=f"{TARGET}/{r}/xieyi/{m:02}.jpg"
                    p = f"{GLOBAL}\n{SCENES[r]}\n"
                    p += f"Gregorian month {m}. Left ({pair[0]['names']['pinyin']}, {pair[0]['names']['en']}): {scene['left']}. "
                    p += f"Right ({pair[1]['names']['pinyin']}, {pair[1]['names']['en']}): {scene['right']}. "
                    p += f"Seasonal landscape and weather: {scene['landscape']}. Palette: {scene['palette']}.\n{STYLE[s]} "
                    p += "Use the supplied matching January artwork as a visual reference for composition and artistic character, changing all seasonal details. "
                    if s=="gongbi":
                        p += "Use the accepted same-month Xieyi painting as a second visual reference for the same view and motifs; use January Gongbi for line and pigment handling. "
                    p += "Do not draw the term names or any script; these are instructions only. Render one seamless full-width painting."
                    j["prompt"]=p
                jobs.append(j)
    require(len(jobs)==72 and len({j['id'] for j in jobs})==72 and len({j['outputPath'] for j in jobs})==72,"job identity")
    require(sum(j['action']=="generate-whole-image" for j in jobs)==66,"new artwork count")
    return {"schema":"art.solar-regional-production-plan.v1","status":"planned-not-generated",
            "expectedDeliverables":72,"newGenerations":66,"reusedJanuary":6,
            "dimensionsPx":[2172,724],"format":"JPEG","colorSpace":"sRGB",
            "jobs":jobs}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare deterministic plan against committed work order")
    args=parser.parse_args()
    output=json.dumps(build(), ensure_ascii=False, indent=2)+"\n"
    target=P/"jobs.json"
    if args.check:
        require(target.read_text(encoding="utf-8")==output, "plan mismatch; regenerate and review intentionally")
    else:
        target.write_text(output,encoding="utf-8")
    print("PASS: plan only; 72 jobs, six pinned January reuses, 66 new independent full-artwork generation jobs")
if __name__=="__main__":
    main()
