import json,collections,re,sys
P=json.load(open('work_v27/a_sig/procs_mainblind.json'))
print('procs',len(P),'complete',sum(1 for p in P if p['kp'] and p['np'] and p['tp']))
for p in P:
 if p['event'] and p['event'].startswith('event_idx'):
  print('EVIDX',p['sample'],p['mod'],p['name'],p['evclass'],p['evctrl'],p['evidx'],p['nparam'],p['words'])
c=collections.Counter()
for p in P:
 for m,ops in p['insns']:
  if m and 'LOCAL' in m: c[m]+=1
print('--- LOCAL mnemonics')
for k,v in c.most_common(80): print(v,k)
# typed deref vs nonderef per event type tuple
def accesses(p):
 out=[]
 for m,ops in p['insns']:
  if 'LOCAL' in m and ops: out.append((m,ops[0]))
 return out
print('--- event procs: distinct local operands count vs nparam, deref operands')
agg=collections.Counter()
for p in P:
 if p['event'] and p['tp'] and (p['nparam'] or 0)>0:
  acc=accesses(p)
  deref_ops=sorted({o for m,o in acc if 'DEREF' in m})
  all_ops=sorted({o for m,o in acc})
  agg[(p['event'],tuple(p['types']),len(deref_ops),len(all_ops))]+=1
for k,v in agg.most_common(50): print(v,k)
