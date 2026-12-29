import json,collections
exec(open('work_v27/a_sig/census6.py').read().split("# event validation")[0])
def strong(p):
 n=p['nparam']; ops=uniq_ops(p)
 if not n or len(ops)!=n: return None
 os_=sorted(ops)
 if any(os_[i+1]-os_[i]!=2 for i in range(n-1)): return None
 pred=[]
 for o in os_:
  det=ops[o]&DET
  if len(det)!=1: return None
  pred.append(next(iter(det)))
 return pred
for label,cond in [('event',lambda p:p['event'] and p['tp']),('nonevent',lambda p:not p['event'])]:
 stat=collections.Counter(); conf=collections.Counter()
 for p in P:
  if cond(p) and (p['nparam'] or 0)>0:
   stat['procs']+=1; pred=strong(p)
   if pred:
    stat['strong']+=1
    if label=='event':
     stat['correct' if pred==p['types'] else 'wrong']+=1
     for t,pr in zip(p['types'],pred): conf[(t,pr)]+=1
 print(label,stat,conf.most_common(12))
