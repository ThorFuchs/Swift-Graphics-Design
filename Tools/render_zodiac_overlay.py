#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Render ART-R9's separate astronomical geometry and decorative glyph.

The watercolor background is an independent source image, never modified here.
The function returns a transparent overlay in the catalogue's pixel space.
"""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path

SIZE = (2172, 724)
TITLE_RECT = (.34, .20, .32, .50)
PLOT_CENTER = (SIZE[0] * .18, SIZE[1] * .49)
PLOT_EXTENT = (600., 490.)
GLYPH_CENTER = (SIZE[0] * .825, SIZE[1] * .45)
MONTHS = [
    ("Tau", "Taurus", "Stier", "♉"),
    ("Gem", "Gemini", "Zwillinge", "♊"),
    ("Cnc", "Cancer", "Krebs", "♋"),
    ("Leo", "Leo", "Löwe", "♌"),
    ("Vir", "Virgo", "Jungfrau", "♍"),
    ("Lib", "Libra", "Waage", "♎"),
    ("Sco", "Scorpius", "Skorpion", "♏"),
    ("Sgr", "Sagittarius", "Schütze", "♐"),
    ("Cap", "Capricornus", "Steinbock", "♑"),
    ("Aqr", "Aquarius", "Wassermann", "♒"),
    ("Psc", "Pisces", "Fische", "♓"),
    ("Ari", "Aries", "Widder", "♈"),
]

def vector(point):
    ra, dec = map(math.radians, point)
    return math.cos(dec)*math.cos(ra), math.cos(dec)*math.sin(ra), math.sin(dec)

def spherical_center(points):
    v = [vector(p) for p in points]
    x, y, z = (sum(p[k] for p in v) for k in range(3))
    return math.degrees(math.atan2(y, x)), math.degrees(math.atan2(z, math.hypot(x, y)))

def tangent(point, center):
    """Gnomonic projection, east left, north up (image y downward)."""
    ra, dec = map(math.radians, point)
    ra0, dec0 = map(math.radians, center)
    d = ra-ra0
    denominator = math.sin(dec0)*math.sin(dec) + math.cos(dec0)*math.cos(dec)*math.cos(d)
    if denominator <= 0:
        return None
    return (-math.cos(dec)*math.sin(d)/denominator,
            -(math.cos(dec0)*math.sin(dec)-math.sin(dec0)*math.cos(dec)*math.cos(d))/denominator)

def plot_geometry(points):
    center = spherical_center(points)
    projected = [tangent(p, center) for p in points]
    minx, maxx = min(p[0] for p in projected), max(p[0] for p in projected)
    miny, maxy = min(p[1] for p in projected), max(p[1] for p in projected)
    scale = min(PLOT_EXTENT[0]/(maxx-minx), PLOT_EXTENT[1]/(maxy-miny))
    offset = (PLOT_CENTER[0]-(minx+maxx)*scale/2, PLOT_CENTER[1]-(miny+maxy)*scale/2)
    return {"centerRaDecDegrees":list(center),"pixelsPerTangentUnit":scale,"offsetPx":list(offset)}

def project(point, geometry):
    q = tangent(point, geometry["centerRaDecDegrees"])
    if q is None:
        return None
    return tuple(round(p*geometry["pixelsPerTangentUnit"]+o, 3) for p,o in zip(q,geometry["offsetPx"]))

def title_clear(x, y, margin=18):
    w,h = SIZE
    a,b,c,d = TITLE_RECT
    return not(a*w-margin <= x <= (a+c)*w+margin and b*h-margin <= y <= (b+d)*h+margin)

def context_alpha(x, y):
    """Taper context stars at edges of title and keep glyph independent."""
    if not title_clear(x,y,28):
        return 0
    if abs(x-GLYPH_CENTER[0])<148 and abs(y-GLYPH_CENTER[1])<136:
        return 0
    w,h = SIZE
    if not(15 <= x <= w-15 and 15 <= y <= h-15):
        return 0
    dx = max(TITLE_RECT[0]*w-x, x-(TITLE_RECT[0]+TITLE_RECT[2])*w, 0)
    dy = max(TITLE_RECT[1]*h-y, y-(TITLE_RECT[1]+TITLE_RECT[3])*h, 0)
    return min(1., (math.hypot(dx,dy)-20)/90, min(x,y,w-x,h-y)/55)

def render_overlay(month, font_path):
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    # Draw analytic geometry at final asset resolution.
    overlay=Image.new("RGBA",SIZE)
    stars=Image.new("RGBA",SIZE)
    dd=ImageDraw.Draw(stars)
    for s in month["contextStars"]:
        x,y=s["pixel"]
        mag=s["magnitude"]
        fade=context_alpha(x,y)
        if fade<=0:
            continue
        r=max(1.,min(3.2,3.8-.49*mag))
        alpha=round((130 if mag<2.0 else 81 if mag<3.6 else 48)*fade)
        dd.ellipse((x-r,y-r,x+r,y+r),fill=(234,235,229,alpha))
    overlay=Image.alpha_composite(overlay,stars)
    d=ImageDraw.Draw(overlay)
    for path in month["paths"]:
        coords=[tuple(month["vertices"][i]["pixel"]) for i in path]
        d.line(coords,fill=(227,213,181,173),width=3,joint="curve")
    halos=Image.new("RGBA",SIZE)
    dh=ImageDraw.Draw(halos)
    for v in month["vertices"]:
        x,y=v["pixel"]
        r=max(3.6,min(8.5,8.35-.89*v["magnitude"]))
        dh.ellipse((x-2.1*r,y-2.1*r,x+2.1*r,y+2.1*r),fill=(246,221,174,88))
    overlay=Image.alpha_composite(overlay,halos.filter(ImageFilter.GaussianBlur(6)))
    d=ImageDraw.Draw(overlay)
    for v in month["vertices"]:
        x,y=v["pixel"]
        r=max(3.6,min(8.5,8.35-.89*v["magnitude"]))
        d.ellipse((x-r,y-r,x+r,y+r),fill=(255,245,219,251))
        if v["magnitude"]<1.6:
            k=r*1.7
            d.line((x-k,y,x+k,y),fill=(255,241,209,182),width=2)
            d.line((x,y-k,x,y+k),fill=(255,241,209,182),width=2)
            d.ellipse((x-r/2,y-r/2,x+r/2,y+r/2),fill=(255,253,236,255))
    font=ImageFont.truetype(str(font_path),155)
    font.set_variation_by_axes([300])
    glyph=month["glyph"]
    l,t,r,b=font.getbbox(glyph)
    x,y=GLYPH_CENTER
    d.text((round(x-(l+r)/2),round(y-(t+b)/2)),glyph,font=font,fill=(236,217,178,204))
    return overlay

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("geometry",type=Path)
    parser.add_argument("month",type=int,choices=range(1,13))
    parser.add_argument("font",type=Path,help="Noto Sans Symbols variable font (not distributed)")
    parser.add_argument("output",type=Path,help="RGBA transparent PNG")
    args=parser.parse_args()
    data=json.loads(args.geometry.read_text())
    render_overlay(data["months"][args.month-1],args.font).save(args.output)
if __name__=="__main__":
    main()
