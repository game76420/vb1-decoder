#!/usr/bin/env python3
import json,collections,sys,importlib.util
rows=json.load(open(sys.argv[1]))
spec=importlib.util.spec_from_file_location('dec','work_v36/b_sig/backup_v35_decoder.py')
DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
procs=[(r,p) for r in rows for p in r.get('procs',[])]
by_desc={(r['name'],p['desc']):(r,p) for r,p in procs if p['desc'] is not None}
# descriptor access index per (sample,seg): offset -> mn set (operand0 for LOCAL/DESC, operand1 for ARRAY)
desc_mn=collections.defaultdict(collections.Counter)
for r,p in procs:
    for m,ops in zip(p['mn'],p['operands']):
        if not ops: continue
        if 'ARRAY' in m and len(ops)>=2:
            desc_mn[(r['name'],p['seg'],ops[1])][m]+=1
        elif ('LOCAL' in m or 'DESC' in m or 'GLOBAL' in m) and ops[0]<0x8000:
            desc_mn[(r['name'],p['seg'],ops[0])][m]+=1
ELEM=DEC._VB35_ARRAY_ELEM
def resolve_array(sample,seg,off):
    types={ELEM[m] for m in desc_mn.get((sample,seg,off),{}) if m in ELEM}
    return types
def resolve_desc(sample,seg,off):
    mns=set(desc_mn.get((sample,seg,off),{}))
    types=set()
    # typed local accesses
    clsmap=[({'LOAD_LOCAL_SINGLE_B','STORE_LOCAL_SINGLE_C'},'Single'),
            ({'LOAD_LOCAL_DOUBLE_B','STORE_LOCAL_DOUBLE_C','LOAD_LOCAL_DOUBLE','STORE_LOCAL_DOUBLE'},'Double'),
            ({'LOAD_LOCAL_VARIANT_C','LOAD_LOCAL_TYPED','STORE_LOCAL_VARIANT_B'},'Variant'),
            ({'LOAD_LOCAL_DESC_FAR','LOAD_LOCAL_STRING_B','LOAD_FAR_OBJECT_LOCAL'},'Object'),
            ({'LOAD_LOCAL_FAR','LOAD_LOCAL_STRING_DEREF','STORE_LOCAL_WORD_C'},'Integer'),
            ({'LOAD_LOCAL_INT','LOAD_LOCAL_INT_B','STORE_LOCAL_INT','STORE_LOCAL_INT_C'},'Integer')]
    for s,t in clsmap:
        if mns & s: types.add(t)
    return types,mns
# caller sites with seq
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
# 1. marker relax: typed markers agree, ambiguous ignored
for label,cond in [('GT',lambda p:p['full'] and not p['event']),('INC',lambda p:not p['full'])]:
    per=collections.defaultdict(list)
    for r,p,tgt,m,nargs,seq,mk in sites:
        if cond(tgt) and len(mk)==nargs and tgt['nparam']==nargs:
            per[(r['name'],tgt['desc'])].append(mk)
    stats=collections.Counter(); dist=collections.defaultdict(collections.Counter)
    for (sample,desc),mks in per.items():
        tgt=by_desc[(sample,desc)][1]
        for pos in range(tgt['nparam'] or 0):
            if label=='GT' and not tgt['proven'][pos]: continue
            if label=='INC' and tgt['proven'][pos]: continue
            vals={mk[pos] for mk in mks}
            typed={v for v in vals if v[0]}
            if len(typed)==1 and (None,None) in vals:
                stats['relax_candidate']+=1
                t,b=next(iter(typed))
                dist[(t,b)][(tgt['types'][pos],tgt['byref'][pos]) if label=='GT' else (sample,tgt['name'],pos)]+=1
            elif len(typed)>1: stats['typed_disagree']+=1
    print(label,'marker-relax',stats)
    for k,v in dist.items(): print(' ',k,dict(v) if label=='GT' else list(v))
# 2. single-arg / segmented seq last-arg patterns: resolve descriptor markers
# General: seq arg markers in order = instructions in seq that are addr/ref loads;
# validate when count==nargs
ADDR_MN={'LOAD_ARRAY_ELEM_ADDR_B','LOAD_ARRAY_ELEM_ADDR','LOAD_DESC_REF','LOAD_LOCAL_ADDR_C',
         'LOAD_GLOBAL_ADDR_C','LOAD_LOCAL_ADDR_B','LOAD_LOCAL_ADDR','LOAD_GLOBAL_ADDR',
         'LOAD_GLOBAL_ADDR_B','LOAD_DESC_ADDR','PUSH_LOCAL_ADDR','STORE_LOCAL_ADDR',
         'LOAD_DESC_FARREF','ARG_FRAME_STORE'}
for label,cond in [('GT',lambda p:p['full'] and not p['event']),('INC',lambda p:not p['full'])]:
    stats=collections.Counter(); dist=collections.defaultdict(collections.Counter); ex=collections.defaultdict(list)
    for r,p,tgt,m,nargs,seq,mk in sites:
        if not cond(tgt) or tgt['nparam']!=nargs: continue
        addr=[(mm,oo) for mm,oo in seq if mm in ADDR_MN]
        # only when addr count==nargs (each arg is addr/ref) - pure case
        if len(addr)!=nargs: continue
        for pos,(mm,oo) in enumerate(addr):
            if label=='GT' and not tgt['proven'][pos]: continue
            if label=='INC' and tgt['proven'][pos]: continue
            if mm in ('LOAD_ARRAY_ELEM_ADDR_B','LOAD_ARRAY_ELEM_ADDR'):
                types=resolve_array(r['name'],p['seg'],oo[1] if len(oo)>=2 else None)
                key=(mm,tuple(sorted(types)))
            elif mm in ('LOAD_DESC_REF','LOAD_LOCAL_ADDR_C','LOAD_GLOBAL_ADDR_C','LOAD_LOCAL_ADDR','LOAD_DESC_ADDR'):
                types,mns=resolve_desc(r['name'],p['seg'],oo[0])
                key=(mm,tuple(sorted(types)))
            else:
                continue
            stats[key]+=1
            dist[key][(tgt['types'][pos],tgt['byref'][pos]) if label=='GT' else '?']+=1
            if len(ex[key])<3: ex[key].append((r['name'],tgt['name'],pos,tgt['types'],tgt['types_comb'],p['name'],mm,oo))
    print(label,'addr-resolve pure sites')
    for k,v in sorted(stats.items(),key=lambda kv:-kv[1]):
        print(' ',v,k,dict(dist[k]))
        for e in ex[k][:2]: print('    ',e)
# 3. array descriptor tag vs elem type
tagdist=collections.defaultdict(collections.Counter)
for (sample,seg,off),cnt in desc_mn.items():
    types={ELEM[m] for m in cnt if m in ELEM}
    if len(types)!=1: continue
    # find tpl words for a proc in seg
    # (skip: need w10; approximate via rows)
for r in rows:
    # map seg->w10 from procs
    segw={}
    for p in r.get('procs',[]):
        if p['w10'] is not None: segw.setdefault(p['seg'],p['w10'])
    for (sample,seg,off),cnt in list(desc_mn.items()):
        if sample!=r['name']: continue
        types={ELEM[m] for m in cnt if m in ELEM}
        if len(types)!=1: continue
        w=r['tpl_words'].get(str(segw.get(seg))) or []
        wi=(off-4)//2
        if 0<=wi+2<len(w):
            tagdist[w[wi+2]][next(iter(types))]+=1
print('array desc tag word+2 -> elem type', {k:dict(v) for k,v in sorted(tagdist.items()) if sum(v.values())>=2})
