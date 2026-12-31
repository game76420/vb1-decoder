#!/usr/bin/env python3
import json,collections,sys,importlib.util
rows=json.load(open(sys.argv[1]))
spec=importlib.util.spec_from_file_location('dec','work_v36/b_sig/vb1_decoder.py')
DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
for label,cond in [('GT',lambda p:p['full'] and not p['event']),('INC',lambda p:not p['full'])]:
    stats=collections.Counter(); dist=collections.defaultdict(collections.Counter); ex=[]
    for r in rows:
        for p in r.get('procs',[]):
            if not cond(p) or not p['frame_offsets'] or any(x is None for x in p['frame_offsets']): continue
            w=r['tpl_words'].get(str(p['w10'])) or []
            byop=collections.defaultdict(set)
            for i,(m,ops) in enumerate(zip(p['mn'],p['operands'])):
                if not ops or ops[0]<4 or ops[0]>=0x8000 or 'DESC' not in m: continue
                nxt=p['mn'][i+1] if i+1<len(p['mn']) else ''
                byop[ops[0]].add((m,nxt))
            # operand -> frame
            opframe={}
            for o in byop:
                wi=(o-4)//2
                if wi<len(w): opframe[o]=w[wi]
            for pos,(fr,typ,prov,byref) in enumerate(zip(p['frame_offsets'],p['types'],p['proven'],p['byref'])):
                if label=='GT' and not prov: continue
                if label=='INC' and prov: continue
                cand=[o for o,f in opframe.items() if f==fr]
                if len(cand)!=1:
                    stats[('cand',len(cand))]+=1; continue
                cls=DEC._vb36_desc_classify(byop[cand[0]])
                stats[('cls',bool(cls))]+=1
                if cls:
                    dist[cls][(typ,byref) if label=='GT' else (r['name'],p['name'],pos)]+=1
    print(label,stats)
    for k,v in dist.items(): print(' ',k,dict(v) if label=='GT' else list(v))
