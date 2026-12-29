#!/usr/bin/env python3
"""簽名新證據普查：描述子 words vs 事件參數型別/ByVal（ground truth），
及參數槽存取 mnemonic vs 型別。用法 sig_census2.py quant.json"""
import collections, json, sys
q=json.load(open(sys.argv[1],encoding='utf-8'))
procs=[]
for s in q['samples']:
 for p in s.get('proc_list') or []:
  p['sample']=s['name'];p['ver']=s['ver'];procs.append(p)
ev=[p for p in procs if p['event'] and p['nparam']]
print('procs',len(procs),'event_n>0',len(ev),'nonevent_n>0',sum(1 for p in procs if not p['event'] and p['nparam']))
# words vs event type tuple / byref tuple: any word perfectly predicts?
for wi in range(28):
 for key in ('types','byref'):
  m={}
  ok=True
  for p in ev:
   if not p['words']: continue
   v=p['words'][wi]; t=tuple(p[key])
   if v in m and m[v]!=t: ok=False;break
   m[v]=t
  if ok and len(m)>1: print('word predicts',wi,key,m)
print('words distinct counts',[(wi,len(set(p['words'][wi] for p in ev if p['words']))) for wi in range(28)])
# access: smallest offsets mnemonics vs first param type
c=collections.Counter()
for p in ev:
 slots={}
 for k in p['access']:
  mn,off=k.rsplit('@',1);slots.setdefault(int(off),set()).add(mn)
 offs=sorted(slots)
 for i,t in enumerate(p['types']):
  if i<len(offs): c[(t,tuple(sorted(slots[offs[i]])))]+=1
  else: c[(t,('NO_SLOT',))]+=1
for k,v in c.most_common(40): print(v,k)
