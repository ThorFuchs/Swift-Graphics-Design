#!/usr/bin/env python3
"""Render FV-W01 from local vendored font files (Pillow + FreeType + RAQM)."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, features

ROOT = Path(__file__).resolve().parents[1]

def face(family, root, size, weight):
    candidates = [x for x in family['files'] if x['kind'] == 'font' and not x['font']['italic']]
    def distance(x):
        axis = next((a for a in x['font']['axes'] if a['tag'] == 'wght'), None)
        return 0 if axis and axis['minimum'] <= weight <= axis['maximum'] else abs(x['font']['weightClass'] - weight)
    selected = min(candidates, key=distance)
    path = root / family['id'] / selected['filename']
    font = ImageFont.truetype(str(path), size, layout_engine=ImageFont.Layout.RAQM)
    axes = selected['font']['axes']
    if axes:
        font.set_variation_by_axes([max(a['minimum'], min(a['maximum'], weight)) if a['tag'] == 'wght' else a['default'] for a in axes])
    return font, selected['font']

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=ROOT)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--label-font', default='DejaVuSans.ttf')
    args = p.parse_args()
    if not features.check('raqm'):
        raise RuntimeError('Pillow RAQM support is required')
    lock = json.loads((args.root / 'Design/FontVendor-W01-sans.lock.json').read_text())
    root = args.root / lock['root']
    width, header, row_h = 1600, 142, 135
    im = Image.new('RGB', (width, header + len(lock['families'])*row_h + 34), '#f8fafc')
    d = ImageDraw.Draw(im)
    label = ImageFont.truetype(args.label_font, 18)
    small = ImageFont.truetype(args.label_font, 15)
    title = ImageFont.truetype(args.label_font, 36)
    d.text((34, 24), 'Sans / candidate specimen', font=title, fill='#16202b')
    d.text((35, 75), 'Equal pixel sizes · weight 400 / 700 · exact vendored files · no glyph fallback', font=label, fill='#455569')
    d.text((35, 111), 'Family / semantic selector', font=small, fill='#475569')
    d.text((382, 111), 'Regular / bold', font=small, fill='#475569')
    d.text((1157, 111), 'Digits & coverage probe', font=small, fill='#475569')
    for i, fam in enumerate(lock['families']):
        y = header + i*row_h
        d.rectangle((24, y, width-24, y+row_h-2), fill=('#ffffff' if i%2==0 else '#edf2f7'))
        d.text((35, y+15), fam['family'], font=label, fill='#17202a')
        d.text((35, y+46), fam['selector'], font=small, fill='#526273')
        file_count = sum(x['kind']=='font' for x in fam['files'])
        d.text((35, y+76), f'{file_count} source font file(s)', font=small, fill='#526273')
        reg, meta = face(fam, root, 31, 400)
        bold, _ = face(fam, root, 31, 700)
        digits, _ = face(fam, root, 27, 400)
        d.text((382,y+12), 'Über den Wolken – ÄÖÜ ß 0123', font=reg, fill='#16202b')
        d.text((382,y+65), 'The quick brown fox', font=bold, fill='#16202b')
        d.text((1157,y+16), 'Il1 | O0 | 6 8 9', font=digits, fill='#16202b')
        missing = meta['missingProbeGlyphs']['greek']
        d.text((1157,y+65), 'Greek probe: '+('incomplete' if missing else 'complete'), font=small, fill=('#9a3412' if missing else '#166534'))
        d.line((360,y+12,360,y+row_h-12),fill='#cbd5e1')
        d.line((1138,y+12,1138,y+row_h-12),fill='#cbd5e1')
    d.text((34, im.height-25), 'FV-W01 · preliminary Linux raster evidence, not native Apple rendering or final visual admission.', font=small, fill='#475569')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    im.save(args.output,quality=87,optimize=True)

if __name__ == '__main__':
    main()
