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
def operands(p):
 d=collections.defaultdict(set)
 for m,ops in p['insns']:
  if m and 'LOCAL' in m and ops and ops[0]<0x8000 and m not in ('LOCAL_CLEANUP','LOAD_LOCAL_VARIANT_ADDR','STORE_LOCAL_VARIANT'):
   d[ops[0]].add(cls(m))
 return [(o,sorted(v)) for o,v in sorted(d.items())]
# event validation: first n operands classes vs types
stat=collections.Counter(); examples=[]
for p in P:
 if p['event'] and p['tp'] and (p['nparam'] or 0)>0:
  ops=operands(p); types=p['types']
  first=[c for o,c in ops[:len(types)]]
  stat[('nops>=n',len(ops)>=len(types))]+=1
  # match if each type in class set or WordDeref for Integer/String/Object
  def match(t,cs):
   return t in cs or ('WordDeref' in cs and t in ('Integer','String','Object')) or ('Far' in cs and t in ('Object','String')) or ('String' in cs and t=='Object')
  if len(ops)>=len(types):
   ok=all(match(t,cs) for t,cs in zip(types,first))
   stat[('first_n_match',ok)]+=1
   if not ok and len(examples)<25: examples.append((p['sample'],p['name'],types,ops[:8]))
  stat[('exact_nops',len(ops)==len(types))]+=1
print(stat)
for e in examples: print(e)
print('--- nonevent n>0 operand count vs nparam')
c=collections.Counter()
for p in P:
 if not p['event'] and (p['nparam'] or 0)>0:
  ops=operands(p); c[(p['nparam'],len(ops)>=p['nparam'],len(ops)==p['nparam'])]+=1
for k,v in sorted(c.items()): print(k,v)
print('--- class combos for first operands nonevent n=1')
c=collections.Counter()
for p in P:
 if not p['event'] and p['nparam']==1:
  ops=operands(p); c[tuple(ops[0][1]) if ops else ('NONE',)]+=1
for k,v in c.most_common(20): print(v,k)
