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
def contexts(p,ops):
 seq=ins.get((p['sample'],p['mod'],p['name'])) or []
 nxt=set(); prv=set()
 for i,(m,o) in enumerate(seq):
  if o and o[0] in ops and m and 'LOCAL' in m:
   if i+1<len(seq): nxt.add(seq[i+1][0])
   if i>0: prv.add(seq[i-1][0])
 return nxt,prv
def classify(p,fr,es,slot):
 mn={m for e in es for m in e['mn']}; ops={e['op'] for e in es}
 nxt,prv=contexts(p,ops)
 if slot==2 and mn<={'LOAD_LOCAL_INT','LOAD_LOCAL_INT_B','STORE_LOCAL_INT','LOAD_LOCAL_ADDR_B'}: return 'Integer'
 if mn<={'LOAD_LOCAL_SINGLE_B','STORE_LOCAL_SINGLE_C'} and slot==4: return 'Single'
 if mn<={'LOAD_LOCAL_DOUBLE_B','STORE_LOCAL_DOUBLE_C','LOAD_LOCAL_DOUBLE','STORE_LOCAL_DOUBLE'}: return 'Double'
 if mn<={'LOAD_LOCAL_VARIANT_C'}: return 'Variant'
 if mn<={'LOAD_LOCAL_TYPED','STORE_LOCAL_VARIANT_B'} and slot==16: return 'Variant'
 if mn<={'LOAD_LOCAL_DESC_FAR','LOAD_LOCAL_STRING_B','LOAD_FAR_OBJECT_LOCAL'}: return 'Object'
 if mn<={'LOAD_LOCAL_STRING_DEREF','STORE_LOCAL_WORD_C'}: return 'Integer'
 if mn<={'LOAD_LOCAL_STRING_DEREF','STORE_LOCAL_WORD_C','LOAD_LOCAL_LONG'} and 'LOAD_LOCAL_STRING_DEREF' in mn: return 'Integer'
 if mn<={'LOAD_LOCAL_FAR','STORE_LOCAL_WORD_C'} and 'STORE_LOCAL_WORD_C' in mn: return 'Integer'
 if mn=={'LOAD_LOCAL_LONG'} and nxt&{'TAG_STRING','LEN_FN','STRING_CMP','UCASE_FN','LCASE_FN','TRIM_FN'}: return 'String'
 if mn=={'LOAD_LOCAL_FAR'}: return 'Integer'
 if mn=={'LOAD_LOCAL_LONG'} and nxt&{'TAG_STRING','LEN_FN','RTRIM_FN','VAL_FN','STR_CONCAT','DIR_FN','PRINT_ITEM_STRING_SEMI','PUSH_STRING_LIT'}: return 'String'
 return None
INH={'LOAD_LOCAL_INT':2,'LOAD_LOCAL_INT_B':2,'STORE_LOCAL_INT':2,'LOAD_LOCAL_ADDR_B':2,
 'LOAD_LOCAL_SINGLE_B':4,'STORE_LOCAL_SINGLE_C':4,'LOAD_LOCAL_VARIANT_C':4,'LOAD_LOCAL_TYPED':16,'STORE_LOCAL_VARIANT_B':16}
stat=collections.Counter(); unclass=collections.Counter(); typedist=collections.Counter(); examples=[]
for p in P:
 if not p['event'] and (p['w7hi'] or 0)>0:
  pa=params(p); offs=sorted(pa); total=p['w7hi']*2
  if not offs or offs[0]!=6: continue
  slots={fr:((offs[i+1] if i+1<len(offs) else 6+total)-fr) for i,fr in enumerate(offs)}
  if not all(s in (2,4,8,16) for s in slots.values()): continue
  if any({INH.get(m,4) for e in pa[fr] for m in e['mn']}!={slots[fr]} for fr in offs): continue
  stat['tile289']+=1
  types=[]
  for fr in sorted(offs,reverse=True):
   t=classify(p,fr,pa[fr],slots[fr]); types.append(t)
   if t: typedist[t]+=1
   else:
    mn=tuple(sorted({m for e in pa[fr] for m in e['mn']})); nxt,_=contexts(p,{e['op'] for e in pa[fr]})
    unclass[(slots[fr],mn,tuple(sorted(nxt))[:4])]+=1
  if all(types): stat['full_classified']+=1
  else:
   stat['partial']+=1
   if len(examples)<8: examples.append((p['sample'],p['name'],types,p['call_nargs']))
print(stat); print('types',typedist)
for k,v in unclass.most_common(25): print(v,k)
print(examples)
# event validation of classify (slot4 all)
ev=collections.Counter()
for p in P:
 if p['event'] and p['tp'] and p['types']:
  pa=params(p); n=len(p['types']); exp={6+4*(n-1-i):p['types'][i] for i in range(n)}
  for fr,es in pa.items():
   if fr in exp:
    t=classify(p,fr,es,4)
    ev[(exp[fr],t)]+=1
print('EVENT classify',ev.most_common(20))
