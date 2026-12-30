#!/usr/bin/env python3
import json, collections, os
D=os.path.dirname(__file__)
samples=json.load(open(os.path.join(D,'census_calls.json')))
# sig samples
sig=[s for s in samples if s.get('in_sig')]
print('sig samples',len(sig),'procs',sum(len(s['procs']) for s in sig))
# calls grouped
for label, filt in [('user',lambda c:not c['is_ext']),('ext',lambda c:c['is_ext'])]:
    cs=[c for s in sig for c in s['calls'] if filt(c)]
    print(label,len(cs),collections.Counter(c['status'] for c in cs))
    print(' nargs dist',collections.Counter(c['nargs'] for c in cs).most_common(10))
# per proc incomplete
def complete(p):
    return p['kp'] and p['np'] and p['tp']
inc=[]
for s in sig:
    bydesc={}
    for c in s['calls']:
        if not c['is_ext']:
            bydesc.setdefault(c['desc'],[]).append(c)
    for p in s['procs']:
        p['_sample']=s['name']; p['_calls']=bydesc.get(p['desc'],[])
        if not complete(p):
            inc.append(p)
print('incomplete',len(inc))
print('inc with calls',sum(1 for p in inc if p['_calls']),
      'with unique-solved calls',sum(1 for p in inc if any(c['status']=='unique' for c in p['_calls'])))
print('inc call count dist',collections.Counter(min(len(p['_calls']),5) for p in inc))
print('inc tile',collections.Counter(p['tile'] for p in inc))
print('inc kp/np/tp',collections.Counter((p['kp'],p['np'],p['tp']) for p in inc))
# check solved structure example
for s in sig:
    for c in s['calls']:
        if not c['is_ext'] and c['status']=='unique' and c['nargs']>=2:
            print('example call',s['name'],c); break
    else: continue
    break
# complete procs validation setup: caller kinds vs types
# solved format inspect keys
keys=collections.Counter()
for s in sig:
    for c in s['calls']:
        if isinstance(c['solved'],dict): keys.update(c['solved'].keys())
        elif isinstance(c['solved'],list): keys['list']+=1
print('solved keys',keys)
# frame vs w7hi
for p in inc[:5]:
    print(p['_sample'],p['mod'],p['name'],'words',p['words'],'nparam',p['nparam'],'types',p['types'],'byref',p['byref'],'proven',p['param_proven'],'call_nargs',p['call_nargs'],'calls',[(c['nargs'],c['frame'],c['status'],c['solved']) for c in p['_calls'][:3]])
