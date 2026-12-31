#!/usr/bin/env python3
"""154分類 + 通用證據候選 GT 驗證。用法 analyze_classify.py census.json
靜態分析，不執行樣本。"""
import json, collections, sys, importlib.util
rows=json.load(open(sys.argv[1]))
spec=importlib.util.spec_from_file_location('dec','work_v36/b_sig/backup_v35_decoder.py')
DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)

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

def slots_of(p):
    fos=p['frame_offsets']
    if not fos or any(x is None for x in fos) or not p['frame']: return None
    return [p['frame']-(fos[0]-6)]+[fos[k-1]-fos[k] for k in range(1,len(fos))]

procs=[(r,p) for r in rows for p in r.get('procs',[])]
inc=[(r,p) for r,p in procs if not p['full']]
full=[(r,p) for r,p in procs if p['full']]
print('procs',len(procs),'full',len(full),'inc',len(inc))
print('inc sample',collections.Counter(p['sample'] for r,p in inc))
print('inc np/tile/scan/event',collections.Counter((p['np'],p['tile'],p['scan'],bool(p['event'])) for r,p in inc))
print('inc call_nargs empty',sum(1 for r,p in inc if not p['call_nargs']))
# slot-level classification
cat=collections.Counter(); examples=collections.defaultdict(list)
for r,p in inc:
    by=accesses(r,p); sl=slots_of(p)
    if sl is None:
        cat[('no_frame_offsets',p['np'],p['nparam'],p['frame'],tuple(p['call_nargs']))]+=1
        if len(examples['noframe'])<15: examples['noframe'].append((p['sample'],p['name'],p['nparam'],p['frame'],p['call_nargs'],p['types'],p['proven'],sorted(by.keys()),p['types_comb']))
        continue
    for pos,(fr,typ,prov,byref,slot) in enumerate(zip(p['frame_offsets'],p['types'],p['proven'],p['byref'],sl)):
        if prov: continue
        e=by.get(fr)
        key=('unprov_slot',slot,tuple(sorted(e['mn'])) if e else None)
        cat[key]+=1
        if len(examples[key])<3: examples[key].append((p['sample'],p['name'],pos,p['nparam'],p['frame'],p['call_nargs'],p['types'],p['types_comb']))
for k,v in cat.most_common(40):
    print(v,k)
    for e in examples.get(k,[])[:3]: print('   ',e)
print('noframe examples')
for e in examples['noframe']: print('   ',e)
# GT slot width -> type (tile/scan proven + event assumed slot4 check)
gtw=collections.defaultdict(collections.Counter)
for r,p in full:
    sl=slots_of(p)
    if sl:
        for typ,byref,slot,prov in zip(p['types'],p['byref'],sl,p['proven']):
            if prov: gtw[slot][(typ,byref)]+=1
print('GT proven slotwidth->type', {k:dict(v) for k,v in sorted(gtw.items())})
ev=[(r,p) for r,p in full if p['event'] and p['nparam']]
print('event full nparam>0',len(ev),'frame==4n',sum(1 for r,p in ev if p['frame']==4*p['nparam']),
      collections.Counter((p['frame'],p['nparam']) for r,p in ev if p['frame']!=4*p['nparam']).most_common(5))
# caller markers reconstruction
by_desc={}
for r,p in procs:
    if p['desc'] is not None: by_desc[(r['name'],p['desc'])]=(r,p)
markers=collections.defaultdict(list); markers32=collections.defaultdict(list)
call_sites=collections.Counter()
for r,p in procs:
    ins=[{'mnemonic':m,'operands':o or []} for m,o in zip(p['mn'],p['operands'])]
    for i,(m,ops) in enumerate(zip(p['mn'],p['operands'])):
        if m in ('CALL_PROC','CALL_DESC','CALL_PROC_C') and ops and len(ops)>=2 and ops[0]>0:
            call_sites[(m,ops[0])]+=1
            mk=DEC._vb29_caller_markers(ins,i); mk32=DEC._vb32_caller_markers(ins,i)
            if len(mk)==ops[0]: markers[(r['name'],ops[1])].append(tuple(mk))
            if len(mk32)==ops[0]: markers32[(r['name'],ops[1])].append(tuple(mk32))
