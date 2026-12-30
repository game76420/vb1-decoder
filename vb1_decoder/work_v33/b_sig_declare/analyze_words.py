import json, collections
rows=json.load(open('work_v33/b_sig_declare/census_v33.json'))
procs=[p for r in rows for p in r.get('procs',[])]
for idx in range(28):
 for label,ps in [('event',[p for p in procs if p['event']]),('full_noev',[p for p in procs if p['full'] and not p['event']]),('inc',[p for p in procs if not p['full']])]:
  c=collections.Counter(p['words'][idx] if len(p['words'])>idx else None for p in ps)
  print(idx,label,'distinct',len(c),'top',c.most_common(5))
 print()
