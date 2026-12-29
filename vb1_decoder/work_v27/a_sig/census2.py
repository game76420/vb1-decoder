import json,collections
P=json.load(open('work_v27/a_sig/procs_mainblind.json'))
def acc(p):
 return [(m,tuple(ops)) for m,ops in p['insns'] if m and 'LOCAL' in m and ops]
agg=collections.Counter()
for p in P:
 if p['event'] and p['tp'] and (p['nparam'] or 0)>0:
  a=acc(p); deref=sorted({o[0] for m,o in a if 'DEREF' in m}); allo=sorted({o[0] for m,o in a})
  agg[(p['event'],tuple(p['types']),len(deref),len(allo))]+=1
for k,v in agg.most_common(40): print(v,k)
print('--- operand ranges by mnemonic (top)')
bym=collections.defaultdict(list)
for p in P:
 for m,ops in p['insns']:
  if m and 'LOCAL' in m and ops: bym[m].append(ops[0])
for m,v in sorted(bym.items(),key=lambda kv:-len(kv[1]))[:25]:
 print(m,len(v),'min',min(v),'max',max(v),'distinct',len(set(v)),'common',collections.Counter(v).most_common(5))
print('--- examples KeyPress / MouseDown / Unload local accesses')
shown=collections.Counter()
for p in P:
 if p['event'] in ('KeyPress','MouseDown','Unload','DragDrop') and shown[p['event']]<4:
  a=acc(p)
  if a:
   shown[p['event']]+=1
   print(p['sample'],p['name'],p['types'],'acc',collections.Counter(a).most_common(12))
print('--- nonevent n=1 examples')
n=0
for p in P:
 if not p['event'] and p['nparam']==1 and n<8:
  a=acc(p); n+=1
  print(p['sample'],p['name'],p['kind'],'acc',collections.Counter(a).most_common(12),'first20',[m for m,o in p['insns'][:20]])
