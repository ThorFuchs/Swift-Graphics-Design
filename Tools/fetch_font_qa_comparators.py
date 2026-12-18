#!/usr/bin/env python3
"""Reacquire FV-Q01 comparison-only sources into a caller-selected scratch directory."""
import argparse
import hashlib
import json
from pathlib import Path
import urllib.parse
import urllib.request

ROOT=Path(__file__).resolve().parents[1]

def check(b,item):
 return (len(b)==item['bytes'] and hashlib.sha256(b).hexdigest()==item['sha256'] and hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==item['gitBlobSha'])

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('destination',type=Path);p.add_argument('--lock',type=Path,default=ROOT/'Design/FontQA-Q01-comparators.lock.json');p.add_argument('--offline',action='store_true');args=p.parse_args()
 lock=json.loads(args.lock.read_text());dest=args.destination.resolve();dest.mkdir(parents=True,exist_ok=True); count=0
 if len(lock['sourceCommit'])!=40 or any(c not in '0123456789abcdef' for c in lock['sourceCommit']):raise ValueError('invalid source commit')
 for fam in lock['families']:
  id=fam['id']
  if Path(id).name!=id or id in ('.','..'):raise ValueError('unsafe comparator id')
  folder=dest/id
  if folder.is_symlink():raise ValueError('unsafe comparator directory')
  folder.mkdir(exist_ok=True)
  for item in fam['files']:
   name=item['filename']
   if Path(name).name!=name or name in ('.','..'):raise ValueError('unsafe source filename')
   expected=f'https://raw.githubusercontent.com/google/fonts/{lock["sourceCommit"]}/'+urllib.parse.quote(f'ofl/{id}/{name}',safe='/')
   if item['url']!=expected:raise ValueError('unexpected source URL')
   target=folder/name
   if target.is_symlink():raise ValueError('unsafe source file')
   if target.exists():
    if not target.is_file() or not check(target.read_bytes(),item):raise ValueError('existing file mismatch '+str(target))
   else:
    if args.offline:raise ValueError('missing comparator '+str(target))
    req=urllib.request.Request(expected,headers={'User-Agent':'Swift-Graphics-Design-font-qa'})
    with urllib.request.urlopen(req,timeout=60) as r:b=r.read(item['bytes']+1)
    if not check(b,item):raise ValueError('upstream content mismatch '+str(target))
    with target.open('xb') as f:f.write(b)
   count+=1
 print(json.dumps({'status':'PASS_COMPARATOR_BYTES_ONLY','families':len(lock['families']),'files':count,'runtimeAdmission':False}))
if __name__=='__main__':main()
