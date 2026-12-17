#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""A gentle, radiant styling of ART-R9's exact astronomical geometry.
Produces a transparent overlay; no artwork background is changed.
"""
from pathlib import Path
import argparse
import json
import math
from render_zodiac_overlay import SIZE, TITLE_RECT, GLYPH_CENTER, context_alpha

def radius(magnitude):
    return max(5.0, min(11.7, 11.6 - 1.12*magnitude))

def render_overlay(month, font_path):
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    # Stars stay on their original exact R9 projected pixel positions.
    canvas=Image.new("RGBA",SIZE)
    dd=ImageDraw.Draw(canvas)
    for s in month["contextStars"]:
        x,y=s["pixel"]
        mag=s["magnitude"]
        fade=context_alpha(x,y)
        if fade<=0:
            continue
        r=max(1.0, min(3.2, 3.8-.49*mag))
        alpha=round((130 if mag<2.0 else 81 if mag<3.6 else 48)*fade)
        dd.ellipse((x-r,y-r,x+r,y+r),fill=(234,235,229,alpha))
    # A softly diffused pigment line plus a fine translucent core.
    mist=Image.new("RGBA",SIZE)
    core=Image.new("RGBA",SIZE)
    m=ImageDraw.Draw(mist); c=ImageDraw.Draw(core)
    for path in month["paths"]:
        coords=[tuple(month["vertices"][i]["pixel"]) for i in path]
        m.line(coords,fill=(245,214,158,80),width=8,joint="curve")
        c.line(coords,fill=(255,238,200,163),width=3,joint="curve")
    canvas=Image.alpha_composite(canvas,mist.filter(ImageFilter.GaussianBlur(2.4)))
    canvas=Image.alpha_composite(canvas,core.filter(ImageFilter.GaussianBlur(.65)))
    wide=Image.new("RGBA",SIZE); near=Image.new("RGBA",SIZE)
    w=ImageDraw.Draw(wide); n=ImageDraw.Draw(near)
    for v in month["vertices"]:
        x,y=v["pixel"]; r=radius(v["magnitude"])
        w.ellipse((x-2.8*r,y-2.8*r,x+2.8*r,y+2.8*r),fill=(255,219,147,105))
        n.ellipse((x-1.6*r,y-1.6*r,x+1.6*r,y+1.6*r),fill=(255,237,192,132))
    canvas=Image.alpha_composite(canvas,wide.filter(ImageFilter.GaussianBlur(10)))
    canvas=Image.alpha_composite(canvas,near.filter(ImageFilter.GaussianBlur(4.0)))
    # Gentle four-point glints; prevent artificial star positions.
    glint=Image.new("RGBA",SIZE); d=ImageDraw.Draw(glint)
    for v in month["vertices"]:
        x,y=v["pixel"]; r=radius(v["magnitude"])
        if v["magnitude"]<2.7:
            k=r*(2.15 if v["magnitude"]<1.6 else 1.65)
            t=r*.25
            d.polygon([(x,y-k),(x+t,y-t),(x+k,y),(x+t,y+t),(x,y+k),(x-t,y+t),(x-k,y),(x-t,y-t)],fill=(255,244,218,206))
    canvas=Image.alpha_composite(canvas,glint.filter(ImageFilter.GaussianBlur(.55)))
    stars=Image.new("RGBA",SIZE); d=ImageDraw.Draw(stars)
    for v in month["vertices"]:
        x,y=v["pixel"]; r=radius(v["magnitude"])
        d.ellipse((x-r,y-r,x+r,y+r),fill=(255,241,205,252))
        d.ellipse((x-r*.64,y-r*.64,x+r*.64,y+r*.64),fill=(255,253,237,255))
    canvas=Image.alpha_composite(canvas,stars.filter(ImageFilter.GaussianBlur(.35)))
    # The independent decorative glyph is unchanged from ART-R9.
    font=ImageFont.truetype(str(font_path),155); font.set_variation_by_axes([300])
    glyph=month["glyph"]
    l,t,r,b=font.getbbox(glyph)
    x,y=GLYPH_CENTER
    d=ImageDraw.Draw(canvas)
    d.text((round(x-(l+r)/2),round(y-(t+b)/2)),glyph,font=font,fill=(236,217,178,204))
    # A glow fringe may approach the central title rectangle. Keep
    # the title zone completely clear on the transparent overlay.
    w,h=SIZE; a,b,c,d=TITLE_RECT
    canvas.paste((0,0,0,0),(math.floor(a*w),math.floor(b*h),math.ceil((a+c)*w),math.ceil((b+d)*h)))
    return canvas

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("geometry",type=Path)
    parser.add_argument("month",type=int,choices=range(1,13))
    parser.add_argument("font",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    data=json.loads(args.geometry.read_text())
    render_overlay(data["months"][args.month-1],args.font).save(args.output)
if __name__=="__main__":
    main()
