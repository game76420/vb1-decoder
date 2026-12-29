import json,collections
rows=json.load(open('../../work_v23/d_declare/census_after.json'))
res=collections.defaultdict(collections.Counter)
for r in rows:
 if r['ver']==1 or not r.get('declare_pool'): continue
 pool=r['declare_pool']; start=pool['pool_start']
 dll_by_sym={90+rec['off']-start:rec['name'] for rec in pool['records']}
 bymod=collections.defaultdict(list)
 for e in r['ext_descriptors']: bymod[e['w10_module_base']].append(e)
 for mod,es in bymod.items():
  es.sort(key=lambda e:e['w12'])
  for a,b in zip(es,es[1:]):
   if a['nargs'] is None: continue
   diff=b['w12']-a['w12']
   if diff>300: continue
   res[dll_by_sym.get(a['w20'],'?')][diff-8*a['nargs']]+=1
for k in sorted(res): print(k,len(k),sorted(res[k].items()))
BASE={4:16,5:18,6:18,7:20,8:22,9:22,10:24,11:24,12:26}
ok=bad=0
for dll,c in res.items():
 for resid,n in c.items():
  if resid==BASE.get(len(dll)): ok+=n
  else: bad+=n
print('exact base ok',ok,'bad',bad)
