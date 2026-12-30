import json, collections, sys, importlib.util
sys.path.insert(0,"work_v35/b_sig")
from scan2_proto import scan2
s=importlib.util.spec_from_file_location("dec","work_v35/b_sig/backup_v34_decoder.py")
DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
rows=json.load(open("work_v35/b_sig/census_v35.json"))
SLOT_OK={("Integer",True):4,("String",False):4,("Single",False):4,("Object",None):4,("Variant",True):4,("Long",False):4,("Integer",False):2}
for mincalls in (1,2,3):
    gain=[]; slots=0
    for r in rows:
        procs=r.get("procs",[])
        if not procs: continue
        markers=collections.defaultdict(list)
        for p in procs:
            ins=[{"mnemonic":m,"operands":ops} for m,ops in zip(p["mn"],p["operands"])]
            for i,insn in enumerate(ins):
                m=insn["mnemonic"] or ""; ops=insn["operands"] or []
                if m in ("CALL_PROC","CALL_DESC") and len(ops)>=2 and ops[0]>0:
                    mk=DEC._vb32_caller_markers(ins,i)
                    if len(mk)==ops[0]: markers[ops[1]].append(tuple(mk))
        groups=collections.OrderedDict()
        for p in procs: groups.setdefault(p["w10"],[]).append(p)
        for w10,items in groups.items():
            words=r["tpl_words"].get(str(w10)) or []
            if not words: continue
            ranges=[]
            for p in items:
                ops=[o for o in p["ops_uniq"] if o>=4]
                ranges.append(((min(ops)-4)//2,(max(ops)-4)//2) if ops else None)
            for i,p in enumerate(items):
                if p["full"] or p["event"] or not p["frame"] or not p["nparam"]: continue
                mks=markers.get(p["desc"],[])
                if len(mks)<mincalls: continue
                lo=0
                for k in range(i-1,-1,-1):
                    if ranges[k]: lo=ranges[k][1]+1; break
                hi=len(words)
                for k in range(i+1,len(items)):
                    if ranges[k]: hi=ranges[k][0]; break
                anchors=[]; access={}
                uniq=set(p["ops_uniq"])
                for m,ops in zip(p["mn"],p["operands"]):
                    if "LOCAL" in m and ops and ops[0] in uniq and ops[0]>=4:
                        wi=(ops[0]-4)//2
                        if wi<len(words) and 6<=words[wi]<=400 and words[wi]%2==0:
                            anchors.append((wi,words[wi])); access.setdefault(wi,set()).add(m)
                array_access={}
                for m,ops in zip(p["mn"],p["operands"]):
                    if "ARRAY" in m and ops and len(ops)>=2 and ops[1]>=4:
                        wi=(ops[1]-4)//2
                        if wi<len(words): array_access.setdefault(wi,set()).add(m)
                call=p["call_nargs"][0] if len(p["call_nargs"])==1 else None
                npv=p["nparam"] if p["np"] else None
                cands=scan2(words,lo,hi,p["frame"],sorted(set(anchors)),access,call,npv,array_access)
                if len(cands)!=1: continue
                (frames,slotw,tags),pos=next(iter(cands.items()))
                if len(frames)!=p["nparam"]: continue
                covered=[]
                for idx in range(p["nparam"]):
                    if idx<len(p["proven"]) and p["proven"][idx]: continue
                    vals={m[idx] for m in mks if len(m)==p["nparam"]}
                    if len(vals)!=1: continue
                    t,b=next(iter(vals))
                    if not t: continue
                    if SLOT_OK.get((t,b))!=slotw[idx]: continue
                    if tags[idx] is not None: continue
                    # access consistency: LONG/none for Integer/String/Long/Object; Single access/none; Variant access/none
                    mn=access.get(pos[idx],set())
                    if t=="Single" and mn and not mn<={"LOAD_LOCAL_SINGLE_B","STORE_LOCAL_SINGLE_C"}: continue
                    if t=="Variant" and mn and not mn<={"LOAD_LOCAL_VARIANT_C"}: continue
                    if t in ("Integer","String","Long","Object") and mn and not mn<={"LOAD_LOCAL_LONG","LOAD_LOCAL_FAR_DWORD"}: continue
                    covered.append(idx)
                un=[j for j,x in enumerate(p["proven"]) if not x]
                slots+=len(covered)
                if un and all(j in covered for j in un):
                    gain.append((p["sample"],p["name"],len(mks)))
    print("mincalls",mincalls,"full gain",len(gain),"slots",slots)
    if mincalls==1:
        for g in gain: print(g)
