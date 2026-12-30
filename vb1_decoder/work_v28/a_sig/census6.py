import json,collections
S=json.load(open('work_v28/a_sig/census_param_desc.json'))
P=[dict(p,sample=s['name'],ver=s['ver']) for s in S for p in s['procs']]
for p in P:
 if p['event'] and 'String' in p['types']:
  print(p['sample'],p['name'],p['event'],p['types'],'acc',[(e['op'],e['mn'],e['frames']) for e in p['acc']])
print('--- event type dist',collections.Counter(t for p in P if p['event'] for t in p['types']))
# tile procs: gap vs access inherent size, call nargs match
def frame(e):
 f=[x for x in e['frames'] if x is not None]
 return f[0] if f and len(set(f))==1 else None
def params(p):
 out={}
 for e in p['acc']:
  fr=frame(e)
  if fr is not None and 6<=fr<=400 and fr%2==0 and e['shared']==1: out.setdefault(fr,[]).append(e)
 return out
INH={'LOAD_LOCAL_INT':2,'LOAD_LOCAL_INT_B':2,'STORE_LOCAL_INT':2,'LOAD_LOCAL_ADDR_B':2,
 'LOAD_LOCAL_SINGLE_B':4,'STORE_LOCAL_SINGLE_C':4,'LOAD_LOCAL_VARIANT_C':4,'LOAD_LOCAL_TYPED':16,'STORE_LOCAL_VARIANT_B':16}
stat=collections.Counter(); combos=collections.Counter()
for p in P:
 if not p['event'] and (p['w7hi'] or 0)>0:
  pa=params(p); offs=sorted(pa); total=p['w7hi']*2
  if not offs or offs[0]!=6: continue
  slots={fr:((offs[i+1] if i+1<len(offs) else 6+total)-fr) for i,fr in enumerate(offs)}
  if not all(s in (2,4,8,16) for s in slots.values()): continue
  stat['tile']+=1
  ok=True
  for fr in offs:
   mn={m for e in pa[fr] for m in e['mn']}
   inh={INH.get(m,4) for m in mn}
   if inh!={slots[fr]}: ok=False
  stat['gap_eq_inherent' if ok else 'gap_ne_inherent']+=1
  cn=p['call_nargs'] or []
  stat['call_match' if cn==[len(offs)] else ('call_none' if not cn else 'call_mismatch')]+=1
  if ok and cn and cn!=[len(offs)]:
   combos[(p['sample'],p['name'],len(offs),tuple(cn),p['w7hi'])]+=1
print(stat); print(combos.most_common(10))
