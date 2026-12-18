#!/usr/bin/env python3
"""Fail-closed offline contract and file qualification; not rights/art admission."""
import hashlib
import json
import re
import struct
import zlib
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1] / "Design/Artwork"
R0 = ROOT / "R0"
MONTHS = list(range(1, 13))
MAX_BYTES = 8 * 1024 * 1024
MAX_EDITION_BYTES = 48 * 1024 * 1024
SIGNATURE = b"\x89PNG\r\n\x1a\n"

def require(condition, message):
    if not condition:
        raise ValueError(message)

def read_json(path):
    def pairs(xs):
        result = {}
        for k, v in xs:
            require(k not in result, f"duplicate JSON key {k} in {path}")
            result[k] = v
        return result
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=pairs)

def validator(name):
    schema = read_json(R0 / name)
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())

def digest(data):
    return hashlib.sha256(data).hexdigest()

def validate_png(data, expected_width, expected_height):
    require(len(data) <= MAX_BYTES and data.startswith(SIGNATURE), "PNG signature/size")
    pos = len(SIGNATURE)
    types = []
    compressed = []
    dims = None
    while pos < len(data):
        require(pos + 12 <= len(data), "truncated PNG chunk")
        length, kind = struct.unpack_from(">I4s", data, pos)
        end = pos + 12 + length
        require(end <= len(data), "truncated PNG contents")
        payload = data[pos+8:end-4]
        crc, = struct.unpack_from(">I", data, end-4)
        require(zlib.crc32(kind + payload) == crc, "PNG CRC mismatch")
        require(kind in {b"IHDR", b"sRGB", b"IDAT", b"IEND"}, f"unadmitted PNG chunk {kind}")
        if kind == b"IHDR":
            require(not types and length == 13, "IHDR must be first")
            w,h,depth,color,compress,filter_,interlace = struct.unpack(">IIBBBBB",payload)
            require((w,h)==(expected_width,expected_height), "dimension mismatch")
            require(1800 <= w <= 3840 and 600 <= h <= 1280 and w == 3*h, "profile bounds")
            require((depth,color,compress,filter_,interlace)==(8,2,0,0,0), "expected opaque RGB8 noninterlaced PNG")
            dims = (w,h)
        elif kind == b"sRGB":
            require(types==[b"IHDR"] and length==1 and payload[0] <= 3,"expected explicit sRGB chunk")
        elif kind == b"IDAT":
            require(types and types[-1] in (b"sRGB", b"IDAT"), "IDAT order")
            compressed.append(payload)
        elif kind == b"IEND":
            require(types and types[-1]==b"IDAT" and not payload and end==len(data), "IEND/trailing bytes")
        types.append(kind)
        pos = end
    require(dims and types[-1:]==[b"IEND"] and compressed,"incomplete PNG")
    stride = 3*dims[0]+1
    expected = stride*dims[1]
    decoder=zlib.decompressobj()
    raw=decoder.decompress(b"".join(compressed),expected+1)
    require(len(raw)==expected and decoder.eof and not decoder.unused_data and not decoder.unconsumed_tail, "invalid or oversized raster")
    require(all(raw[i]<=4 for i in range(0,expected,stride)), "invalid PNG filters")

def validate_edition(path, check):
    doc=read_json(path)
    check.validate(doc)
    assets=doc["assets"]
    require([a["month"] for a in assets]==MONTHS, "exact ordered monthly coverage required")
    require(len({a["assetID"] for a in assets})==12,"duplicate asset IDs")
    require(len({a["motifID"] for a in assets})==12,"duplicate motif IDs")
    require(len({a["file"] for a in assets})==12,"duplicate paths")
    require(len({a["sha256"] for a in assets})==12,"duplicate asset bytes")
    require(len({a["source"]["sha256"] for a in assets})==12,"duplicate source bytes")
    expected=set()
    total=0
    for a in assets:
        m=a["month"]
        identity=f'{doc["collectionID"]}@{doc["editionRevision"]}@{m:02d}@{doc["profile"]}@{a["assetRevision"]}'
        require(a["assetID"]==identity and a["file"].startswith(f"masters/{m:02d}-"),"asset identity / slot mismatch")
        file=path.parent / a["file"]
        require(not file.is_symlink() and file.resolve().is_relative_to(path.parent.resolve()),"unsafe asset path")
        require(0<file.stat().st_size<=MAX_BYTES and file.stat().st_size==a["byteCount"],"byte count mismatch")
        data=file.read_bytes()
        require(digest(data)==a["sha256"],"digest mismatch")
        validate_png(data,a["width"],a["height"])
        require(a["source"]["width"]==a["width"] and a["source"]["height"]==a["height"],"native master cannot be resampled")
        total+=len(data)
        expected.add(file.resolve())
    require(total<=MAX_EDITION_BYTES,"edition byte budget")
    require({p.resolve() for p in (path.parent/"masters").iterdir()}==expected,"unindexed assets")
    print(f'ART_EDITION_PASS collection={doc["collectionID"]} revision={doc["editionRevision"]} slots=12 bytes={total} status=review-candidate')

def main():
    edition=validator("edition.schema.json")
    selector=validator("selector.schema.json")
    selector.validate(read_json(R0/"selector.example.json"))
    plan=read_json(R0/"production-plan.json")
    require(plan["status"]=="plan-only" and len(plan["collections"])==8,"invalid scope")
    require(len({c["id"] for c in plan["collections"]})==8,"duplicate collection")
    for collection in plan["collections"]:
        require(re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*",collection["id"]) is not None, "invalid collection ID")
        require([m["month"] for m in collection["months"]]==MONTHS,"planned slots missing")
    print("ART_R0_PASS collections=8 planned_slots=96")
    paths=sorted(ROOT.glob("R*/**/edition.json"))
    for path in paths:
        require(read_json(path)["collectionID"] in {c["id"] for c in plan["collections"]},"unplanned collection")
        validate_edition(path,edition)
    print(f"ART_CATALOG_PASS editions={len(paths)} candidate_assets={len(paths)*12}")

if __name__=="__main__":
    main()
