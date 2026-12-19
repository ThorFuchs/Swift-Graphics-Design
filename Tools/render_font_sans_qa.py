#!/usr/bin/env python3
"""FV-Q01 equal-size, no-fallback Linux QA specimens and measured evidence."""
import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, features, __version__ as pillow_version
from fontTools.ttLib import TTFont
from fontTools import __version__ as fonttools_version
ROOT=Path(__file__).resolve().parents[1]
SIZES=(12,16,24,36,72)
SAMPLE='Über den Wolken – ÄÖÜ ß 0123'
BODY='Vogelzug im Frühling · Zürich, 18. März 2026'
GREEK='Αθήνα · Θεσσαλονίκη · Ελληνικά'
DIGITS='Il1 | O0 | 6 8 9'
METRIC_TEXT='ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz 0123456789'

def load(root, cmp_root):
 primary=json.loads((root/'Design/FontVendor-W01-sans.lock.json').read_text()); comp=json.loads((root/'Design/FontQA-Q01-comparators.lock.json').read_text())
 ordered=[]; allf={}
 for lock,base,is_comp in [(primary,root/primary['root'],False),(comp,cmp_root,True)]:
  for f in lock['families']:
   for item in f['files']:
    p=base/f['id']/item['filename']; b=p.read_bytes()
    if len(b)!=item['bytes'] or hashlib.sha256(b).hexdigest()!=item['sha256']:raise ValueError('bad source bytes '+str(p))
   a={**f,'root':base,'comparator':is_comp}; allf[f['id']]=a
   if not is_comp:ordered.append(a)
 return ordered,allf

def choose(fam,weight,italic=False):
 candidates=[f for f in fam['files'] if f['kind']=='font' and f['font']['italic']==italic]
 if not candidates:return None
 def delta(f):
  axis=next((x for x in f['font']['axes'] if x['tag']=='wght'),None)
  return 0 if axis and axis['minimum']<=weight<=axis['maximum'] else abs(weight-f['font']['weightClass'])
 return min(candidates,key=delta)

def getface(fam,size=24,weight=400,italic=False,overrides=None):
 f=choose(fam,weight,italic)
 if not f:return None,None
 font=ImageFont.truetype(str(fam['root']/fam['id']/f['filename']),size,layout_engine=ImageFont.Layout.RAQM)
 if f['font']['axes']:
  vals={'wght':weight,**(overrides or {})}; font.set_variation_by_axes([min(a['maximum'],max(a['minimum'],vals.get(a['tag'],a['default']))) for a in f['font']['axes']])
 return font,f

def greek(f):return not f['font']['missingProbeGlyphs']['greek']
def digits_info(font,feat=None):
 vals=[round(font.getlength(str(i),features=feat),4) for i in range(10)]
 return {'advancesPx':vals,'spreadPx':round(max(vals)-min(vals),4),'tabular':max(vals)-min(vals)<=1/64}

def mask_signature(font,ch):
 mask=font.getmask(ch,mode='L');return (mask.size,bytes(mask))

def metrics(fam):
 f24,r=getface(fam,24); f16,_=getface(fam,16); f72,_=getface(fam,72); bold,b=getface(fam,24,700); ital,i=getface(fam,24,400,True)
 with TTFont(fam['root']/fam['id']/r['filename']) as tf:
  ts={t.FeatureTag for lookup in ('GSUB','GPOS') if lookup in tf and tf[lookup].table.FeatureList for t in tf[lookup].table.FeatureList.FeatureRecord}
  os=tf['OS/2'];upem=tf['head'].unitsPerEm
  meta={'unitsPerEm':upem,'nominalXHeight':getattr(os,'sxHeight',None),'nominalCapHeight':getattr(os,'sCapHeight',None),'openTypeFeatures':sorted(ts)}
 out={'id':fam['id'],'family':fam['family'],'comparator':fam['comparator'],'regular':r['filename'],'bold':b['filename'],'italic':i['filename'] if i else None,'axes':r['font']['axes'],'weight400Available':r['font']['weightClass']==400 or any(a['tag']=='wght' and a['minimum']<=400<=a['maximum'] for a in r['font']['axes']),'weight700Available':b['font']['weightClass']==700 or any(a['tag']=='wght' and a['minimum']<=700<=a['maximum'] for a in b['font']['axes']),'greekCompleteAllFaces':all(greek(x) for x in fam['files'] if x['kind']=='font'),'allProbeGaps':{x['filename']:{k:v for k,v in x['font']['missingProbeGlyphs'].items() if v} for x in fam['files'] if x['kind']=='font'},'metrics24px':{'bodyAdvancePx':round(f24.getlength(BODY),2),'referenceAdvancePx':round(f24.getlength(METRIC_TEXT),2),'xInkHeightPx':f24.getbbox('x')[3]-f24.getbbox('x')[1],'capInkHeightPx':f24.getbbox('H')[3]-f24.getbbox('H')[1],'digitsDefault':digits_info(f24),'digitsTnum':digits_info(f24,['tnum'])},'identicalGlyphMasks16px':[[a,b] for a,b in [('I','l'),('I','1'),('l','1'),('O','0'),('6','8'),('8','9')] if mask_signature(f16,a)==mask_signature(f16,b)],**meta}
 return out

