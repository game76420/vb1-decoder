#!/usr/bin/env python3
"""選樣（量測前定案）：fresh hash、exe basename 不在既有語料(排除已見app異版)、
distinct zip 取最大 exe、distinct basename 取最大、非 installer/uninstaller、
exe<=2MB(實用上限,量測前定)、每版依 exe bytes 排序等距取7支。"""
import json,os
HERE=os.path.dirname(os.path.abspath(__file__))
inv=json.load(open(os.path.join(HERE,'existing_inventory.json')))
seen_base={os.path.basename(p).upper() for p in inv['hashes'].values()}
cands=[]
import glob
for f in sorted(glob.glob(os.path.join(HERE,'candidates_*.json'))):
 cands+=json.load(open(os.path.join(HERE,f)))
pool={1:[],2:[],3:[]}; excluded=[]; seen_hash=set()
for r in cands:
 for e in r['exes']:
  base=os.path.basename(e['exe']).upper(); why=None
  if r['archive_id'].startswith('VBDIS'): why='competitor tool, excluded'
  elif r['archive_id'].upper().startswith('VBRUN'): why='runtime package, excluded'
  elif not e['vb_version']: why='non-VB'
  elif e['already_in_corpus_hash']: why='hash in corpus'
  elif base.startswith(('SETUP','INSTALL','UNINSTAL','PATCH')): why='installer/patch'
  elif base in seen_base: why='seen app basename in corpus'
  elif e['bytes']>2_000_000: why='exe>2MB cap'
  elif e['sha256'] in seen_hash: why='dup hash in batch'
  if why: excluded.append(dict(name=r['name'],archive_id=r['archive_id'],exe=e['exe'],vb_version=e['vb_version'],sha256=e['sha256'],reason=why)); continue
  seen_hash.add(e['sha256']); pool[e['vb_version']].append((r,e))
selected=[]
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
 print('VB',ver,'pool distinct',len(lst),[(e['exe'],e['bytes']) for r,e in lst])
 n=7; idx=[round(i*(len(lst)-1)/(n-1)) for i in range(n)] if len(lst)>=n else list(range(len(lst)))
 for r,e in [lst[i] for i in dict.fromkeys(idx)]:
  name=os.path.splitext(os.path.basename(e['exe']))[0]
  selected.append(dict(name=name,category='v38blind21',vb_version=ver,archive_id=r['archive_id'],pool=r.get('pool'),title=r.get('title'),
   url=r.get('url'),inner_path=r.get('inner_path'),zip=r.get('zip'),zip_bytes=r.get('zip_bytes'),
   zip_sha256=r.get('zip_sha256'),zip_path=r.get('zip_path'),exe=e['exe'],exe_path=e['exe_path'],
   exe_bytes=e['bytes'],exe_sha256=e['sha256'],ne_import=e['ne_import'],imports=e['imports'],
   already_in_corpus_hash=False,loose_project_files=r.get('frms',[])))
  print(' pick',ver,name,e['bytes'],r['archive_id'])
json.dump(dict(selected=selected,excluded=excluded,
 meta=dict(rule='vbdesc9598(description visual basic 1995-1998, new pool) unused all 230 + win3coll9598(collection:softwarelibrary_win3 1995-1998) unused all 180 + zip90(identifier:*_ZIP 1990, new pool) unused all 210 + ziploweronly9194b(ziplower9194 minus zip9294 minus tried) off0/stride3 (422) + zip9294b(minus tried) off0/stride3 (501), strides on sorted unused-after-v37; appends before measuring because pool distinct VB1=4<7: ziploweronly9194b off1/stride3 (422), then zip9294b off1/stride3 (500) to enrich VB1 pool (pool distinct VB1 9/VB2 18/VB3 27); network-error retry same batch (ziploweronly9194b_0s3), remaining errors 216 of which 214 no-small-zip deterministic; competitor/runtime excluded; fresh hash not in 13103 inventory; basename unseen; archive ID not in 10673 used; distinct zip+basename largest; non-installer; exe<=2MB; size-sorted evenly spaced 7/version; chosen before measuring', candidates_tried=len(cands))),open(os.path.join(HERE,'sources.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('selected',len(selected),'excluded',len(excluded))
