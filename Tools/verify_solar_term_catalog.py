#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Qualify an artwork catalog's integrity and deterministic layout, not dates."""
import hashlib
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageCms
from render_solar_term_artwork import SIZE, BLEND, combine
from io import BytesIO

ROOT=Path(__file__).resolve().parents[1]
ED=ROOT/"Assets/CalendarArt/solar-terms/yellow-river/v1"
TRAD="立春 雨水 驚蟄 春分 清明 穀雨 立夏 小滿 芒種 夏至 小暑 大暑 立秋 處暑 白露 秋分 寒露 霜降 立冬 小雪 大雪 冬至 小寒 大寒".split()
SIMP="立春 雨水 惊蛰 春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪 冬至 小寒 大寒".split()
IDS="lichun yushui jingzhe chunfen qingming guyu lixia xiaoman mangzhong xiazhi xiaoshu dashu liqiu chushu bailu qiufen hanlu shuangjiang lidong xiaoxue daxue dongzhi xiaohan dahan".split()

def require(x,msg):
    if not x: raise ValueError(msg)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def asset(row):
    p=ED/row["path"]
    require(p.is_file() and p.stat().st_size==row["bytes"] and sha(p)==row["sha256"], f"hash: {p}")
    return p
def open_art(row):
    p=asset(row)
    im=Image.open(p)
    require(im.size==SIZE and im.mode=="RGB" and im.format=="JPEG",f"format: {p}")
    require(im.info.get("icc_profile"),f"missing ICC: {p}")
    require("srgb" in ImageCms.getProfileDescription(ImageCms.ImageCmsProfile(BytesIO(im.info["icc_profile"]))).lower(),f"ICC: {p}")
    return im

def main():
    data=json.loads((ED/"catalog.json").read_text())
    require(data["schema"]=="art.solar-term-edition.v1" and data["version"]=="1.0.0","schema")
    require(data["presentation"]=={"canvasPx":list(SIZE),"defaultSemanticHeading":"outside-artwork","defaultArtInscriptions":"off","quietCenterIsTitleSlot":False,"monthZodiacAnimal":False,"blendRangeX":list(BLEND)},"art-first")
    terms=data["terms"]; months=data["gregorianMonths"]
    require(len(terms)==24 and len(months)==12,"inventory")
    require([t["id"] for t in terms]==[f"{i+1:02d}-{n}" for i,n in enumerate(IDS)],"ordered term IDs")
    require([t["longitudeDegrees"] for t in terms]==[(315+i*15)%360 for i in range(24)],"solar longitude")
    require([t["names"]["zh-Hant"] for t in terms]==TRAD and [t["names"]["zh-Hans"] for t in terms]==SIMP,"Chinese labels")
    entries=set(); imgs={}; maxcenter=[]; hashes=set(); sourcehashes=set()
    for i,t in enumerate(terms):
        require(t["season"]==("spring","summer","autumn","winter")[i//6],"seasons")
        with open_art(t["artwork"]) as im:
            a=np.asarray(im).copy()
        imgs[t["id"]]=a
        entries.add(t["artwork"]["path"]); hashes.add(t["artwork"]["sha256"]); sourcehashes.add(t["sourceSha256"])
        c=a[:,round(.40*SIZE[0]):round(.60*SIZE[0]),:]
        # Spatially quiet and light, not a title-safe guarantee.
        maxcenter.append(float(np.mean(np.min(c,axis=2)<170)))
        for lang,row in t["inscriptions"].items():
            require(lang in ("zh-Hant","zh-Hans"),"allowed language")
            p=asset(row); entries.add(row["path"])
            with Image.open(p) as plate:
                require(plate.format=="PNG" and plate.mode=="RGBA" and plate.width<=100 and plate.height<=200,"plate format")
                require(plate.getchannel("A").getextrema()==(0,255),"plate alpha")
            require(row["text"]==t["names"][lang],"plate text identifier")
    require(len(hashes)==len(sourcehashes)==24,"independent artwork source/delivery")
    require(max(maxcenter)<0.02,"middle must be quiet")
    worst_mae=0.0
    for m in months:
        j=(m["month"]-2)%12*2
        a,b=terms[j:j+2]
        require(m["leftTerm"]==a["id"] and m["rightTerm"]==b["id"],"Gregorian term-start ordering")
        require(m["leftSourceSha256"]==a["artwork"]["sha256"] and m["rightSourceSha256"]==b["artwork"]["sha256"],"source identity")
        x,y=imgs[a["id"]],imgs[b["id"]]
        expected=np.asarray(combine(Image.fromarray(x),Image.fromarray(y)))
        l=round(SIZE[0]*.39); r=round(SIZE[0]*.61)
        require(np.array_equal(expected[:,:l],x[:,:l]) and np.array_equal(expected[:,r:],y[:,r:]),"unchanged outer regions before encoding")
        with open_art(m["artwork"]) as im:
            out=np.asarray(im).astype(np.int16)
        mae=float(np.abs(out-expected).mean())
        require(mae<2.5,"deterministic rendered JPEG replay")
        worst_mae=max(worst_mae,mae); entries.add(m["artwork"]["path"]); hashes.add(m["artwork"]["sha256"])
    require([m["month"] for m in months]==list(range(1,13)) and len(hashes)==36,"unique projections")
    actual={p.relative_to(ED).as_posix() for d in ("terms","months","inscriptions") for p in (ED/d).iterdir() if p.is_file()}
    require(actual==entries,"no unmanifested art")
    for row in data["previews"]: asset(row)
    print(json.dumps({"status":"PASS","nativeSolarTerms":24,"derivedGregorianMonths":12,"unchangedOuterRegionsBeforeEncoding":True,"optionalInscriptionFiles":len([p for p in entries if p.startswith("inscriptions/")]),"worstReplayMeanAbsoluteChannelError":round(worst_mae,4),"maxDarkCenterFraction":round(max(maxcenter),6),"semanticHeadingDefault":"outside-artwork","legacyGregorianInventory":192},indent=2))
if __name__=="__main__":
    main()
