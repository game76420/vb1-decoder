import json, collections, sys, importlib.util
sys.path.insert(0,"work_v35/b_sig")
from scan2_proto import scan2
s=importlib.util.spec_from_file_location("dec","work_v35/b_sig/backup_v34_decoder.py")
DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
rows=json.load(open("work_v35/b_sig/census_v35.json"))
ARRAY_ELEM={"LOAD_ARRAY_ELEM_INT":"Integer","STORE_ARRAY_ELEM_INT_DEREF":"Integer","LOAD_ARRAY_ELEM_INT_DEREF":"Integer","STORE_ARRAY_ELEM_M":"Integer","LOAD_ARRAY_ELEM_SINGLE":"Single","STORE_ARRAY_ELEM_SINGLE":"Single","STORE_ARRAY_SINGLE_ELEM":"Single","STORE_ARRAY_ELEM_V":"Single","STORE_ARRAY_ELEM_STRING":"String","STORE_ARRAY_ELEM_P":"String","STORE_ARRAY_STRING":"String","LOAD_ARRAY_ELEM_VARIANT":"Variant","STORE_ARRAY_ELEM_VARIANT":"Variant"}
gain=[]; partial=[]
for r in rows:
    procs=r.get("procs",[]); groups=collections.OrderedDict()
    for p in procs: groups.setdefault(p["w10"],[]).append(p)
    for w10,items in groups.items():
        words=r["tpl_words"].get(str(w10)) or []
        if not words: continue
        ranges=[]
        for p in items:
            ops=[o for o in p["ops_uniq"] if o>=4]
            ranges.append(((min(ops)-4)//2,(max(ops)-4)//2) if ops else None)
        for i,p in enumerate(items):
            if p["full"] or not p["frame"] or p["event"]: continue
            lo=0
            for k in range(i-1,-1,-1):
                if ranges[k]: lo=ranges[k][1]+1; break
            hi=len(words)
            for k in range(i+1,len(items)):
                if ranges[k]: hi=ranges[k][0]; break
            anchors=[]; access={}; by_frame={}
            uniq=set(p["ops_uniq"])
            for idx,(m,ops) in enumerate(zip(p["mn"],p["operands"])):
                if "LOCAL" in m and ops and ops[0] in uniq and ops[0]>=4:
                    wi=(ops[0]-4)//2
                    if wi<len(words) and 6<=words[wi]<=400 and words[wi]%2==0:
                        anchors.append((wi,words[wi])); access.setdefault(wi,set()).add(m)
                        e=by_frame.setdefault(words[wi],{"mn":set(),"nexts":set(),"nexts4":set()})
                        e["mn"].add(m)
                        if idx+1<len(p["mn"]): e["nexts"].add(p["mn"][idx+1])
                        for kk in range(idx+1,min(len(p["mn"]),idx+5)):
                            if p["mn"][kk].startswith(("BOS","CALL")): break
                            e["nexts4"].add(p["mn"][kk])
            array_access={}
            for m,ops in zip(p["mn"],p["operands"]):
                if "ARRAY" in m and ops and len(ops)>=2 and ops[1]>=4:
                    wi=(ops[1]-4)//2
                    if wi<len(words): array_access.setdefault(wi,set()).add(m)
            call=p["call_nargs"][0] if len(p["call_nargs"])==1 else None
            npv=p["nparam"] if p["np"] else None
            cands=scan2(words,lo,hi,p["frame"],sorted(set(anchors)),access,call,npv,array_access)
            if len(cands)!=1: continue
            (frames,slots,tags),pos=next(iter(cands.items()))
            types=[]
            for fr,slot,tag,wi in zip(frames,slots,tags,pos):
                t=None
                if tag in ("variant","variant_placeholder"):
                    t=("Variant",slot==4)
                elif tag and tag.startswith("array"):
                    ets={ARRAY_ELEM[m] for m in array_access.get(wi,[]) if m in ARRAY_ELEM}
                    if len(ets)==1: t=(next(iter(ets))+"()",True)
                if t is None:
                    e=by_frame.get(fr)
                    if e: t=DEC._vb28_classify_param(e["mn"],slot,e["nexts"],e["nexts4"])
                types.append(t)
            if all(types): gain.append((p["sample"],p["name"],types,tags))
            else: partial.append((p["sample"],p["name"],types,tags,p["types_comb"]))
print("full gain est",len(gain))
for g in gain: print(g)
print("partial unique scan",len(partial))
