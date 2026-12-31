#!/usr/bin/env python3
import json,collections,sys,importlib.util
rows=json.load(open(sys.argv[1]))
spec=importlib.util.spec_from_file_location('dec','work_v36/b_sig/backup_v35_decoder.py')
DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
procs=[(r,p) for r in rows for p in r.get('procs',[])]
by_desc={(r['name'],p['desc']):(r,p) for r,p in procs if p['desc'] is not None}
segw={}
for r in rows:
    for p in r.get('procs',[]): segw.setdefault((r['name'],p['seg']),p['w10'])
def tag_low(r,seg,off):
    w=r['tpl_words'].get(str(segw.get((r['name'],seg)))) or []
    wi=(off-4)//2
    if 0<=wi+2<len(w) and w[wi+1] in (1,2,3):
        return w[wi+2]&0xff, w[wi:wi+3]
    return None,None
sites=[]
for r,p in procs:
    ins=[{'mnemonic':m,'operands':o or []} for m,o in zip(p['mn'],p['operands'])]
    for i,(m,ops) in enumerate(zip(p['mn'],p['operands'])):
        if m in ('CALL_PROC','CALL_DESC','CALL_PROC_C') and ops and len(ops)>=2 and ops[0]>0:
            tgt=by_desc.get((r['name'],ops[1]))
            if not tgt: continue
            j=i-1
            while j>=0 and not p['mn'][j].startswith('BOS') and i-j<80: j-=1
            sites.append((r,p,tgt[1],m,ops[0],list(zip(p['mn'][j+1:i],p['operands'][j+1:i])),
                          DEC._vb32_caller_markers(ins,i)))
ADDR={'LOAD_ARRAY_ELEM_ADDR_B','LOAD_ARRAY_ELEM_ADDR','LOAD_DESC_REF','LOAD_LOCAL_ADDR_C',
      'LOAD_GLOBAL_ADDR_C','LOAD_LOCAL_ADDR','LOAD_DESC_ADDR'}
for label,cond in [('GT',lambda p:p['full'] and not p['event']),('INC',lambda p:not p['full'])]:
    dist=collections.defaultdict(collections.Counter); ex=collections.defaultdict(list)
    perproc=collections.defaultdict(set)
    for r,p,tgt,m,nargs,seq,mk in sites:
        if not cond(tgt) or tgt['nparam']!=nargs: continue
        addr=[(mm,oo) for mm,oo in seq if mm in ADDR]
        if len(addr)!=nargs: continue
        for pos,(mm,oo) in enumerate(addr):
            if label=='GT' and not tgt['proven'][pos]: continue
            if label=='INC' and tgt['proven'][pos]: continue
            off=oo[1] if mm.startswith('LOAD_ARRAY') and len(oo)>=2 else oo[0]
            tl,words=tag_low(r,p['seg'],off)
            key=(mm,tl)
            dist[key][(tgt['types'][pos],tgt['byref'][pos]) if label=='GT' else '?']+=1
            perproc[(r['name'],tgt['name'],pos)].add(key)
            if len(ex[key])<2: ex[key].append((r['name'],tgt['name'],pos,tgt['types'],tgt['types_comb'],p['name'],mm,oo,words))
    print(label,'addr tag')
    for k,v in sorted(dist.items(),key=lambda kv:-sum(kv[1].values())):
        print(' ',sum(v.values()),k,dict(v))
        for e in ex[k]: print('    ',e)
    print(label,'per-proc slots',len(perproc))
    for k,v in sorted(perproc.items()):
        if label=='INC': print('   ',k,sorted(v,key=str))
