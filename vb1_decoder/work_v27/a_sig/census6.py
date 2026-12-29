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
DET={'Single','Double','Currency','Variant','Integer'}
def raw_ops(p):
 d=collections.defaultdict(set)
 for m,ops in p['insns']:
  if m and 'LOCAL' in m and ops and ops[0]<0x8000 and m not in ('LOCAL_CLEANUP','LOAD_LOCAL_VARIANT_ADDR','STORE_LOCAL_VARIANT'):
   d[ops[0]].add(cls(m))
 return d
shared=collections.defaultdict(collections.Counter)
for p in P:
 for o in raw_ops(p): shared[(p['sample'],p['mod'])][o]+=1
def uniq_ops(p):
 d=raw_ops(p); sh=shared[(p['sample'],p['mod'])]
 return {o:v for o,v in d.items() if sh[o]==1}
def predict(p):
 n=p['nparam']
 if not n: return None
 ops=uniq_ops(p)
 if not ops: return [None]*n
 best=None
 for start in range(min(ops)-2*(n-1),min(ops)+1,2):
  pred=[None]*n; score=0
  for o,cs in ops.items():
   if start<=o<start+2*n and (o-start)%2==0:
    det=cs&DET
    if len(det)==1: pred[(o-start)//2]=next(iter(det)); score+=2
    elif det: score+=0
    else: score+=1  # accessed but ambiguous
   elif o<start: score-=3
  # prefer start=min(ops) on tie (params first)
  key=(score,-abs(start-min(ops)))
  if best is None or key>best[0]: best=(key,pred,start)
 return best[1]
# event validation
stat=collections.Counter(); conf=collections.Counter()
for p in P:
 if p['event'] and p['tp'] and (p['nparam'] or 0)>0:
  pred=predict(p)
  for t,pr in zip(p['types'],pred):
   stat['params']+=1
   if pr: stat['predicted']+=1; stat['correct' if pr==t else 'wrong']+=1; conf[(t,pr)]+=1
  if all(pred): stat['proc_full_pred']+=1; stat['proc_full_correct' if pred==p['types'] else 'proc_full_wrong']+=1
  stat['procs']+=1
print('EVENT',stat)
print('confusions',[(k,v) for k,v in conf.most_common() if k[0]!=k[1]][:15])
print('correct by type',[(k,v) for k,v in conf.most_common() if k[0]==k[1]])
# nonevent coverage
stat2=collections.Counter(); typedist=collections.Counter()
for p in P:
 if not p['event'] and (p['nparam'] or 0)>0:
  pred=predict(p); stat2['procs']+=1; stat2['params']+=len(pred)
  stat2['predicted']+=sum(1 for x in pred if x)
  if all(pred): stat2['proc_full_pred']+=1
  typedist.update(x for x in pred if x)
print('NONEVENT',stat2,typedist)