print('call sites',call_sites.most_common(10))
# caller strict GT: full non-event tile/scan, per slot marker unique etc (approx v35 conditions, tag unknown->plain assumed if mn not variant/array)
def caller_eval(data,label):
    stats=collections.Counter(); dist=collections.defaultdict(collections.Counter)
    for r,p in data:
        if p['event'] or not p['tile'] or not p['nparam']: continue
        sl=slots_of(p)
        if not sl: continue
        mks=markers32.get((r['name'],p['desc']),[])
        by=accesses(r,p)
        for pos in range(p['nparam']):
            if label=='INC' and p['proven'][pos]: continue
            if label=='GT' and not p['proven'][pos]: continue
            vals={m[pos] for m in mks if len(m)==p['nparam']}
            stats[('mks',bool(mks),len(vals))]+=1
            if len(vals)==1:
                t,b=next(iter(vals))
                e=by.get(p['frame_offsets'][pos])
                dist[(t,b,sl[pos],tuple(sorted(e['mn'])) if e else None)][(p['types'][pos],p['byref'][pos]) if label=='GT' else '?']+=1
    print(label,'caller stats',stats)
    for k,v in sorted(dist.items(),key=lambda kv:-sum(kv[1].values()))[:30]:
        print(' ',label,k,dict(v))
caller_eval(full,'GT'); caller_eval(inc,'INC')
# INC with call_nargs but no segmented markers
print('INC call but no markers32',[(p['sample'],p['name'],p['call_nargs'],p['nparam'],p['tile']) for r,p in inc if p['call_nargs'] and not markers32.get((r['name'],p['desc']))][:20])
print('INC no call but markers32',sum(1 for r,p in inc if not p['call_nargs'] and markers32.get((r['name'],p['desc']))))
# forwarding GT/INC (v34 logic simplified, occurrence level)
def fwd_eval(data,label):
    stats=collections.Counter(); dist=collections.defaultdict(collections.Counter)
    for r,p in data:
        if not p['nparam'] or not p['frame_offsets'] or any(x is None for x in p['frame_offsets']): continue
        w=r['tpl_words'].get(str(p['w10'])) or []
        for k,(m,ops) in enumerate(zip(p['mn'],p['operands'])):
            if m!='LOAD_LOCAL_LONG' or not ops or ops[0]<4: continue
            wi=(ops[0]-4)//2
            if wi>=len(w): continue
            fr=w[wi]
            if fr not in p['frame_offsets']: continue
            pos=p['frame_offsets'].index(fr)
            if label=='GT' and not p['proven'][pos]: continue
            if label=='INC' and p['proven'][pos]: continue
            j=k+1; loads=0
            while j<len(p['mn']) and j<=k+12 and p['mn'][j] in ('LOAD_LOCAL_LONG','LOAD_GLOBAL_ADDR','LOAD_GLOBAL_ADDR_B','LOAD_DESC_ADDR','PUSH_0B','PUSH_1','PUSH_2','STORE_LOCAL_ADDR','LOAD_GLOBAL_INT_DEREF','LOAD_LOCAL_INT_B','PUSH_IMM16','TAG_INT','ARG_FRAME_STORE_C'):
                if p['mn'][j].startswith(('LOAD_LOCAL_LONG','LOAD_GLOBAL_ADDR')): loads+=1
                j+=1
            if j>=len(p['mn']) or p['mn'][j] not in ('CALL_PROC','CALL_DESC','CALL_PROC_C'): continue
            cops=p['operands'][j]
            if not cops or len(cops)<2: continue
            nargs,target=cops[0],cops[1]
            tgt=by_desc.get((r['name'],target))
            if not tgt: stats['no_target']+=1; continue
            cp=tgt[1]
            if loads+1==nargs: argpos=nargs-1-loads
            elif nargs==1: argpos=0
            else: stats['pos_ambig']+=1; continue
            if argpos>=len(cp['types']): stats['argpos_oob']+=1; continue
            if not cp['proven'][argpos]: stats['callee_unprov']+=1; continue
            stats['hit']+=1
            dist[(cp['types'][argpos],cp['byref'][argpos])][(p['types'][pos],p['byref'][pos]) if label=='GT' else (p['sample'],p['name'],pos)]+=1
    print(label,'fwd',stats)
    for k,v in dist.items(): print(' ',label,'callee',k,dict(v) if label=='GT' else list(v)[:10], 'n=',sum(v.values()))
fwd_eval(full,'GT'); fwd_eval(inc,'INC')
# event GT access shapes: frame offsets slot4 assumed, verify access frames subset
evdist=collections.defaultdict(collections.Counter); evinc=collections.Counter()
for r,p in ev:
    if p['frame']!=4*p['nparam']: continue
    by=accesses(r,p)
    for pos,(typ,byref) in enumerate(zip(p['types'],p['byref'])):
        fr=6+4*(p['nparam']-1-pos); e=by.get(fr)
        evdist[tuple(sorted(e['mn'])) if e else None][(typ,byref)]+=1
print('EVENT GT mnset->type')
for k,v in sorted(evdist.items(),key=lambda kv:-sum(kv[1].values()))[:25]: print(' ',k,dict(v))
