#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Discovery-only illustration layout; not a Chinese calendar resolver.

One transparent annual animal is placed identically on every seasonal
background. Localized text is a separate optional presentation layer.
"""
from pathlib import Path
import argparse
from PIL import Image, ImageDraw, ImageFont

SIZE=(2172,724)
ANIMAL_BOX=(72,66,620,592)  # x, y, width, height; left side of banner
TITLE_RECT=(.34,.20,.32,.50)
YEAR_LABEL="丙午年"

def render(background, animal, *, font_path=None, font_index=7, year_label=None):
    assert background.size==SIZE and background.mode=="RGB"
    assert animal.mode=="RGBA"
    # Preserve the identical source and scale, independent of the season.
    w,h=ANIMAL_BOX[2:]
    scale=min(w/animal.width,h/animal.height)
    fitted=animal.resize((round(animal.width*scale),round(animal.height*scale)),Image.Resampling.LANCZOS)
    x=ANIMAL_BOX[0]+(w-fitted.width)//2
    y=ANIMAL_BOX[1]+(h-fitted.height)//2
    out=background.convert("RGBA")
    out.alpha_composite(fitted,(x,y))
    if year_label is not None:
        if font_path is None:
            raise ValueError("A local Chinese font is required for the optional year label")
        d=ImageDraw.Draw(out)
        font=ImageFont.truetype(str(font_path),54,index=font_index)
        # Shared traditional and simplified forms, vertically ordered.
        # Typography, not hand-generated calligraphy or a faux artist's seal.
        x=round(SIZE[0]*.702)
        top=round(SIZE[1]*.222)
        for i,k in enumerate(year_label):
            l,t,r,b=font.getbbox(k)
            d.text((round(x-(l+r)/2),top+i*67-t),k,font=font,fill="#A04A37")
    return out.convert("RGB")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("background",type=Path)
    parser.add_argument("animal",type=Path)
    parser.add_argument("output",type=Path)
    parser.add_argument("--font",type=Path)
    parser.add_argument("--font-index",type=int,default=7)
    parser.add_argument("--year-label",default=None)
    args=parser.parse_args()
    with Image.open(args.background) as bg, Image.open(args.animal) as animal:
        image=render(bg,animal,font_path=args.font,font_index=args.font_index,year_label=args.year_label)
        image.save(args.output)
if __name__=="__main__":
    main()
