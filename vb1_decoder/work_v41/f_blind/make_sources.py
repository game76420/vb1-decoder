#!/usr/bin/env python3
"""選樣（量測前定案）：fresh hash、exe basename 不在既有語料、distinct zip 取最大 exe、
distinct basename 取最大、非 installer/uninstaller、exe<=2MB、每版依 exe bytes
排序等距取 WANT（env WANT=1:2,2:7,3:6,4:6）。VB4 另加表單名集合相似度
排除同族變體（v39 N4 教訓: 與已選 VB4 表單名 Jaccard>=0.8 者跳過,改取次近等距位）。"""
import glob,json,os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
inv=json.load(open(os.path.join(HERE,'existing_inventory.json')))
seen_base={os.path.basename(p).upper() for p in inv['hashes'].values()}
cands=[]
for f in sorted(glob.glob(os.path.join(HERE,'candidates_*.json'))):
 cands+=json.load(open(f))
pool={1:[],2:[],3:[],4:[]}; excluded=[]; seen_hash=set()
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
WANT={1:2,2:7,3:6,4:6}
if os.environ.get('WANT'):
 WANT={int(k):int(v) for k,v in (x.split(':') for x in os.environ['WANT'].split(','))}
def form_names(exe_path):
 # VB4 表單名集合: _IID_ 後字串粗掃(選樣去同族用,非量測)
 import re
 b=open(os.path.join(ROOT,exe_path),'rb').read()
 return {m.decode('latin1').upper() for m in re.findall(rb'frm[A-Za-z0-9_]{2,30}',b)}
selected=[]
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
 print('VB',ver,'pool distinct',len(lst),[(e['exe'],e['bytes']) for r,e in lst])
 n=WANT.get(ver,0); idx=[round(i*(len(lst)-1)/(n-1)) for i in range(n)] if len(lst)>=n and n>1 else list(range(min(len(lst),n)))
 chosen=[]; chosen_forms=[]; chosen_series=set()
 for i in dict.fromkeys(idx):
  cand=[i]+[j for j in sorted(range(len(lst)),key=lambda j:abs(j-i)) if j!=i]
  for j in cand:
   if j in chosen: continue
   if ver==4:
    fn=form_names(lst[j][1]['exe_path'])
    if any(fn and cf and len(fn&cf)/len(fn|cf)>=0.8 for cf in chosen_forms):
     print(' skip same-family VB4',lst[j][1]['exe'],'forms',sorted(fn)[:8]); continue
    # v41 追加(量測前): 同 archive+同 inner 目錄+basename 去數字相同 = 同系列,只取1
    import re as _re
    _r,_e=lst[j]; _series=(_r['archive_id'],(_r.get('inner_path') or '').rsplit('/',2)[0] if '/' in (_r.get('inner_path') or '') else '',_re.sub(r'\d+','',os.path.splitext(os.path.basename(_e['exe']))[0].upper()))
    if _series in chosen_series:
     print(' skip same-series VB4',_e['exe'],_series); continue
    chosen_series.add(_series); chosen_forms.append(fn)
   chosen.append(j); break
 for r,e in [lst[i] for i in sorted(chosen)]:
  name=os.path.splitext(os.path.basename(e['exe']))[0]
  selected.append(dict(name=name,category='v41blind21',vb_version=ver,archive_id=r['archive_id'],pool=r.get('pool'),title=r.get('title'),
   url=r.get('url'),details_url='https://archive.org/details/'+r['archive_id'],inner_path=r.get('inner_path'),zip=r.get('zip'),zip_bytes=r.get('zip_bytes'),
   zip_sha256=r.get('zip_sha256'),zip_path=r.get('zip_path'),exe=e['exe'],exe_path=e['exe_path'],
   exe_bytes=e['bytes'],exe_sha256=e['sha256'],ne_import=e['ne_import'],imports=e['imports'],
   already_in_corpus_hash=False,loose_project_files=r.get('frms',[])))
  print(' pick',ver,name,e['bytes'],r['archive_id'])
rule=sys.argv[1] if len(sys.argv)>1 else ''
json.dump(dict(selected=selected,excluded=excluded,
 meta=dict(rule=rule+f'; competitor/runtime excluded; fresh hash not in {len(inv["hashes"])} inventory; basename unseen; archive ID not in {len(inv["archive_ids"])} used; distinct zip+basename largest; non-installer; exe<=2MB; size-sorted evenly spaced WANT={WANT}; VB4 form-name Jaccard>=0.8 same-family skip; chosen before measuring', candidates_tried=len(cands))),open(os.path.join(HERE,'sources.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('selected',len(selected),'excluded',len(excluded))
