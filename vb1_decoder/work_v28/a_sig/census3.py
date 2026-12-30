import json,collections
S=json.load(open('work_v28/a_sig/census_param_desc.json'))
P=[dict(p,sample=s['name'],ver=s['ver']) for s in S for p in s['procs']]
print('ntpl dist',collections.Counter(p['ntpl'] for p in P))
print('ntpl nonevent n>0',collections.Counter(p['ntpl'] for p in P if not p['event'] and (p['w7hi'] or 0)>0))
def frame(p,e):
 f=[x for x in e['frames'] if x is not None]
 if not f or len(set(f))!=1: return None
 return f[0]
def params(p):
 out={}
 for e in p['acc']:
  fr=frame(p,e)
  if fr is not None and 6<=fr<=400 and fr%2==0 and e['shared']==1:
   out.setdefault(fr,[]).append(e)
 return out
# event validation
stat=collections.Counter(); conf=collections.Counter(); ex=[]
for p in P:
 if p['event'] and p['tp'] and p['types']:
  pa=params(p); stat['event_procs']+=1
  # expected frame offsets: slot4 each, last param bp+6
  n=len(p['types']); exp={6+4*(n-1-i):p['types'][i] for i in range(n)}
  stat['w7hi_eq_2n' if p['w7hi']==2*n else 'w7hi_ne_2n']+=1
  for fr,es in pa.items():
   mn=tuple(sorted({m for e in es for m in e['mn']}))
   if fr in exp: conf[(exp[fr],mn)]+=1; stat['param_desc_matched']+=1
   else:
    stat['param_desc_unmatched_frame']+=1
    if len(ex)<15: ex.append((p['sample'],p['name'],p['types'],'w7hi',p['w7hi'],'fr',fr,mn,'exp',exp))
  stat['accessed_params']+=len([fr for fr in pa if fr in exp]); stat['total_params']+=n
print('EVENT',stat)
for k,v in conf.most_common(40): print(v,k)
for e in ex: print('EX',e)
# nonevent tiling
stat2=collections.Counter(); slotconf=collections.Counter(); ex2=[]
for p in P:
 if not p['event'] and (p['w7hi'] or 0)>0:
  stat2['procs']+=1; pa=params(p)
  offs=sorted(pa)
  total=p['w7hi']*2
  if not offs: stat2['no_param_desc']+=1; continue
  if offs[0]!=6: stat2['min_ne_6']+=1
  # slots: gap to next offset; top slot = 6+total-maxoff
  slots={}
  for i,fr in enumerate(offs):
   nxt=offs[i+1] if i+1<len(offs) else 6+total
   slots[fr]=nxt-fr
  if offs[0]==6 and all(s in (2,4,8,16) for s in slots.values()) and offs[-1]+slots[offs[-1]]==6+total:
   stat2['tile_full']+=1
   for fr in offs:
    mn=tuple(sorted({m for e in pa[fr] for m in e['mn']}))
    slotconf[(slots[fr],mn)]+=1
  else:
   stat2['tile_partial']+=1
   if len(ex2)<10: ex2.append((p['sample'],p['name'],'w7hi',p['w7hi'],'nparam',p['nparam'],'call',p['call_nargs'],'offs',offs,'slots',slots))
print('NONEVENT',stat2)
for k,v in slotconf.most_common(50): print(v,k)
for e in ex2: print('EX2',e)
