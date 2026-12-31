#!/usr/bin/env python3
import json,collections,sys,importlib.util
rows=json.load(open(sys.argv[1]))
spec=importlib.util.spec_from_file_location('dec','work_v36/b_sig/backup_v35_decoder.py')
DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
procs=[(r,p) for r in rows for p in r.get('procs',[])]
inc=[(r,p) for r,p in procs if not p['full']]
by_desc={(r['name'],p['desc']):(r,p) for r,p in procs if p['desc'] is not None}
# call sites to inc
sites=collections.defaultdict(list)
for r,p in procs:
    ins=[{'mnemonic':m,'operands':o or []} for m,o in zip(p['mn'],p['operands'])]
    for i,(m,ops) in enumerate(zip(p['mn'],p['operands'])):
        if m in ('CALL_PROC','CALL_DESC','CALL_PROC_C') and ops and len(ops)>=2:
            tgt=by_desc.get((r['name'],ops[1]))
            if tgt and not tgt[1]['full']:
                # BOS boundary
                j=i-1
                while j>=0 and not p['mn'][j].startswith('BOS') and i-j<80: j-=1
                sites[(r['name'],ops[1])].append((p['name'],m,ops[0],p['mn'][j+1:i],p['operands'][j+1:i],
                    DEC._vb32_caller_markers(ins,i)))
print('inc with call sites',len(sites),'sites',sum(len(v) for v in sites.values()))
seg=collections.Counter()
for k,v in sites.items():
    for name,m,nargs,seq,ops,mk in v: seg[(m,nargs,len(mk),len(mk)==nargs)]+=1
print('segmentation',seg.most_common(20))
print('\n-- unsegmented / ambiguous examples')
shown=0
for (sample,desc),v in sites.items():
    tgt=by_desc[(sample,desc)][1]
    for name,m,nargs,seq,ops,mk in v:
        if len(mk)!=nargs or any(t is None for t,b in mk):
            print(sample,tgt['name'],'nparam',tgt['nparam'],'types',tgt['types'],'comb',tgt['types_comb'],'caller',name,m,'nargs',nargs,'mk',mk)
            print('  seq',list(zip(seq,ops)))
            shown+=1
            if shown>=40: break
    if shown>=40: break
print('\n-- marker disagreement procs')
for (sample,desc),v in sites.items():
    tgt=by_desc[(sample,desc)][1]
    mks=[mk for name,m,nargs,seq,ops,mk in v if len(mk)==nargs]
    if len(set(map(tuple,mks)))>1:
        print(sample,tgt['name'],tgt['types'],tgt['proven'],'mks',mks)
# no-call inc bodies
print('\n-- no-call inc body stats')
nocall=[(r,p) for r,p in inc if not p['call_nargs']]
print(len(nocall),collections.Counter(p['sample'] for r,p in nocall))
print('token len dist',collections.Counter(min(len(p['mn'])//10*10,100) for r,p in nocall))
for r,p in nocall[:25]:
    print(p['sample'],p['mod'],p['name'],'kind',p['kind'],'nparam',p['nparam'],'frame',p['frame'],'tile',p['tile'],'scan',p['scan'],'len',len(p['mn']),'mn',p['mn'][:20])
# LONG unprov contexts
print('\n-- LONG/FAR_DWORD/STORE unprov slot contexts')
def accesses(r,p):
    w=r['tpl_words'].get(str(p['w10'])) or []; uniq=set(p['ops_uniq']); by={}
    for i,(m,ops) in enumerate(zip(p['mn'],p['operands'])):
        if 'LOCAL' not in m or not ops or ops[0] not in uniq: continue
        if m in ('LOCAL_CLEANUP','LOAD_LOCAL_VARIANT_ADDR','STORE_LOCAL_VARIANT'): continue
        o=ops[0]
        if o<4: continue
        wi=(o-4)//2
        if wi>=len(w): continue
        fr=w[wi]
        if 6<=fr<=400 and fr%2==0:
            e=by.setdefault(fr,{'mn':set(),'occ':[]}); e['mn'].add(m); e['occ'].append(i)
    return by
for r,p in inc:
    if not p['frame_offsets'] or any(x is None for x in p['frame_offsets']): continue
    by=accesses(r,p)
    for pos,fr in enumerate(p['frame_offsets']):
        if p['proven'][pos]: continue
        e=by.get(fr)
        if e:
            print(p['sample'],p['name'],'pos',pos,'mn',sorted(e['mn']),'comb',p['types_comb'],'call',p['call_nargs'])
            for i in e['occ']:
                print('   ctx',list(zip(p['mn'][max(0,i-3):i+8],p['operands'][max(0,i-3):i+8])))
