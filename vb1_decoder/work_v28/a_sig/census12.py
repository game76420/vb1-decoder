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
n=0; mncount=collections.Counter()
for p in P:
 if not p['event'] and (p['w7hi'] or 0)>0 and not params(p):
  seq=ins.get((p['sample'],p['mod'],p['name'])) or []
  mncount.update(m for m,o in seq if m and ('DESC' in m or 'ADDR' in m or 'FAR' in m))
  if n<6:
   n+=1; print(p['sample'],p['name'],'w7hi',p['w7hi'],'call',p['call_nargs'],'acc',[(e['op'],e['mn'],e['frames'],e['shared']) for e in p['acc']][:8])
   print('  seq',[m for m,o in seq[:24]])
print(mncount.most_common(25))
# LONG residual sequences
shown=collections.Counter()
for p in P:
 seq=ins.get((p['sample'],p['mod'],p['name'])) or []
 pa=params(p); ops={e['op'] for es in pa.values() for e in es if 'LOAD_LOCAL_LONG' in e['mn']}
 for i,(m,o) in enumerate(seq):
  if m=='LOAD_LOCAL_LONG' and o and o[0] in ops and i+1<len(seq):
   nxt=seq[i+1][0]
   if nxt in ('PUSH_0B','LOAD_GLOBAL_ADDR','DECLARE_FARCALL','LOAD_LOCAL_FAR_DWORD') and shown[nxt]<2:
    shown[nxt]+=1; print('LONGSEQ',p['sample'],p['name'],seq[max(0,i-2):i+7])
