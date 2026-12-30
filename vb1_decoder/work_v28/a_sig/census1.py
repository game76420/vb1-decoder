import json,collections
P=json.load(open('work_v27/a_sig/procs_mainblind.json'))
c=collections.Counter(m for p in P for m,ops in p['insns'] if m and ('DECL' in m or 'DIM_' in m))
print(c.most_common(30))
# examples decl in nonevent n>0
n=0
for p in P:
 d=[(m,ops) for m,ops in p['insns'] if m and ('DECL' in m or 'DIM_' in m)]
 if d and not p['event'] and (p['nparam'] or 0)>0 and n<10:
  n+=1; print(p['sample'],p['name'],'n',p['nparam'],'decl',d[:8],'first',[m for m,o in p['insns'][:12]])
# words correlation event types
for wi in range(28):
 vals=collections.defaultdict(collections.Counter)
 for p in P:
  if p['event'] and p['tp'] and p['words']:
   vals[p['words'][wi]][tuple(p['types'])]+=1
 # purity
 tot=sum(sum(v.values()) for v in vals.values()); pure=sum(max(v.values()) for v in vals.values())
 print('word',wi,'distinct',len(vals),'purity',round(pure/tot,3) if tot else None)