def label_font(size):return ImageFont.truetype('DejaVuSans.ttf',size)
BG='#f5f7fa';IN='#182430';DIM='#526374';LINE='#c9d5df';GOOD='#166534';WARN='#9a3412'
def label(d,xy,t,size=17,fill=DIM):d.text(xy,t,font=label_font(size),fill=fill)
def header(d,title,sub):label(d,(34,24),title,35,IN);label(d,(35,73),sub,18,DIM)
def save(im,path):path.parent.mkdir(parents=True,exist_ok=True);im.save(path,quality=88,optimize=True)
def main_sheet(fs,path,page):
 row=231; h=120+row*len(fs)+32;im=Image.new('RGB',(1800,h),BG);d=ImageDraw.Draw(im)
 header(d,f'FV-Q01  /  Sans review  {page}','Same pixel sizes, wght 400 / 700, optical-size axis at default · true italic where present · no fallback')
 for n,f in enumerate(fs):
  y=110+n*row;d.rectangle((20,y,1780,y+row-3),fill='#ffffff' if n%2==0 else '#e9eff4');d.line((316,y+10,316,y+row-10),fill=LINE);d.line((1260,y+10,1260,y+row-10),fill=LINE)
  family_label_size=18 if len(f['family'])>23 else 22
  label(d,(35,y+13),f['family'],family_label_size,IN);label(d,(35,y+45),f['selector'],16)
  regular,meta=getface(f,24); label(d,(35,y+79),'Greek: '+('complete' if greek(meta) else 'incomplete'),16,GOOD if greek(meta) else WARN)
  italic,_=getface(f,24,400,True);label(d,(35,y+105),'Italic: '+('native face' if italic else 'none'),16,GOOD if italic else WARN)
  label(d,(35,y+132),'Tabular 24px: '+('default' if digits_info(regular)['tabular'] else 'tnum' if digits_info(regular,['tnum'])['tabular'] else 'unavailable'),16)
  for size,yy in ((12,11),(16,37),(24,68)):
   font,_=getface(f,size);label(d,(333,y+yy+3),str(size),13);d.text((375,y+yy),BODY,font=font,fill=IN)
  font,_=getface(f,24,700);d.text((375,y+112),'The quick brown fox · '+DIGITS,font=font,fill=IN)
  if italic:d.text((375,y+147),'The quick brown fox – Frühling',font=italic,fill=IN)
  else:label(d,(375,y+150),'No native italic in selected artifacts; no synthesized style.',16,WARN)
  if greek(meta):d.text((375,y+187),GREEK,font=regular,fill=IN)
  else:label(d,(375,y+190),'Greek test alphabet incomplete; no synthetic missing glyphs shown.',16,WARN)
  font,_=getface(f,72);d.text((1280,y+16),'Atlas',font=font,fill=IN)
  font,_=getface(f,36);d.text((1280,y+117),'December 2026',font=font,fill=IN)
  label(d,(1280,y+194),'72 px / 36 px',16)
 label(d,(34,h-25),'Linux FreeType / RAQM · equal pixel sizes are not equal optical sizes; Apple/portable admission is separate.',14);save(im,path)

