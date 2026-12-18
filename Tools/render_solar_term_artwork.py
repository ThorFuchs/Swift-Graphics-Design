#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Deterministic layout of existing solar artwork, no calendar resolution."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image

SIZE = (2172, 724)
BLEND = (.40, .60)

def combine(left, right):
    """Preserve both outer art regions exactly; blend paper only."""
    if left.mode != "RGB" or right.mode != "RGB" or left.size != SIZE or right.size != SIZE:
        raise ValueError("Both preflighted RGB canvases must be 2172x724")
    x = np.arange(SIZE[0], dtype=np.float64) / (SIZE[0] - 1)
    t = np.clip((x - BLEND[0]) / (BLEND[1] - BLEND[0]), 0, 1)
    w = (t*t*(3-2*t))[None,:,None]
    return Image.fromarray(np.rint(np.asarray(left)*(1-w)+np.asarray(right)*w).astype(np.uint8))

def with_inscriptions(artwork, left=None, right=None):
    """Optional decorative plates. Never render semantic calendar headings."""
    canvas = artwork.convert("RGBA")
    for pos, plate in ((.33,left),(.67,right)):
        if plate is not None:
            if plate.mode != "RGBA" or plate.width > 100 or plate.height > 200:
                raise ValueError("Use admitted compact RGBA inscription plates")
            canvas.alpha_composite(plate,(round(SIZE[0]*pos-plate.width/2),110))
    return canvas.convert("RGB")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", type=Path)
    parser.add_argument("right", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--left-inscription", type=Path)
    parser.add_argument("--right-inscription", type=Path)
    args = parser.parse_args()
    with Image.open(args.left) as a, Image.open(args.right) as b:
        art=combine(a,b)
        if args.left_inscription or args.right_inscription:
            art=with_inscriptions(art,Image.open(args.left_inscription) if args.left_inscription else None,Image.open(args.right_inscription) if args.right_inscription else None)
        art.save(args.output,icc_profile=a.info.get("icc_profile"),**({"quality":92,"subsampling":0} if args.output.suffix.lower() in {".jpg",".jpeg"} else {}))
if __name__=="__main__":
    main()
