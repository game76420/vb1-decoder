import json, collections, sys
rows=json.load(open('census_v32.json')); procs=[p for r in rows for p in r['procs']]; inc=[p for p in procs if not p['full']]
MARK={"LOAD_LOCAL_VARIANT_ADDR":"String","DIM_LOCAL":"Object","DIM_LOCAL_C":"Object","SINGLE_ARG_FRAME":"Single","SINGLE_ARG_FRAME_B":"Single","DOUBLE_ARG_FRAME":"Double","STORE_LOCAL_ADDR":"Integer","ARG_FRAME_STORE":"Integer","LOAD_DESC_FARREF":"Integer","ARG_FRAME_STORE_C":"Variant","LOAD_DESC_INIT":"Variant","ARG_FRAME_CALL_B":"Variant","VARIANT_DISPATCH":"Integer",
"DOUBLE_ARG_FRAME_B":"Double","SINGLE_TO_STACK":"Single","STRING_OP":"String","LOAD_GLOBAL_VALUE":"String",
# v32 addr-typed (GT validated)
"LOAD_DESC_C":"Integer","PUSH_LOCAL_ADDR":"Integer","LOAD_ADDR":"Integer","LOAD_DESC_ADDR":"Integer","LOAD_LOCAL_ADDR":"Integer","LOAD_GLOBAL_ADDR":"String"}
ADDR=lambda m: m.startswith("LOAD_LOCAL_ADDR") or m.startswith("LOAD_GLOBAL_ADDR") or m in ("LOAD_ARRAY_ELEM_ADDR_B",)
def markers(seq):
    out=[]
    for i,m in enumerate(seq):
        if m=="ARG_FRAME_STORE_B":
            prev=seq[i-1] if i else ""
            out.append("Variant" if prev in ("PUSH_TYPE_8004","LOAD_LOCAL_TYPED") else "Long" if prev=="INT_TO_LONG" else None)
        elif m in MARK: out.append(MARK[m])
        elif ADDR(m): out.append(None)
    return out
def shape_class(mn):
    mn=set(mn)
    if mn<={"LOAD_LOCAL_SINGLE_B","STORE_LOCAL_SINGLE_C"}: return {"Single"}
    if mn<={"LOAD_LOCAL_FAR","STORE_LOCAL_WORD_C"} or mn<={"LOAD_LOCAL_STRING_DEREF","STORE_LOCAL_WORD_C"}: return {"Integer"}
    if mn=={"LOAD_LOCAL_LONG"}: return {"Integer","String","Long"}
    if mn<={"LOAD_LOCAL_DESC_FAR","LOAD_FAR_OBJECT_LOCAL","LOAD_LOCAL_STRING_B"}: return {"Object"}
    if mn=={"LOAD_LOCAL_VARIANT_C"} or mn<={"LOAD_LOCAL_TYPED","STORE_LOCAL_VARIANT_B"}: return {"Variant"}
    if mn<={"LOAD_LOCAL_DOUBLE_B"}: return {"Double"}
    if mn=={"LOAD_LOCAL_FAR_DWORD"}: return {"Long"}
    if mn<={"LOAD_LOCAL_INT","LOAD_LOCAL_INT_B","STORE_LOCAL_INT","LOAD_LOCAL_ADDR_B"}: return {"Integer"}
    return None
SHAPES={1:[("Integer",)],2:[("Integer","Integer"),("String","Integer")],3:[("Object","Single","Single"),("Integer","Integer","Integer")],4:[("Integer","Integer","Single","Single"),("Object","Single","Single","Integer"),("Integer","Object","Single","Single")],5:[("Integer","Integer","Integer","Single","Single"),("Integer","Object","Single","Single","Integer")]}
def combined(p):
    n=p['nparam']
    if not n or not p['kp']: return None
    if p['call_nargs'] and p['call_nargs']!=[n]: return None
    types=[None]*n; src=['']*n
    if p['tile']:
        for i,(t,prov) in enumerate(zip(p['types'],p['proven'])):
            if prov: types[i]=t; src[i]='tile'
        for i,prov in enumerate(p['proven']):
            if not prov:
                e=p['by_frame'].get(str(p['frame_offsets'][i]))
                if e:
                    cls=shape_class(e['mn'])
                    if cls and len(cls)==1: types[i]=next(iter(cls)); src[i]='slot'
    elif p['frame']==4*n:
        for i in range(n):
            e=p['by_frame'].get(str(6+4*(n-1-i)))
            if e:
                cls=shape_class(e['mn'])
                if cls and len(cls)==1: types[i]=next(iter(cls)); src[i]='slot'
    caller=[set() for _ in range(n)]
    for c in p['caller_seq']:
        if c['nargs']!=n: continue
        mk=markers(c['seq'])
        if len(mk)!=n: continue
        for i,t in enumerate(mk):
            if t: caller[i].add(t)
    for i in range(n):
        if len(caller[i])>1: return None
        if len(caller[i])==1:
            t=next(iter(caller[i]))
            if types[i] and types[i]!=t: return None
            if not types[i]: types[i]=t; src[i]='caller'
    if n in SHAPES and p['frame']==4*n and not p['call_nargs']:
        cand=[]
        for shape in SHAPES[n]:
            ok=True; disc=0
            for i,t in enumerate(shape):
                e=p['by_frame'].get(str(6+4*(n-1-i)))
                if not e: continue
                cls=shape_class(e['mn'])
                if not cls or t not in cls or len(cls)!=1: ok=False; break
                disc+=1
            if ok and disc>=1: cand.append(shape)
        if len(cand)==1:
            for i,t in enumerate(cand[0]):
                if types[i] and types[i]!=t: return None
                if not types[i]: types[i]=t; src[i]='shape'
    if all(types): return types,src
    return None
gains=[(p,combined(p)) for p in inc if not(p['ci'] or p['cci'] or p['cesi']) and combined(p)]
print('new',len(gains))
for p,r in gains: print(p['sample'],p['name'],r)
print('total combined inc',sum(1 for p in inc if combined(p)))
# GT validation: combined on full procs (pretend incomplete) accuracy
ok=bad=0; badex=[]
for p in procs:
    if not p['full'] or not p['nparam']: continue
    r=combined(p)
    if r:
        if r[0]==p['types']: ok+=1
        else: bad+=1; badex.append((p['sample'],p['name'],p['types'],r))
print('GT combined ok/bad',ok,bad)
for x in badex[:20]: print(x)
