#!/usr/bin/env python3
"""pool distinct 盤點(選樣前): fresh hash、basename未見、distinct zip+basename最大、非installer、exe<=2MB。"""
import collections,glob,json,os
HERE=os.path.dirname(os.path.abspath(__file__))
inv=json.load(open(os.path.join(HERE,'existing_inventory.json')))
seen_base={os.path.basename(p).upper() for p in inv['hashes'].values()}
cands=[]
for f in sorted(glob.glob(os.path.join(HERE,'candidates_*.json'))):
 c=json.load(open(f)); cands+=c
 print(os.path.basename(f),len(c),'errors',sum(1 for r in c if 'error' in r))
pool={1:[],2:[],3:[],4:[]}; excl=collections.Counter(); seen_hash=set()
for r in cands:
 for e in r['exes']:
  base=os.path.basename(e['exe']).upper(); why=None
  if r['archive_id'].startswith('VBDIS'): why='competitor'
  elif r['archive_id'].upper().startswith('VBRUN'): why='runtime'
  elif not e['vb_version']: why='non-VB'
  elif e['already_in_corpus_hash']: why='hash in corpus'
  elif base.startswith(('SETUP','INSTALL','UNINSTAL','PATCH')): why='installer'
  elif base in seen_base: why='seen basename'
  elif e['bytes']>2_000_000: why='>2MB'
  elif e['sha256'] in seen_hash: why='dup hash'
  if why: excl[why]+=1; continue
  seen_hash.add(e['sha256']); pool[e['vb_version']].append((r,e))
for ver in (1,2,3,4):
 byzip={}
 for r,e in pool[ver]:
  k=r.get('zip_path') or r['name']
  if k not in byzip or e['bytes']>byzip[k][1]['bytes']: byzip[k]=(r,e)
 bybase={}
 for r,e in byzip.values():
  k=os.path.basename(e['exe']).upper()
  if k not in bybase or e['bytes']>bybase[k][1]['bytes']: bybase[k]=(r,e)
 lst=sorted(bybase.values(),key=lambda t:t[1]['bytes'])
 print('VB',ver,'pool distinct',len(lst),[(e['exe'],e['bytes'],r['archive_id']) for r,e in lst])
print('excl',dict(excl),'candidates',len(cands))
