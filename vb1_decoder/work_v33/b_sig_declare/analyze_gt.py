import json, collections
rows=json.load(open('work_v33/b_sig_declare/census_v33.json'))
procs=[p for r in rows for p in r.get('procs',[])]
# GT slots: (sample,name,pos,type,byref,mn,nexts,ctxs,all_acc)
slots=[]
for p in procs:
 if not p['full']: continue
 n=len(p['types'])
 if p['event']:
  if p['frame']!=4*n: continue
  offs=[6+4*(n-1-i) for i in range(n)]
 else:
  offs=p['frame_offsets']
  if len(offs)!=n or any(o is None for o in offs): continue
 for i,(t,b,fr) in enumerate(zip(p['types'],p['byref'],offs)):
  ent=p['by_frame'].get(str(fr))
  if ent: slots.append(dict(sample=p['sample'],name=p['name'],event=p['event'],pos=i,type=t,byref=b,mn=tuple(ent['mn']),nexts=tuple(ent['nexts']),acc=p['all_acc'].get(str(fr),[])))
print('GT slots',len(slots),collections.Counter(s['type'] for s in slots))
print('\n mn by type')
for mn in sorted({s['mn'] for s in slots}):
 print(mn,dict(collections.Counter(s['type'] for s in slots if s['mn']==mn)))
print('\n LONG-only mn: next by type')
for nx in sorted({n for s in slots if s['mn']==('LOAD_LOCAL_LONG',) for n in s['nexts']}):
 print(nx,dict(collections.Counter(s['type'] for s in slots if s['mn']==('LOAD_LOCAL_LONG',) and nx in s['nexts'])))
print('\n LONG ctx patterns (acc ctx list) by type, top')
pat=collections.defaultdict(collections.Counter)
for s in slots:
 if s['mn']==('LOAD_LOCAL_LONG',):
  for a in s['acc']:
   if a['mn']=='LOAD_LOCAL_LONG': pat[tuple(a['ctx'])][s['type']]+=1
for k,c in sorted(pat.items(),key=lambda kv:-sum(kv[1].values()))[:40]: print(k,dict(c))
# incomplete unclassified LONG ctx
inc=[p for p in procs if not p['full']]
pat2=collections.Counter()
for p in inc:
 for fr,ent in p['by_frame'].items():
  if ent['mn']==['LOAD_LOCAL_LONG']:
   pr=[pr for pr,o in zip(p['proven'],p['frame_offsets']) if str(o)==fr]
   if pr and not pr[0]:
    for a in p['all_acc'].get(fr,[]):
     if a['mn']=='LOAD_LOCAL_LONG': pat2[tuple(a['ctx'])]+=1
print('\n inc LONG ctx top')
for k,v in pat2.most_common(40): print(k,v)
json.dump(slots,open('work_v33/b_sig_declare/gt_slots.json','w'),ensure_ascii=False)
