import json, collections
rows=json.load(open('../../work_v23/d_declare/census_after.json'))
ok=bad=0; badex=[]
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
   dll=dll_by_sym.get(a['w20'],'')
   # base guess 13+len(dll) ; dll names like 'gdi.' len4 ->17? earlier GDI base16 with len3
   for base in (12+len(dll),13+len(dll),14+len(dll)):
       pass
   pred=(diff-(12+len(dll)))//8
   if pred==a['nargs'] and (diff-(12+len(dll)))%8 in (0,2,4,6): ok+=1
   else: bad+=1; badex.append((r['name'],a['w23'],dll,diff,a['nargs'],pred))
print('pred ok',ok,'bad',bad,badex[:20])
# distribution residual diff-8n by dll len
res=collections.Counter()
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
   dll=dll_by_sym.get(a['w20'],'')
   res[(len(dll),diff-8*a['nargs'])]+=1
for k in sorted(res): print(k,res[k])
