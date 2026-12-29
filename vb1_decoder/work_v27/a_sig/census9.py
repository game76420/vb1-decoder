import json,collections
exec(open('work_v27/a_sig/census6.py').read().split("# event validation")[0])
mods=collections.defaultdict(list)
for idx,p in enumerate(P): mods[(p['sample'],p['mod'])].append(p)
prev_max={}
for key,lst in mods.items():
 pm=None
 for p in lst:
  prev_max[id(p)]=pm
  ops=uniq_ops(p)
  if ops: pm=max(pm or 0,max(ops))
def predict2(p):
 n=p['nparam']; ops=uniq_ops(p)
 if not n or not ops: return None,None
 lo=min(ops); pm=prev_max[id(p)]
 starts=[]
 s=lo
 while s> (pm if pm is not None else lo-2*n) and s>lo-2*n:
  starts.append(s); s-=2
 if pm is None: starts.append(lo-2*n+2)
 cands=[]
 for start in starts:
  if any(o<start for o in ops): continue
  pred=[None]*n; ok=True
  for o,cs in ops.items():
   if start<=o<start+2*n:
    if (o-start)%2: ok=False;break
    det=cs&DET
    pred[(o-start)//2]=next(iter(det)) if len(det)==1 else None
   # locals after param range: any spacing
  if ok: cands.append((start,tuple(pred)))
 # unique full determinate prediction among candidates
 full={pred for start,pred in cands if all(pred)}
 if len(full)==1: return list(next(iter(full))),'unique_full'
 return None,('cands',cands)
for label,cond in [('event',lambda p:p['event'] and p['tp']),('nonevent',lambda p:not p['event'])]:
 stat=collections.Counter(); conf=collections.Counter(); ex=[]
 for p in P:
  if cond(p) and (p['nparam'] or 0)>0:
   stat['procs']+=1; pred,why=predict2(p)
   if pred:
    stat['full_pred']+=1
    if label=='event':
     stat['correct' if pred==p['types'] else 'wrong']+=1
     for t,pr in zip(p['types'],pred): conf[(t,pr)]+=1
     if pred!=p['types'] and len(ex)<15: ex.append((p['sample'],p['name'],p['types'],pred,sorted(uniq_ops(p).items())))
 print(label,stat,conf.most_common(10))
 for e in ex: print(e)
