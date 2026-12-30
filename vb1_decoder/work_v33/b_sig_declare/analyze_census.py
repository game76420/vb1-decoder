import json, collections
rows=json.load(open('work_v33/b_sig_declare/census_v33.json'))
procs=[p for r in rows for p in r.get('procs',[])]
print('procs',len(procs),'full',sum(p['full'] for p in procs))
# GT: full procs, param frame offsets descending = params order. by_frame mn/nexts
# frame_offsets in census? yes
gt_next=collections.defaultdict(collections.Counter)  # (mn tuple,next)->type
gt_mn=collections.defaultdict(collections.Counter)
for p in procs:
 if not p['full']: continue
 offs=p['frame_offsets']
 if len(offs)!=len(p['types']) or any(o is None for o in offs): continue
 for t,fr in zip(p['types'],offs):
  ent=p['by_frame'].get(str(fr))
  if not ent: continue
  gt_mn[tuple(ent['mn'])][t]+=1
  for nx in ent['nexts']: gt_next[(tuple(ent['mn']),nx)][t]+=1
print('\n-- GT mn sets --')
for mn,c in sorted(gt_mn.items(),key=lambda kv:-sum(kv[1].values())):
 print(mn,dict(c))
print('\n-- LONG nexts GT --')
for (mn,nx),c in sorted(gt_next.items()):
 if mn==('LOAD_LOCAL_LONG',): print(nx,dict(c))
print('\n-- FAR_DWORD nexts GT --')
for (mn,nx),c in sorted(gt_next.items()):
 if 'LOAD_LOCAL_FAR_DWORD' in mn: print(mn,nx,dict(c))
# incomplete tile partial unclassified nexts
inc=[p for p in procs if not p['full']]
print('\n-- inc tile unclassified slot nexts --')
cnt=collections.Counter()
for p in inc:
 if not p['tile']: continue
 for fr,ent in p['by_frame'].items():
  if ent['mn'] in (['LOAD_LOCAL_LONG'],['LOAD_LOCAL_FAR_DWORD']):
   # proven? find param with frame_offset
   pr=[(t,pr) for t,pr,o in zip(p['types'],p['proven'],p['frame_offsets']) if str(o)==fr]
   if pr and not pr[0][1]:
    for nx in ent['nexts']: cnt[(ent['mn'][0],nx)]+=1
for k,v in cnt.most_common(): print(k,v)
# slot mismatch/gap details
print('\n-- inc non-tile with access: frame/nparam/call/by_frame keys --')
c2=collections.Counter()
for p in inc:
 if p['tile'] or not p['by_frame']: continue
 frs=tuple(sorted(int(x) for x in p['by_frame']))
 c2[(p['frame'],p['nparam'],tuple(p['call_nargs'] or []),frs)]+=1
for k,v in c2.most_common(40): print(k,v)
print('\n-- inc no_access frame/nparam/call --')
c3=collections.Counter((p['frame'],p['nparam'],tuple(p['call_nargs'] or []),p['kind']) for p in inc if not p['by_frame'])
for k,v in c3.most_common(30): print(k,v)
