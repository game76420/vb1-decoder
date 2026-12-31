#!/usr/bin/env python3
"""Param descriptor operand accesses (DESC mn) GT/INC."""
import json,collections,sys
rows=json.load(open(sys.argv[1]))
procs=[(r,p) for r in rows for p in r.get('procs',[])]
def desc_accesses(r,p):
    # operand -> mn set, only operands whose tpl word is param-like frame
    w=r['tpl_words'].get(str(p['w10'])) or []
    by=collections.defaultdict(set)
    for m,ops in zip(p['mn'],p['operands']):
        if not ops: continue
        o=ops[0]
        if o<4 or o>=0x8000: continue
        wi=(o-4)//2
        if wi>=len(w): continue
        fr=w[wi]
        if 6<=fr<=400 and fr%2==0:
            by[fr].add(m)
    return by
for label,cond in [('GT',lambda p:p['full'] and not p['event']),('INC',lambda p:not p['full'])]:
    dist=collections.defaultdict(collections.Counter); ex=collections.defaultdict(list); stats=collections.Counter()
    for r,p in procs:
        if not cond(p) or not p['frame_offsets'] or any(x is None for x in p['frame_offsets']): continue
        by=desc_accesses(r,p)
        for pos,(fr,typ,prov,byref) in enumerate(zip(p['frame_offsets'],p['types'],p['proven'],p['byref'])):
            if label=='GT' and not prov: continue
            if label=='INC' and prov: continue
            mns=tuple(sorted(by.get(fr,[])))
            stats[bool(mns)]+=1
            # non-LOCAL mn only
            nonloc=tuple(m for m in mns if 'LOCAL' not in m)
            dist[nonloc][(typ,byref) if label=='GT' else '?']+=1
            if len(ex[nonloc])<2: ex[nonloc].append((r['name'],p['name'],pos,typ,p['types'],p['types_comb']))
    print(label,'slots with desc access',stats)
    for k,v in sorted(dist.items(),key=lambda kv:-sum(kv[1].values()))[:35]:
        print(' ',sum(v.values()),k,dict(v))
        for e in ex[k][:1]: print('    ',e)
# per-mn GT
print('\nper-mn GT (non-LOCAL desc mn -> type)')
per=collections.defaultdict(collections.Counter); peri=collections.Counter()
for r,p in procs:
    if not p['frame_offsets'] or any(x is None for x in p['frame_offsets']): continue
    by=desc_accesses(r,p)
    for pos,(fr,typ,prov,byref) in enumerate(zip(p['frame_offsets'],p['types'],p['proven'],p['byref'])):
        for m in by.get(fr,[]):
            if 'LOCAL' in m: continue
            if p['full'] and not p['event'] and prov: per[m][(typ,byref)]+=1
            if not p['full'] and not prov: peri[m]+=1
for m,c in sorted(per.items(),key=lambda kv:-sum(kv[1].values())):
    print(m,dict(c),'INCslots',peri[m])
print('INC-only mn', {m:c for m,c in peri.items() if m not in per})
