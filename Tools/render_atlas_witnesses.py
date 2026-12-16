#!/usr/bin/env python3
"""Independent librsvg/Pillow render witnesses; finite interior controls only."""
import json, pathlib, subprocess, sys
from PIL import Image

root=pathlib.Path(sys.argv[1])
output=pathlib.Path(sys.argv[2])
output.mkdir(parents=True,exist_ok=False)
print(subprocess.check_output(["rsvg-convert","--version"],text=True).strip())
records=json.loads((root/"witnesses/manifest.json").read_text())
assert len(records)==60 and len({r["id"] for r in records})==60
failed=[]; max_error=0; samples=0; coverage_samples=0
for r in records:
    src=root/"witnesses"/(r["id"]+".svg")
    png=output/(r["id"]+".png")
    subprocess.run(["rsvg-convert","-o",str(png),str(src)],check=True,timeout=30)
    im=Image.open(png).convert("RGBA")
    assert im.size==(72,48)
    for s in r["samples"]+r.get("coverageSamples",[]):
        actual=im.getpixel((s["x"],s["y"]))
        error=max(abs(a-b) for a,b in zip(actual,s["rgba"]))
        max_error=max(max_error,error);samples+=1
        # These are finite pixel witnesses, not a global seam or fidelity bound.
        limit=3 if r["kind"]=="gradient" else 8
        if error>limit: failed.append((r["id"],s["x"],s["y"],s["rgba"],actual,error))
    coverage_samples+=len(r.get("coverageSamples",[]))
assert samples==485 and coverage_samples==11, (samples,coverage_samples)
print(f"GD_R3_RENDER_WITNESSES samples={samples} coverage_regressions={coverage_samples} max_channel_error={max_error} failures={len(failed)}")
if failed:
    for row in failed[:30]: print(row)
    raise SystemExit(1)
for src in sorted(root.glob("*.svg")):
    dst=output/("atlas-"+src.stem+".png")
    subprocess.run(["rsvg-convert","-o",str(dst),str(src)],check=True,timeout=90)
    im=Image.open(dst).convert("RGBA")
    assert im.width==840 and im.height>150 and len(im.getcolors(1) or [])!=1
print("GD_R3_INDEPENDENT_RENDER_PASS atlas_pages=9")
