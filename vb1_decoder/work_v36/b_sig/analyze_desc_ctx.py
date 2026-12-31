#!/usr/bin/env python3
import json,collections,sys
rows=json.load(open(sys.argv[1]))
procs=[(r,p) for r in rows for p in r.get('procs',[])]
def occ(r,p):
    w=r['tpl_words'].get(str(p['w10'])) or []
    by=collections.defaultdict(list)
    for i,(m,ops) in enumerate(zip(p['mn'],p['operands'])):
        if not ops: continue
        o=ops[0]
        if o<4 or o>=0x8000: continue
        wi=(o-4)//2
        if wi>=len(w): continue
        fr=w[wi]
        if 6<=fr<=400 and fr%2==0: by[fr].append(i)
    return by
for target in ('LOAD_DESC_C','STORE_DESC_STRING_C','LOAD_DESC_CURRENCY_B','STORE_DESC_STRING'):
    print('====',target)
    for label,cond in [('GT',lambda p:p['full'] and not p['event']),('INC',lambda p:not p['full'])]:
        byn=collections.defaultdict(collections.Counter); slotctx={}
        for r,p in procs:
            if not cond(p) or not p['frame_offsets'] or any(x is None for x in p['frame_offsets']): continue
            by=occ(r,p)
            for pos,(fr,typ,prov,byref) in enumerate(zip(p['frame_offsets'],p['types'],p['proven'],p['byref'])):
                if label=='GT' and not prov: continue
                if label=='INC' and prov: continue
                idxs=[i for i in by.get(fr,[]) if p['mn'][i]==target]
                if not idxs: continue
                nexts=tuple(sorted({p['mn'][i+1] if i+1<len(p['mn']) else 'END' for i in idxs}))
                slotctx[(r['name'],p['name'],pos)]=(typ,nexts,p['types_comb'])
                for i in idxs:
                    nxt=p['mn'][i+1] if i+1<len(p['mn']) else 'END'
                    byn[nxt][typ if label=='GT' else '?']+=1
                    # next non-type-push
                    j=i+1
                    while j<len(p['mn']) and p['mn'][j].startswith('PUSH_TYPE'): j+=1
                    byn['>'+(p['mn'][j] if j<len(p['mn']) else 'END')][typ if label=='GT' else '?']+=1
        print(label,'slots',len(slotctx))
        for n,c in sorted(byn.items(),key=lambda kv:-sum(kv[1].values()))[:35]:
            print(' ',n,dict(c))
        if label=='INC':
            for k,v in list(slotctx.items())[:15]: print('   ',k,v)
