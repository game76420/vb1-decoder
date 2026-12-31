#!/usr/bin/env python3
"""GT context determinism for unproven param slots. Census json arg.
Static only. GT = full procs proven slots; INC = incomplete unproven slots."""
import json, collections, sys
rows=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'work_v35/b_sig/census_v35.json'))
def accesses(r,p):
    w=r['tpl_words'].get(str(p['w10'])) or []
    uniq=set(p['ops_uniq']); by={}
    for i,(m,ops) in enumerate(zip(p['mn'],p['operands'])):
        if 'LOCAL' not in m or not ops or ops[0] not in uniq: continue
        if m in ('LOCAL_CLEANUP','LOAD_LOCAL_VARIANT_ADDR','STORE_LOCAL_VARIANT'): continue
        o=ops[0]
        if o<4: continue
        wi=(o-4)//2
        if wi>=len(w): continue
        fr=w[wi]
        if not (6<=fr<=400 and fr%2==0): continue
        e=by.setdefault(fr,{'mn':set(),'occ':[]})
        e['mn'].add(m); e['occ'].append(i)
    return by
gt=[]; inc=[]
for r in rows:
    for p in r.get('procs',[]):
        if not p['frame_offsets'] or any(x is None for x in p['frame_offsets']): continue
        by=accesses(r,p)
        for pos,(fr,typ,prov,byref) in enumerate(zip(p['frame_offsets'],p['types'],p['proven'],p['byref'])):
            e=by.get(fr)
            rec=(r,p,pos,fr,typ,byref,e)
            (gt if prov else inc).append(rec)
print('GT slots',len(gt),'INC unprov slots(with frame)',len(inc))
print('INC mn sets',collections.Counter(tuple(sorted(e['mn'])) if e else None for *_,e in inc).most_common(20))
print('GT mn sets top',collections.Counter(tuple(sorted(e['mn'])) if e else None for *_,e in gt).most_common(20))
# For each mn-set in INC, GT type distribution for same mn-set
for mnset,cnt in collections.Counter(tuple(sorted(e['mn'])) if e else None for *_,e in inc).most_common(12):
    dist=collections.Counter((typ,byref) for r,p,pos,fr,typ,byref,e in gt if (tuple(sorted(e['mn'])) if e else None)==mnset)
    print('MNSET',cnt,mnset,'GT',dist.most_common(8))
# LONG-only: next mnemonic determinism (occurrence level + slot level all-occ same next class)
for label,data in [('GT',gt),('INC',inc)]:
    sub=[x for x in data if x[6] and x[6]['mn']=={'LOAD_LOCAL_LONG'}]
    print(label,'LONG-only slots',len(sub), collections.Counter((x[4],x[5]) for x in sub) if label=='GT' else '')
    byn=collections.defaultdict(collections.Counter)
    for r,p,pos,fr,typ,byref,e in sub:
        for i in e['occ']:
            nxt=p['mn'][i+1] if i+1<len(p['mn']) else 'END'
            byn[nxt][typ if label=='GT' else '?']+=1
    for n,c in sorted(byn.items(),key=lambda kv:-sum(kv[1].values()))[:40]:
        print(' ',label,'next',n,dict(c))
# next-2 / next-3 sequences for LONG-only GT vs INC frequency
for L in (2,3):
    byn=collections.defaultdict(collections.Counter); incn=collections.Counter()
    for r,p,pos,fr,typ,byref,e in gt:
        if not e or e['mn']!={'LOAD_LOCAL_LONG'}: continue
        for i in e['occ']: byn[tuple(p['mn'][i+1:i+1+L])][typ]+=1
    for r,p,pos,fr,typ,byref,e in inc:
        if not e or e['mn']!={'LOAD_LOCAL_LONG'}: continue
        for i in e['occ']: incn[tuple(p['mn'][i+1:i+1+L])]+=1
    print(f'--- seq L={L} INC occ with GT-pure seq (n>=3)')
    tot=0
    for seq,c in incn.most_common(30):
        g=byn.get(seq,collections.Counter())
        print(' INC',c,seq,'GT',dict(g))
    pure=sum(c for seq,c in incn.items() if sum(byn.get(seq,{}).values())>=3 and len(byn[seq])==1)
    print(' pure occ',pure,'/',sum(incn.values()))
