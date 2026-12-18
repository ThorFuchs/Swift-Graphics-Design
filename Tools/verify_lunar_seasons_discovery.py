#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify discovery layout and asset evidence, not calendar conversion."""
import datetime
import hashlib
import json
import math
from pathlib import Path
from PIL import Image, ImageCms
import verify_artwork_catalog as v1

ROOT=Path(__file__).resolve().parents[1]
ED=ROOT/"Assets/CalendarArt/lunar-seasons/discovery-v0"
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def require(value, message):
    if not value:
        raise ValueError(message)
def read(path): return json.loads(path.read_text())
def main():
    data=read(ED/"provenance.json")
    coverage=read(ED/"year-coverage.json")
    require(data["status"]=="discovery-not-qualified-catalog", "discovery only")
    animal=ED/data["animal"]["path"]
    require(sha(animal)==data["animal"]["sha256"]==data["animal"]["sourceSha256"], "annual animal bytes")
    with Image.open(animal) as im:
        require(im.mode=="RGBA" and im.getchannel("A").getextrema()==(0,255) and list(im.size)==data["animal"]["size"],"transparent annual art")
    require(len(data["specimens"])==3, "three studies")
    bgsha=set(); compsha=set()
    a,b,c,d=data["layout"]["titleSafeRect"]; fg=v1.luminance((40,45,37))
    for k, s in enumerate(data["specimens"]):
        require(s["animalSha256"]==sha(animal) and s["lunarMonth"]==[1,5,8][k], "same annual source / example month")
        for field in ("background","specimen"):
            row=s[field]; path=ED/row["path"]
            require(sha(path)==row["sha256"],"asset digest")
            with Image.open(path) as im:
                require(im.size==(2172,724) and im.mode=="RGB" and im.info.get("icc_profile"), "JPEG format and ICC")
                if field=="specimen":
                    crop=im.crop((math.floor(a*im.width),math.floor(b*im.height),math.ceil((a+c)*im.width),math.ceil((b+d)*im.height)))
                    contrast=min((max(l,fg)+.05)/(min(l,fg)+.05) for l in map(v1.luminance,crop.getdata()))
                    require(contrast>=5 and round(contrast,3)==row["minimumTitleContrast"], "title contrast")
        bgsha.add(s["background"]["sha256"]); compsha.add(s["specimen"]["sha256"])
    require(len(bgsha)==len(compsha)==3 and sha(ED/"preview.jpg")==data["previewSha256"],"unique images and preview")
    years=coverage["years"]
    require(len(years)==7 and [y["gregorianStartYear"] for y in years]==list(range(2025,2032)), "scope")
    require([y["leapMonthNumber"] for y in years]==[6,None,None,5,None,None,3], "leap-month scope")
    for i, y in enumerate(years):
        start=datetime.date.fromisoformat(y["startDate"]); end=datetime.date.fromisoformat(y["endDateExclusive"])
        require((end-start).days==y["calendarDays"], "interval duration")
        require(y["numberOfLunarMonths"]==(13 if y["leapMonthNumber"] else 12), "month count")
        if i:
            require(years[i-1]["endDateExclusive"]==y["startDate"], "contiguous scope")
    require(sum(y["numberOfLunarMonths"] for y in years)==87, "87 month scope including leap months")
    print(json.dumps({"status":"PASS","scope":"discovery-only","specimens":3,"backgrounds":3,"annualAnimalAssets":1,"sameAnnualAnimalDigest":True,"minimumRecordedContrast":min(s["specimen"]["minimumTitleContrast"] for s in data["specimens"]),"proposedYears":7,"proposedLunarMonthInstances":87},indent=2))
if __name__=="__main__":
    main()
