#!/usr/bin/env python3
"""v38 B GT census 2: forwarding/marker/array-addr/contexts (sig34, fast)."""
import json, collections, os, ast
HERE=os.path.dirname(os.path.abspath(__file__))
data=json.load(open(os.path.join(HERE,"census_sig34.json")))

def tpl_of(s,proc):
    return s["debug"]["templates"].get(str(proc["w10"])) or []
def frame_of(tpl,op):
    if op is None or not (4<=op<0x8000): return None
    i=(op-4)//2
    return tpl[i] if i<len(tpl) else None
def param_index(proc,fr):
    for j,p in enumerate(proc["params"]):
        if p.get("frame_offset")==fr: return j
    return None

# --- D: LOAD_DESC_C caller marker sites: operand frame class vs callee type
# replicate marker segmentation approx: statement before call, markers list
MARKERS={"LOAD_LOCAL_VARIANT_ADDR":("String",False),"DIM_LOCAL":("Object",None),
"DIM_LOCAL_C":("Object",None),"SINGLE_ARG_FRAME":("Single",False),
"SINGLE_ARG_FRAME_B":("Single",False),"DOUBLE_ARG_FRAME":("Double",False),
"STORE_LOCAL_ADDR":("Integer",True),"ARG_FRAME_STORE":("Integer",True),
"LOAD_DESC_FARREF":("Integer",True),"ARG_FRAME_STORE_C":("Variant",True),
"LOAD_DESC_INIT":("Variant",True),"ARG_FRAME_CALL_B":("Variant",True),
"VARIANT_DISPATCH":("Integer",False),"DOUBLE_ARG_FRAME_B":("Double",None),
"SINGLE_TO_STACK":("Single",False),"STRING_OP":("String",False),
"LOAD_GLOBAL_VALUE":("String",False),"LOAD_DESC_C":("Integer",True),
"PUSH_LOCAL_ADDR":("Integer",True),"LOAD_ADDR":("Integer",True),
"LOAD_DESC_ADDR":("Integer",True),"LOAD_LOCAL_ADDR":("Integer",True),
"LOAD_GLOBAL_ADDR":("String",False)}
def marker_seq(insns,idx):
    seq=[]
    for j in range(idx-1,max(-1,idx-80),-1):
        if insns[j][0].startswith("BOS"): break
        seq.append(insns[j])
    seq.reverse(); out=[]
    for i,(mn,ops,tok) in enumerate(seq):
        if mn=="ARG_FRAME_STORE_B":
            prev=seq[i-1][0] if i else ""
            if prev in ("PUSH_TYPE_8004","LOAD_LOCAL_TYPED"): out.append((mn,ops,("Variant",False)))
            elif prev=="INT_TO_LONG": out.append((mn,ops,("Long",False)))
            else: out.append((mn,ops,(None,None)))
        elif mn in MARKERS: out.append((mn,ops,MARKERS[mn]))
        elif mn.startswith("LOAD_LOCAL_ADDR") or mn.startswith("LOAD_GLOBAL_ADDR") or mn=="LOAD_ARRAY_ELEM_ADDR_B":
            out.append((mn,ops,(None,None)))
    return out

