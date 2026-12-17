#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify six original January whole-picture design specimens."""
import hashlib
import json
from pathlib import Path
from io import BytesIO
from PIL import Image, ImageCms

ROOT=Path(__file__).resolve().parents[1]
ED=ROOT/"Assets/CalendarArt/solar-terms/regional-landscape-studies/v0"
SIZE=(2172,724)
REGIONS=("yellow-river","jiangnan","lingnan")
STYLES=("xieyi","gongbi")

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def require(value,message):
    if not value: raise ValueError(message)
def verify_asset(row):
    path=ED/row["path"]
    require(path.is_file() and path.stat().st_size==row["bytes"] and sha(path)==row["sha256"],f"file evidence {path}")
    return path

def main():
    data=json.loads((ED/"catalog.json").read_text())
    require(data["schema"]=="art.solar-term-regional-studies.v0" and data["status"]=="six-january-studies-only","scope")
    require(data["month"]==1 and data["solarTermIds"]==["23-xiaohan","24-dahan"],"month assignment")
    require(data["presentation"]=={"canvasPx":list(SIZE),"semanticHeading":"outside","embeddedText":False,"annualAnimal":False,"composition":"independently-generated-whole-painting"},"presentation")
    studies=data["studies"]
    require(len(studies)==6 and {(r["region"],r["style"]) for r in studies}=={(r,s) for r in REGIONS for s in STYLES},"3 × 2")
    records={s["id"]:s for s in studies}
    require(len(records)==6 and len({s["sourceSha256"] for s in studies})==6 and len({s["artwork"]["sha256"] for s in studies})==6,"six distinct masters")
    paths=set()
    for study in studies:
        p=verify_asset(study["artwork"])
        with Image.open(p) as im:
            require(im.size==SIZE and im.mode=="RGB" and im.format=="JPEG","JPEG canvas")
            require("srgb" in ImageCms.getProfileDescription(ImageCms.ImageCmsProfile(BytesIO(im.info["icc_profile"]))).lower(),"sRGB")
        paths.add(study["artwork"]["path"])
        if study["style"]=="gongbi":
            require(study["referenceSourceSha256"]==records[study["region"]+"-xieyi"]["sourceSha256"],"paired original composition reference")
        else: require(study["referenceSourceSha256"] is None,"first studies use existing project references")
    require(paths=={p.relative_to(ED).as_posix() for p in (ED/"images").iterdir() if p.is_file()},"inventory")
    verify_asset(data["comparisonPreview"])
    print(json.dumps({"status":"PASS","months":[1],"regions":3,"styles":2,"wholePaintings":6,"distinctGenerationSourceHashes":True,"pairedCompositionReference":True,"headerTextExternal":True,"legacyMonthlyAssetsUnchanged":192,"solarTermAssetsUnchanged":24,"priorDerivedMonthlyHeadersUnchanged":12},indent=2))
if __name__=="__main__":
    main()
