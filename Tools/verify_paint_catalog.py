#!/usr/bin/env python3
"""Verify trusted GD-R1 resource metadata and bounded operands, not rendering."""
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "Sources/GraphicsDesign/Resources"
def load(path):
    return json.loads(path.read_text(encoding="utf-8"))
def require(ok, message):
    if not ok:
        raise ValueError(message)
def finite(values):
    return all(type(x) in (float, int) and math.isfinite(x) for x in values)
def unit(values):
    return finite(values) and all(0 <= x <= 1 for x in values)
def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0])

lock = load(ROOT / "Design/PaintSources.lock.json")["originalCatalog"]
raw = (ROOT / lock["localPath"]).read_bytes()
require(hashlib.sha256(raw).hexdigest() == lock["sha256"], "source SHA256 mismatch")
require(hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == lock["gitBlob"], "source Git blob mismatch")
tiles = json.loads(raw)
index = load(RES / "tile-index.json")
patterns = tiles["patterns"]
require(len(patterns) == len(index["entries"]) == lock["entryCount"] == 58, "tile count")
require(tiles["channels"] == index["channels"] == ["background","primary","secondary","tertiary"], "channels")
ids, keys, families = set(), set(), set()
for i, (p, entry) in enumerate(zip(patterns,index["entries"]),1):
    require(p["id"] == entry["id"] == f"TIL-{i:04d}" and p["key"] == entry["key"] and p["family"] == entry["family"], "index mismatch")
    require(p["id"] not in ids and p["key"] not in keys, "duplicate tile")
    ids.add(p["id"]); keys.add(p["key"]); families.add(p["family"])
    require(len(p["operations"]) in range(1,65), "operation count")
    require(len(p["previewCellPoints"]) == 2 and finite(p["previewCellPoints"]) and min(p["previewCellPoints"]) > 0, "cell size")
    for op in p["operations"]:
        d = op["data"]; k = op["kind"]
        require(type(op["channel"]) is int and 0 <= op["channel"] < 4 and finite(d), "channel/number")
        if k == "rect":
            require(len(d)==4 and min(d[2:])>0, "rect")
            bounds=[d[0],d[1],d[0]+d[2],d[1]+d[3]]
        elif k == "circle":
            require(len(d)==3 and d[2]>0, "circle")
            bounds=[d[0]-d[2],d[1]-d[2],d[0]+d[2],d[1]+d[2]]
        else:
            require(k=="polygon" and 6<=len(d)<=512 and len(d)%2==0, "polygon")
            bounds=d
        require(all(-1-1e-9<=x<=2+1e-9 for x in bounds),"tile operation envelope")
require(len(families)==14,"family count")
require(len(set(index["accessibilityCandidateIDs"]))==8 and set(index["accessibilityCandidateIDs"])<=ids, "accessibility pilot references")

foundation=load(RES/"foundation.tokens.json")
def color(ref):
    obj=foundation
    for part in ref.split("."):
        obj=obj[part]
    require(obj["$type"]=="color","color type")
    val=obj["$value"]
    return color(val[1:-1]) if isinstance(val,str) else val

def valid_color(c):
    return c["colorSpace"]=="srgb" and len(c["components"])==3 and unit(c["components"]+[c.get("alpha",1)])

grad=load(RES/"gradients.tokens.json")["gradient"]
preset=load(RES/"paint-presets.json")
require(len(grad)==len(preset["gradientPresets"])==12,"gradient count")
for name,t in grad.items():
    require(t["$type"]=="gradient","DTCG gradient type")
    stops=t["$value"]; positions=[s["position"] for s in stops]
    require(len(stops)>=2 and unit(positions) and positions==sorted(positions) and positions[0]==0 and positions[-1]==1,"gradient stops")
    require(all(valid_color(s["color"]) for s in stops),"gradient color")
    p=preset["gradientPresets"][name]
    require(p["stops"]=="gradient."+name and p["usage"]=="decorative" and p["interpolation"]=="srgb-premultiplied" and p["spread"]=="pad","gradient binding")
    g=p["geometry"]
    if p["kind"]=="linear":
        require(len(g["start"])==len(g["end"])==2 and unit(g["start"]+g["end"]) and g["start"]!=g["end"],"linear")
    elif p["kind"]=="radial":
        require(len(g["center"])==2 and unit(g["center"]) and 0<=g["startRadius"]<g["endRadius"]<=1,"radial")
    else:
        require(p["kind"]=="angular" and len(g["center"])==2 and unit(g["center"]) and g["endDegrees"]-g["startDegrees"]==360 and stops[0]["color"]==stops[-1]["color"],"angular")
require(len(preset["meshPresets"])==4,"mesh count")
for name,m in preset["meshPresets"].items():
    w,h=m["width"],m["height"]; pts=m["points"]
    require(w==h==3 and len(pts)==len(m["colors"])==w*h,"mesh dimensions")
    require(all(len(p)==2 and unit(p) for p in pts),"mesh coordinates")
    require(all(p==[i%3/2,i//3/2] for i,p in enumerate(pts) if i!=4),"mesh boundary")
    require(all(valid_color(color(ref)) for ref in m["colors"]+[m["background"]]),"mesh color")
    for i in [0,1,3,4]:
        cell=[pts[i],pts[i+1],pts[i+4],pts[i+3]]
        require(all(cross(cell[k],cell[(k+1)%4],cell[(k+2)%4])>0 for k in range(4)),"mesh inverted polygon")
    if "generation" in m:
        g=m["generation"]; state=g["seed"]
        require(g["algorithm"]=="xorshift32-v1" and g["materialized"] and type(state) is int and 0<state<2**32,"seed")
        def draw():
            global state
            state ^= (state<<13)&0xffffffff
            state ^= state>>17
            state ^= (state<<5)&0xffffffff
            return state/2**32
        center=[round(.5+(draw()-.5)*2*g["centerJitter"],9) for _ in range(2)]
        refs=[g["palette"][int(draw()*len(g["palette"]))] for _ in range(9)]
        require(pts[4]==center and m["colors"]==refs,"seeded materialization")
styles=preset["drawingStyles"]
require(set(styles)=={"precise","sketch-light","sketch-notebook"} and styles["precise"]=={"kind":"precise"},"drawing styles")
for name,s in styles.items():
    if name=="precise": continue
    require(s["kind"]=="sketch" and s["preserveVertices"] is True and type(s["seed"]) is int and 0<s["seed"]<2**31 and 1<=s["passes"]<=4 and unit([s["roughness"],s["bowing"]]) and 0<=s["spreadPx"]<=4 and s["fillStyle"] in ("solid","hachure"),"sketch preset")
print(json.dumps({"status":"PASS_RESOURCE_METADATA_ONLY","tile_bytes":len(raw),"tiles":len(ids),"families":len(families),"gradient_presets":len(grad),"mesh_presets":len(preset["meshPresets"]),"drawing_styles":len(styles),"runtime_admission":False},sort_keys=True))
