import json,collections
S=json.load(open('work_v28/a_sig/census_param_desc.json'))
P=[dict(p,sample=s['name'],ver=s['ver']) for s in S for p in s['procs']]
old=json.load(open('work_v27/a_sig/procs_mainblind.json'))
ins={(p['sample'],p['mod'],p['name']):p['insns'] for p in old}
def frame(e):
 f=[x for x in e['frames'] if x is not None]
 return f[0] if f and len(set(f))==1 else None
def params(p):
 out={}
 for e in p['acc']:
  fr=frame(e)
  if fr is not None and 6<=fr<=400 and fr%2==0 and e['shared']==1: out.setdefault(fr,[]).append(e)
 return out
# context after param access: event ground truth
ctx=collections.Counter(); ctx2=collections.Counter()
for p in P:
 if p['event'] and p['tp'] and p['types']:
  pa=params(p); n=len(p['types']); exp={6+4*(n-1-i):p['types'][i] for i in range(n)}
  op2type={e['op']:exp[fr] for fr,es in pa.items() if fr in exp for e in es}
  seq=ins.get((p['sample'],p['mod'],p['name'])) or []
  for i,(m,ops) in enumerate(seq):
   if ops and ops[0] in op2type and m and 'LOCAL' in m:
    nxt=seq[i+1][0] if i+1<len(seq) else None
    ctx[(op2type[ops[0]],m,nxt)]+=1
for k,v in ctx.most_common(45): print(v,k)
print('--- nonevent tile_full param access contexts')
ctx3=collections.Counter(); procs_tile=0
for p in P:
 if not p['event'] and (p['w7hi'] or 0)>0:
  pa=params(p); offs=sorted(pa); total=p['w7hi']*2
  if not offs or offs[0]!=6: continue
  slots={fr:((offs[i+1] if i+1<len(offs) else 6+total)-fr) for i,fr in enumerate(offs)}
  if not all(s in (2,4,8,16) for s in slots.values()): continue
  procs_tile+=1
  op2slot={e['op']:slots[fr] for fr,es in pa.items() for e in es}
  seq=ins.get((p['sample'],p['mod'],p['name'])) or []
  for i,(m,ops) in enumerate(seq):
   if ops and ops[0] in op2slot and m and 'LOCAL' in m:
    nxt=seq[i+1][0] if i+1<len(seq) else None
    prv=seq[i-1][0] if i>0 else None
    ctx3[(op2slot[ops[0]],m,nxt)]+=1
print('tile procs',procs_tile)
for k,v in ctx3.most_common(60): print(v,k)