desc_c_marker=collections.Counter(); desc_c_examples=[]
fwd_desc=collections.Counter(); fwd_examples=[]
array_addr=collections.Counter()
for s in data:
    im={ast.literal_eval(k):v for k,v in s["debug"]["indirect_map"].items()}
    owner={int(k):tuple(v) for k,v in s["debug"]["desc_owner"].items()}
    by_key={(p["seg"],p["idx"]):p for p in s["debug"]["procs"]}
    for proc in s["debug"]["procs"]:
        tpl=tpl_of(s,proc); insns=proc["insns"]
        for i,(mn,ops,tok) in enumerate(insns):
            if not mn.startswith("CALL") or len(ops)<2: continue
            tgt=ops[1] if ops[1] in owner else im.get((proc["seg"],ops[1]))
            if tgt not in owner: continue
            callee=by_key.get(owner[tgt])
            if not callee or callee["sig"].get("nparam")!=ops[0]: continue
            mks=marker_seq(insns,i)
            if len(mks)!=ops[0]: continue
            for pos,(mmn,mops,mval) in enumerate(mks):
                cp=callee["params"][pos] if pos<len(callee["params"]) else {}
                if mmn=="LOAD_DESC_C":
                    fr=frame_of(tpl,mops[0] if mops else None)
                    pj=param_index(proc,fr)
                    cls="caller_param" if pj is not None else f"frame={fr}"
                    key=(cls,cp.get("type") if cp.get("proven") else "unproven",
                         cp.get("byref") if cp.get("proven") else None)
                    desc_c_marker[key]+=1
                    if pj is not None and len(desc_c_examples)<30:
                        caller_p=proc["params"][pj]
                        desc_c_examples.append((s["name"],proc["label"],pj+1,
                            caller_p.get("type"),caller_p.get("proven"),
                            "->",callee["label"],pos+1,cp.get("type"),cp.get("proven")))
                    # forwarding equality GT
                    if pj is not None:
                        caller_p=proc["params"][pj]
                        if caller_p.get("proven") and cp.get("proven"):
                            fwd_desc[(caller_p["type"],caller_p["byref"],cp["type"],cp["byref"])]+=1
                        elif cp.get("proven") and not caller_p.get("proven"):
                            fwd_examples.append((s["name"],proc["label"],pj+1,"->",callee["label"],pos+1,cp["type"],cp["byref"]))
                if mmn=="LOAD_ARRAY_ELEM_ADDR_B":
                    # tag from template at operand1
                    tag=None
                    if len(mops)>=2:
                        wi=(mops[1]-4)//2
                        if 0<=wi+2<len(tpl): tag=tpl[wi+2]&0xFF
                    array_addr[(tag,cp.get("type") if cp.get("proven") else "unproven")]+=1
print("LOAD_DESC_C marker sites by operand class/callee proven type:")
for k,v in desc_c_marker.most_common(): print(" ",k,v)
print("caller_param forwarding examples:")
for e in desc_c_examples: print(" ",e)
print("forwarding both-proven equality:",dict(fwd_desc))
print("forwarding callee-proven caller-unproven sites:")
for e in fwd_examples: print(" ",e)
print("array elem addr marker tag vs callee type:",dict(array_addr))

# --- B/H: desc access lookahead patterns on proven slots
pats=collections.Counter(); unp=collections.defaultdict(list)
for s in data:
    for proc in s["debug"]["procs"]:
        if not proc["sig"].get("param_desc_tile"): continue
        tpl=tpl_of(s,proc); insns=proc["insns"]
        seen=set()
        for i,(mn,ops,tok) in enumerate(insns):
            if not ops: continue
            fr=frame_of(tpl,ops[0]); pj=param_index(proc,fr)
            if pj is None: continue
            nxt=[insns[k][0] if k<len(insns) else "" for k in (i+1,i+2)]
            pat=None
            if mn=="LOAD_DESC_C" and nxt[0]=="LOAD_DESC_C" and nxt[1] in ("FILECOPY_STMT","STR_EQ","STR_NE","STR_CONCAT"):
                pat="DESC_C+DESC_C+strbin/filecopy"
            elif mn=="LOAD_DESC_C" and nxt[0].startswith("ASSIGN_REF"):
                pat=f"DESC_C+{nxt[0]}"
            elif mn=="LOAD_DESC_C" and nxt[0] in ("CALL_PROC","CALL_PROC_C","CALL_DESC"):
                pat="DESC_C+CALL(last?)"
            elif mn=="LOAD_DESC_C" and nxt[0]=="LOAD_LOCAL_INT":
                pat="DESC_C+LOAD_LOCAL_INT"
            elif mn=="LOAD_LOCAL_LONG":
                pat=f"LOCAL_LONG+{nxt[0]}"
            if not pat: continue
            p=proc["params"][pj]
            key=(pat,s["name"],proc["label"],pj)
            if key in seen: continue
            seen.add(key)
            if p.get("proven"): pats[(pat,p["type"],p["byref"])]+=1
            else: unp[pat].append((s["name"],proc["label"],pj+1,nxt))
print("\npatterns proven:")
for k,v in pats.most_common(): print(" ",k,v)
print("patterns unproven:")
for pat,es in unp.items():
    print(" ",pat,len(es),es[:20])
