import json,collections
S=json.load(open('work_v28/a_sig/census_param_desc.json'))
P=[dict(p,sample=s['name'],ver=s['ver']) for s in S for p in s['procs']]
old=json.load(open('work_v27/a_sig/procs_mainblind.json'))
ins={(p['sample'],p['mod'],p['name']):p['insns'] for p in old}
def frame(e):
 f=[x for x in e['frames'] if x is not None]
 return f[0] if f and len(set(f))==1 else None
for target in ('LOAD_LOCAL_FAR','LOAD_LOCAL_LONG'):
 ctx=collections.Counter(); seq2=collections.Counter()
 for p in P:
  ops={e['op'] for e in p['acc'] if target in e['mn'] and frame(e) is not None and 6<=frame(e)<=400 and e['shared']==1}
  seq=ins.get((p['sample'],p['mod'],p['name'])) or []
  for i,(m,o) in enumerate(seq):
   if m==target and o and o[0] in ops:
    nxt=seq[i+1][0] if i+1<len(seq) else None
    nxt2=seq[i+2][0] if i+2<len(seq) else None
    ctx[nxt]+=1; seq2[(nxt,nxt2)]+=1
 print(target,'next',ctx.most_common(30))
 print(target,'next2',seq2.most_common(20))
