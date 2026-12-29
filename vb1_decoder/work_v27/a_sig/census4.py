import json,collections
P=json.load(open('work_v27/a_sig/procs_mainblind.json'))
# call sites by (sample,target desc)
calls=collections.defaultdict(list)
for p in P:
 for m,ops in p['insns']:
  if m and m.startswith('CALL_PROC') and len(ops)>=2:
   calls[(p['sample'],ops[1])].append((p['name'],ops[0]))
for p in P:
 x=p['words'][7]>>8
 if x%2==1 or x>64:
  acc=sorted({ops[0] for m,ops in p['insns'] if m and 'LOCAL' in m and ops and ops[0]<0x8000})
  print(p['sample'],p['mod'],p['name'],p['kind'],p['ret'],'x',x,'nparam',p['nparam'],'calls',calls.get((p['sample'],p['desc'])),'w0,w3,w4,w5',p['words'][0],p['words'][3],p['words'][4],p['words'][5],'ninsn',len(p['insns']),'local_ops',acc[:14],'first',[m for m,o in p['insns'][:14]])
print('--- even x call mismatch')
for p in P:
 x=p['words'][7]>>8; cs=calls.get((p['sample'],p['desc']),[])
 na={c[1] for c in cs}
 if x%2==0 and x<=64 and na and na!={x//2}:
  print(p['sample'],p['name'],p['event'],p['types'],'x',x,'callnargs',na,'ncalls',len(cs))
