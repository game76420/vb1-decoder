import json,collections
P=json.load(open('work_v27/a_sig/procs_mainblind.json'))
def cls(m):
 if 'STRING_DEREF' in m or m=='STORE_LOCAL_WORD_C': return 'WordDeref'
 if 'SINGLE' in m: return 'Single'
 if 'DOUBLE' in m: return 'Double'
 if 'CURRENCY' in m: return 'Currency'
 if 'LONG' in m: return 'Long'
 if 'VARIANT' in m: return 'Variant'
 if 'STRING' in m: return 'String'
 if 'INT' in m: return 'Integer'
 if 'TYPED' in m: return 'Typed'
 if 'FAR' in m: return 'Far'
 if 'ADDR' in m: return 'Addr'
 if 'DESC' in m: return 'Desc'
 return m
def raw_ops(p):
 d=collections.defaultdict(set)
 for m,ops in p['insns']:
  if m and 'LOCAL' in m and ops and ops[0]<0x8000 and m not in ('LOCAL_CLEANUP','LOAD_LOCAL_VARIANT_ADDR','STORE_LOCAL_VARIANT'):
   d[ops[0]].add(cls(m))
 return d
# shared operands per (sample,mod)
shared=collections.defaultdict(collections.Counter)
for p in P:
 for o in raw_ops(p): shared[(p['sample'],p['mod'])][o]+=1
def uniq_ops(p):
 d=raw_ops(p); sh=shared[(p['sample'],p['mod'])]
 return [(o,sorted(v)) for o,v in sorted(d.items()) if sh[o]==1]
def match(t,cs):
 return t in cs or ('WordDeref' in cs and t in ('Integer','String','Object')) or ('Far' in cs and t in ('Object','String','Integer')) or ('String' in cs and t in ('Object','Integer')) or ('Typed' in cs)
stat=collections.Counter(); ex=[]
for p in P:
 if p['event'] and p['tp'] and (p['nparam'] or 0)>0:
  ops=uniq_ops(p); types=p['types']
  stat[('nops>=n',len(ops)>=len(types))]+=1
  if len(ops)>=len(types):
   ok=all(match(t,cs) for t,cs in zip(types,[c for o,c in ops[:len(types)]]))
   stat[('first_n_match_loose',ok)]+=1
   if not ok and len(ex)<20: ex.append((p['sample'],p['name'],types,ops[:8]))
  # spacing: first operand +2*(n-1) covers?
  if ops:
   stat[('span_exact',ops[0][0]+2*(len(types)-1)==ops[min(len(types),len(ops))-1][0] if len(ops)>=len(types) else False)]+=1
print(stat)
for e in ex: print(e)
print('--- nonevent unique ops count vs nparam')
c=collections.Counter()
for p in P:
 if not p['event'] and (p['nparam'] or 0)>0:
  ops=uniq_ops(p); c[(p['nparam'],len(ops)>=p['nparam'])]+=1
for k,v in sorted(c.items()): print(k,v)
