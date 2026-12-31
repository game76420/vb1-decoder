import glob,json,os,collections
HERE=os.path.dirname(os.path.abspath(__file__))
inv=json.load(open(os.path.join(HERE,'existing_inventory.json')))
seen_base={os.path.basename(p).upper() for p in inv['hashes'].values()}
cands=[]
for f in sorted(glob.glob(os.path.join(HERE,'candidates_*.json'))):
 c=json.load(open(f)); print(os.path.basename(f),len(c)); cands+=c
pool={1:[],2:[],3:[],4:[]}; seen_hash=set(); why=collections.Counter()
for r in cands:
 for e in r['exes']:
  base=os.path.basename(e['exe']).upper(); w=None
  if not e['vb_version']: w='non-VB'
  elif e['already_in_corpus_hash']: w='hash in corpus'
  elif base.startswith(('SETUP','INSTALL','UNINSTAL','PATCH')): w='installer'
  elif base in seen_base: w='seen basename'
  elif e['bytes']>2_000_000: w='>2MB'
  elif e['sha256'] in seen_hash: w='dup hash'
  if w: why[(e['vb_version'],w)]+=1; continue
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
 print('VB',ver,'pool distinct',len(lst))
 for r,e in lst: print('  ',e['bytes'],e['exe'],r['archive_id'][:45],r.get('inner_path'))
print('excluded why',why.most_common())
