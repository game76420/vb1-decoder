#!/usr/bin/env python3
"""選樣（量測前定案）：fresh hash、distinct zip、非 installer、排除已見app異版(FMONSTER/DOCUTHEK)，
每版依 exe bytes 排序等距取7支。"""
import json,os
HERE=os.path.dirname(os.path.abspath(__file__))
cands=[]
for f in ['candidates_630_0.json','candidates_630_1.json','candidates_singles_0.json']:
 cands+=json.load(open(os.path.join(HERE,f)))
pool={1:[],2:[],3:[]}; excluded=[]
seen_hash=set()
for r in cands:
 for e in r['exes']:
  base=os.path.basename(e['exe']).upper()
  why=None
  if not e['vb_version']: why='non-VB'
  elif e['already_in_corpus_hash']: why='hash in corpus'
  elif base in ('SETUP.EXE','SETUP1.EXE','INSTALL.EXE') or base.startswith('PATCH'): why='installer/patch'
  elif base in ('FMONSTER.EXE','DOCUTHEK.EXE'): why='seen app other version'
  elif e['sha256'] in seen_hash: why='dup hash in batch'
  if why: excluded.append(dict(name=r['name'],exe=e['exe'],vb_version=e['vb_version'],sha256=e['sha256'],reason=why)); continue
  seen_hash.add(e['sha256'])
  pool[e['vb_version']].append((r,e))
selected=[]
for ver in (1,2,3):
 # distinct zip: keep largest exe per zip
 byzip={}
 for r,e in pool[ver]:
  k=r.get('zip_path') or r['name']
  if k not in byzip or e['bytes']>byzip[k][1]['bytes']: byzip[k]=(r,e)
 lst=sorted(byzip.values(),key=lambda t:t[1]['bytes'])
 print('VB',ver,'pool distinct-zip',len(lst),[(e['exe'],e['bytes']) for r,e in lst])
 n=7
 idx=[round(i*(len(lst)-1)/(n-1)) for i in range(n)] if len(lst)>=n else list(range(len(lst)))
 picked=[lst[i] for i in dict.fromkeys(idx)]
 for r,e in picked:
  name=os.path.splitext(os.path.basename(e['exe']))[0]
  selected.append(dict(name=name,vb_version=ver,archive_id=r['archive_id'],title=r.get('title'),
   url=r.get('url'),inner_path=r.get('inner_path'),zip=r.get('zip'),zip_bytes=r.get('zip_bytes'),
   zip_sha256=r.get('zip_sha256'),zip_path=r.get('zip_path'),exe=e['exe'],exe_path=e['exe_path'],
   exe_bytes=e['bytes'],exe_sha256=e['sha256'],ne_import=e['ne_import'],imports=e['imports'],
   already_in_corpus_hash=False,loose_project_files=r.get('frms',[])))
  print(' pick',ver,name,e['bytes'],r['archive_id'],r.get('inner_path'))
json.dump(dict(selected=selected,excluded=excluded,
 meta=dict(rule='fresh hash; distinct zip largest exe; non-installer; size-sorted evenly spaced 7/version; chosen before measuring',
  candidates_tried=len(cands))),open(os.path.join(HERE,'sources.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('selected',len(selected),'excluded',len(excluded))