# compare widths and optical axes with controlled settings.
def roboto_sheet(allf,path):
 classic,flex,expanded=(allf[x] for x in ('roboto','robotoflex','encodesansexpanded'))
 cases=[('Roboto / default axes',classic,{},False),('Roboto Flex / opsz 14, wdth 100',flex,{'opsz':14,'wdth':100},False),('Roboto Flex / opsz 72, wdth 100',flex,{'opsz':72,'wdth':100},False),('Roboto Flex / opsz 14, wdth 151',flex,{'opsz':14,'wdth':151},False),('Encode Sans Expanded / regular',expanded,{},False),('Roboto / real italic face',classic,{},True),('Roboto Flex / slnt −10 (not true italic face)',flex,{'slnt':-10,'opsz':14},False)]
 h=116+len(cases)*135+35;im=Image.new('RGB',(1800,h),BG);d=ImageDraw.Draw(im);header(d,'Roboto classic vs. Flex','Pinned source files · compare wght 400 · other axes default unless explicitly stated')
 result=[]
 for i,(name,f,axes,italic) in enumerate(cases):
  y=110+i*135;d.rectangle((20,y,1780,y+132),fill='#ffffff' if i%2==0 else '#e9eff4');label(d,(35,y+12),name,19,IN)
  font,_=getface(f,24,400,italic,axes);label(d,(35,y+45),f'24 px body width: {font.getlength(BODY):.1f} px',16)
  f16,_=getface(f,16,400,italic,axes);d.text((620,y+11),BODY,font=f16,fill=IN);d.text((620,y+41),BODY,font=font,fill=IN)
  f36,_=getface(f,36,400,italic,axes);d.text((620,y+75),'Atlas – '+DIGITS,font=f36,fill=IN)
  result.append({'case':name,'axesOverrides':axes,'italicFile':italic,'bodyAdvance24px':round(font.getlength(BODY),2),'digitsDefault':digits_info(font),'digitsTnum':digits_info(font,['tnum'])})
 label(d,(34,h-25),'Optical-size settings are explicit axis coordinates, not implied point-size mapping. Slant is deliberately not labelled italic.',14);save(im,path);return result

def alternative_sheet(allf,path):
 groups=[('Geometric', ['montserrat','jost','manrope']),('Grotesque',['spacegrotesk','manrope','commissioner']),('Rounded',['quicksand','comfortaa','nunito']),('Accessible',['atkinsonhyperlegiblenext','inclusivesans','lexend'])]
 h=116+len(groups)*278+33;im=Image.new('RGB',(1800,h),BG);d=ImageDraw.Draw(im);header(d,'Alternatives / focused comparisons','Original shortlist first in each group · comparison fonts are not admitted · same sizes and weight')
 for j,(title,ids) in enumerate(groups):
  y=110+j*278;d.rectangle((20,y,1780,y+275),fill='#fff' if j%2==0 else '#e9eff4');label(d,(35,y+13),title,22,IN)
  for n,id in enumerate(ids):
   x=245+n*512;f=allf[id];a,m=getface(f,24);b,_=getface(f,36);c,_=getface(f,16)
   d.line((x-13,y+8,x-13,y+266),fill=LINE);label(d,(x,y+13),f['family']+('  / current' if n==0 else ''),18,IN)
   d.text((x,y+47),'Atlas & ÄÖÜ ß',font=b,fill=IN);d.text((x,y+100),'Über den Wolken – 0123',font=a,fill=IN);d.text((x,y+141),'Il1 | O0 | 6 8 9',font=a,fill=IN);d.text((x,y+177),'Zürich · 12. Dezember 2026',font=c,fill=IN)
   label(d,(x,y+210),'Greek: '+('complete' if greek(m) else 'incomplete'),15,GOOD if greek(m) else WARN)
   if greek(m):d.text((x,y+233),GREEK,font=c,fill=IN)
 label(d,(35,h-25),'Greek coverage is a finite probe; not all language support. No fallback or automatic replacement in this sheet.',14);save(im,path)

