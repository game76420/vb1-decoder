import json, collections
rows=json.load(open('../../work_v23/d_declare/census_after.json'))
tot=collections.Counter(); examples=[]
for r in rows:
    if r['ver']==1 or not r.get('declare_pool'): continue
    pool=r['declare_pool']; start=pool['pool_start']
    funcs=[rec for rec in pool['records'] if not rec['is_dll']]
    dlls=[rec for rec in pool['records'] if rec['is_dll']]
    ext=r.get('ext_descriptors') or []
    byw23=collections.defaultdict(list)
    for e in ext: byw23[e['w23']].append(e)
    matched=0; dup=0
    for rec in funcs:
        sym=90+rec['off']-start
        if sym in byw23:
            matched+=1
            if len(byw23[sym])>1: dup+=1
        else:
            examples.append((r['name'],rec['name'],sym))
    ext_matched=sum(1 for e in ext if any(90+rec['off']-start==e['w23'] for rec in funcs))
    # dll w20
    dll_syms={90+rec['off']-start for rec in dlls}
    w20_ok=sum(1 for e in ext if e['w20'] in dll_syms)
    tot['samples']+=1; tot['funcs']+=len(funcs); tot['func_matched']+=matched
    tot['ext']+=len(ext); tot['ext_matched']+=ext_matched; tot['dup_func']+=dup
    tot['w20_dll']+=w20_ok
    if matched!=len(funcs) or ext_matched!=len(ext):
        print(r['ver'],r['name'],'funcs',len(funcs),'matched',matched,'ext',len(ext),'ext_matched',ext_matched,'w20dll',w20_ok)
print(tot)
print('unmatched func examples',examples[:30],len(examples))
