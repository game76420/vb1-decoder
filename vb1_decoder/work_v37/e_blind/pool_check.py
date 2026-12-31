#!/usr/bin/env python3
"""選樣前 pool 盤點（與 make_sources 相同排除規則，只印不選、不量測）。"""
import json,os,glob,collections
HERE=os.path.dirname(os.path.abspath(__file__))
inv=json.load(open(os.path.join(HERE,'existing_inventory.json')))
seen={os.path.basename(p).upper() for p in inv['hashes'].values()}
cands=[]
for f in sorted(glob.glob(os.path.join(HERE,'candidates_*.json'))):
    d=json.load(open(f)); print(os.path.basename(f),len(d),'errors',sum(1 for r in d if r.get('error'))); cands+=d
pool={1:[],2:[],3:[]}; seen_hash=set(); excl=collections.Counter()
for r in cands:
    for e in r['exes']:
        base=os.path.basename(e['exe']).upper(); why=None
        if r['archive_id'].startswith('VBDIS'): why='competitor'
        elif r['archive_id'].upper().startswith('VBRUN'): why='runtime'
        elif not e['vb_version']: why='non-VB'
        elif e['already_in_corpus_hash']: why='hash in corpus'
        elif base.startswith(('SETUP','INSTALL','UNINSTAL','PATCH')): why='installer'
        elif base in seen: why='seen basename'
        elif e['bytes']>2000000: why='>2MB'
        elif e['sha256'] in seen_hash: why='dup'
        if why: excl[why]+=1; continue
        seen_hash.add(e['sha256']); pool[e['vb_version']].append((r,e))
for ver in (1,2,3):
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
