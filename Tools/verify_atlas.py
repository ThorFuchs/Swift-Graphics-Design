#!/usr/bin/env python3
"""Independent structure, embedded-PNG and reproducibility checks, not visual admission."""
import base64, json, struct, sys, zlib, pathlib, xml.etree.ElementTree as ET
root=pathlib.Path(sys.argv[1])
expected={"named-colors":149,"ramps":165,"palettes":10,"dimensions":35,"font-candidates":18,"tiles":58,"gradients":12,"meshes":4,"drawing-styles":3}
r=json.loads((root/"receipt.json").read_text())
assert r["pages"]==expected and not r["fontAdmission"] and not r["rendererAdmission"]
assert set(p.stem for p in root.glob("*.svg"))==set(expected)
png_count=0
for name,n in expected.items():
    doc=ET.parse(root/(name+".svg"))
    assert len([e for e in doc.iter() if "data-entry" in e.attrib])==n
    ids=[e.attrib["id"] for e in doc.iter() if "id" in e.attrib]
    assert len(ids)==len(set(ids))
    for e in doc.iter():
        assert e.tag.split("}")[-1] not in ("script","foreignObject")
        for key,val in e.attrib.items():
            assert not key.lower().startswith("on")
            if key.split("}")[-1]=="href":
                assert val.startswith("data:image/png;base64,")
                data=base64.b64decode(val.split(",",1)[1],validate=True)
                assert data[:8]==b"\x89PNG\r\n\x1a\n"
                at=8; chunks={}
                while at<len(data):
                    size=struct.unpack_from(">I",data,at)[0]
                    t=data[at+4:at+8]; p=data[at+8:at+8+size]
                    crc=struct.unpack_from(">I",data,at+8+size)[0]
                    assert zlib.crc32(t+p)==crc
                    assert t not in chunks
                    chunks[t]=p;at+=12+size
                assert at==len(data) and set(chunks)=={b"IHDR",b"IDAT",b"IEND"}
                w,h,depth,mode,*_=struct.unpack(">IIBBBBB",chunks[b"IHDR"])
                assert w==h and w in (96,128) and (depth,mode)==(8,6)
                pixels=zlib.decompress(chunks[b"IDAT"])
                assert len(pixels)==h*(1+4*w) and all(pixels[i*(1+4*w)]==0 for i in range(h))
                assert len(set(pixels))>8
                png_count+=1
assert png_count==5
if len(sys.argv)>2:
    other=pathlib.Path(sys.argv[2])
    files=sorted(p.relative_to(root) for p in root.rglob("*") if p.is_file())
    assert files==sorted(p.relative_to(other) for p in other.rglob("*") if p.is_file())
    for p in files: assert (root/p).read_bytes()==(other/p).read_bytes(),p
print(f"GD_R3_ATLAS_STRUCTURE_PASS pages={len(expected)} entries={sum(expected.values())} embedded_png={png_count}")