def optical_sheet(fs,path):
 # Normalize only measured lowercase x ink height, not subjective perceived size.
 h=125+len(fs)*111+33;im=Image.new('RGB',(1800,h),BG);d=ImageDraw.Draw(im)
 header(d,'Atlas / charts and calendar labels','Approximate optical normalization: match lowercase x ink height to 14 px; no font substitution')
 label(d,(35,106),'Family / effective size',14);label(d,(345,106),'Text and label sample',14);label(d,(1080,106),'Calendar dates (tnum when possible)',14)
 result=[]
 for n,f in enumerate(fs):
  y=125+n*111;d.rectangle((20,y,1780,y+109),fill='#fff' if n%2==0 else '#e9eff4')
  def measure(size):
   font,_=getface(f,size);bb=font.getbbox('x');return bb[3]-bb[1]
  size=min(range(18,37),key=lambda sz:(abs(measure(sz)-14),abs(sz-24)))
  font,_=getface(f,size);ink=measure(size);a=digits_info(font);b=digits_info(font,['tnum']);fmt=None if a['tabular'] or not b['tabular'] else ['tnum']
  label(d,(35,y+14),f['family'],17,IN);label(d,(35,y+43),f'{size} px / x ink {ink} px',15);label(d,(35,y+70),'tabular: '+('default' if a['tabular'] else 'tnum' if b['tabular'] else 'not available'),14)
  d.text((345,y+10),'Dezember 2026 – Über den Wolken',font=font,fill=IN)
  d.text((345,y+52),'0   25   50   75   100 km',font=font,features=fmt,fill=IN)
  for j,day in enumerate(['Mo','Di','Mi','Do','Fr','Sa','So']):
   x=1100+j*90;d.text((x+44,y+10),day,font=font,anchor='mt',fill=IN);d.text((x+44,y+55),str(14+j),font=font,anchor='mt',features=fmt,fill=IN)
  result.append({'id':f['id'],'effectivePx':size,'xInkHeightPx':ink,'targetXInkHeightPx':14,'tabularPolicy':'default' if a['tabular'] else 'tnum' if b['tabular'] else 'proportional'})
 label(d,(34,h-25),'Matched x-height is an approximate visual aid, not a normative optical-size or layout contract.',14);save(im,path);return result

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT);p.add_argument('--comparator-root',type=Path,required=True);p.add_argument('--output-dir',type=Path,required=True);args=p.parse_args()
 if not features.check('raqm'):raise RuntimeError('Pillow RAQM required')
 fs,allf=load(args.root,args.comparator_root);o=args.output_dir;o.mkdir(parents=True,exist_ok=True)
 main_sheet(fs[:6],o/'FontQA-Q01-sans-1.jpg','1/2');main_sheet(fs[6:],o/'FontQA-Q01-sans-2.jpg','2/2');cases=roboto_sheet(allf,o/'FontQA-Q01-roboto.jpg');alternative_sheet(allf,o/'FontQA-Q01-alternatives.jpg');optical=optical_sheet(fs,o/'FontQA-Q01-optical.jpg')
 out={'wave':'FV-Q01','status':'LINUX_RASTER_QA_NOT_RUNTIME_ADMISSION','environment':{'Pillow':pillow_version,'fontTools':fonttools_version,'FreeType':features.version_module('freetype2'),'RAQM':features.version_feature('raqm')},'sizesPx':SIZES,'bodySample':BODY,'metricSample':METRIC_TEXT,'measurements':[metrics(x) for x in allf.values()],'robotoCases':cases,'opticalNormalization':optical}
 (o/'FontQA-Q01-metrics.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('Rendered',len(fs),'shortlist families and',len(allf)-len(fs),'comparators; 5 sheets')
 for x in out['measurements']:
  m=x['metrics24px'];print(x['family'],x['greekCompleteAllFaces'],'italic' if x['italic'] else 'no italic','width',m['bodyAdvancePx'],'tnum',m['digitsDefault']['tabular'],m['digitsTnum']['tabular'],'identical',x['identicalGlyphMasks16px'])
 print('Roboto cases',[(x['case'],x['bodyAdvance24px']) for x in cases])
if __name__=='__main__':main()
