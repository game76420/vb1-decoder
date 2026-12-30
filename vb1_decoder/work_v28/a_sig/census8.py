import json,collections
S=json.load(open('work_v28/a_sig/census_param_desc.json'))
P=[dict(p,sample=s['name'],ver=s['ver']) for s in S for p in s['procs']]
for mn in ('LOAD_LOCAL_FAR','LOAD_LOCAL_LONG','LOAD_LOCAL_DESC_FAR','LOAD_LOCAL_STRING_B','LOAD_LOCAL_VARIANT_C','LOAD_LOCAL_FAR_DWORD'):
 c=collections.Counter()
 for p in P:
  for e in p['acc']:
   if mn in e['mn']:
    f=[x for x in e['frames'] if x is not None]
    fr=f[0] if f and len(set(f))==1 else None
    kind='param' if fr is not None and 6<=fr<=400 and fr%2==0 and e['shared']==1 else ('local_neg' if fr is not None and fr<0 else ('shared' if e['shared']>1 else 'other'))
    c[(kind,tuple(sorted(e['mn'])))]+=1
 print(mn,c.most_common(8))
