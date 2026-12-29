import json, collections
rows=json.load(open('../../work_v23/d_declare/census_after.json'))
# identity map for name len
recs=[]
for r in rows:
 if r['ver']==1 or not r.get('declare_pool'): continue
 pool=r['declare_pool']; start=pool['pool_start']
 name_by_sym={90+rec['off']-start:rec['name'] for rec in pool['records']}
 bymod=collections.defaultdict(list)
 for e in r['ext_descriptors']: bymod[e['w10_module_base']].append(e)
 for mod,es in bymod.items():
  es.sort(key=lambda e:e['w12'])
  for a,b in zip(es,es[1:]):
   if a['nargs'] is None: continue
   recs.append((b['w12']-a['w12'],a['nargs'],a['frame_bytes'],name_by_sym.get(a['w23']),r['name']))
for formula_name,f in [
 ('diff-(20+8n)',lambda d,n,fr,nm: d-(20+8*n)),
 ('diff-(12+8n+frame)',lambda d,n,fr,nm: d-(12+8*n+fr) if fr is not None else None),
 ('diff-(16+6n+frame)',lambda d,n,fr,nm: d-(16+6*n+fr) if fr is not None else None),
 ('diff-(18+8n)',lambda d,n,fr,nm: d-(18+8*n)),
]:
 c=collections.Counter(f(*x[:3],x[3]) for x in recs if f(*x[:3],x[3]) is not None and x[0]<300)
 print(formula_name,sorted(c.items())[:20])
# maybe diff = 14 + sum arg record sizes; arg record 8 + type extra?
# check diff vs n and frame jointly
c=collections.Counter((n,fr,d) for d,n,fr,nm,s in recs if d<300)
for n in range(7):
 print('n',n,sorted([(fr,d,cnt) for (nn,fr,d),cnt in c.items() if nn==n]))
