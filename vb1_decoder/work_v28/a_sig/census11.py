import json,collections
S=json.load(open('work_v28/a_sig/census_param_desc.json'))
mods=collections.Counter(); ex=[]
for s in S:
 seen={}
 for p in s['procs']: seen[(p['mod'],p['seg'],p['md'])]=p['ntpl']
 for (mod,seg,md),ntpl in seen.items():
  mods[ntpl]+=1
  if ntpl==0: ex.append((s['name'],mod,seg,md))
print('modules ntpl',mods); print(ex[:40],len(ex))
# nonevent w7>0 by ntpl and tile status already: 282 no tpl
