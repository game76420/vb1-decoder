import json, collections
rows=json.load(open('../../work_v23/d_declare/census_after.json'))
# w12 diff vs nargs (correct identity not needed; ext own nargs)
ok=bad=0; dist=collections.Counter()
for r in rows:
 if r['ver']==1: continue
 bymod=collections.defaultdict(list)
 for e in r['ext_descriptors']: bymod[e['w10_module_base']].append(e)
 for mod,es in bymod.items():
  es.sort(key=lambda e:e['w12'])
  for a,b in zip(es,es[1:]):
   if a['nargs'] is None: continue
   diff=b['w12']-a['w12']
   dist[(diff,a['nargs'],a['frame_bytes'])]+=1
   if diff==22+8*a['nargs']: ok+=1
   else: bad+=1
print('22+8nargs ok',ok,'bad',bad)
# diff as function of nargs
byn=collections.defaultdict(collections.Counter)
for (diff,n,fr),c in dist.items(): byn[n][diff]+=c
for n in sorted(byn): print('nargs',n,sorted(byn[n].items()))
