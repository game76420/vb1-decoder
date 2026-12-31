#!/usr/bin/env python3
"""v38 B: LOAD_DESC_C marker 改歧義的影響模擬 + 剩餘槽 caller marker。"""
import json, collections, os, ast
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"analyze_gt2.py")).read().split("# --- D:")[0].split("data=")[0])
HERE=os.path.dirname(os.path.abspath(__file__))
data=json.load(open(os.path.join(HERE,"census_sig34.json")))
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
def tpl_of(s,proc): return s["debug"]["templates"].get(str(proc["w10"])) or []
def frame_of(tpl,op):
    if op is None or not (4<=op<0x8000): return None
    i=(op-4)//2
    return tpl[i] if i<len(tpl) else None

# per callee position: typed marker values with/without caller-param DESC_C
sites=collections.defaultdict(list)
for s in data:
    im={ast.literal_eval(k):v for k,v in s["debug"]["indirect_map"].items()}
    owner={int(k):tuple(v) for k,v in s["debug"]["desc_owner"].items()}
    by_key={(p["seg"],p["idx"]):p for p in s["debug"]["procs"]}
    for proc in s["debug"]["procs"]:
        tpl=tpl_of(s,proc); insns=proc["insns"]
        caller_frames={p.get("frame_offset") for p in proc["params"]}
        for i,(mn,ops,tok) in enumerate(insns):
            if not mn.startswith("CALL") or len(ops)<2: continue
            tgt=ops[1] if ops[1] in owner else im.get((proc["seg"],ops[1]))
            if tgt not in owner: continue
            callee=by_key.get(owner[tgt])
            if not callee or callee["sig"].get("nparam")!=ops[0]: continue
            mks=marker_seq(insns,i)
            if len(mks)!=ops[0]: continue
            for pos,(mmn,mops,mval) in enumerate(mks):
                is_param_desc = mmn=="LOAD_DESC_C" and frame_of(tpl,mops[0] if mops else None) in caller_frames
                sites[(s["name"],callee["label"],pos)].append((mmn,mval,is_param_desc,proc["label"]))
impact=[]
for s in data:
    for proc in s["debug"]["procs"]:
        for pos,p in enumerate(proc["params"]):
            if not p.get("caller_strict_proven"): continue
            ss=sites.get((s["name"],proc["label"],pos),[])
            typed={v for mn,v,ispar,_ in ss if v[0]}
            typed2={v for mn,v,ispar,_ in ss if v[0] and not ispar}
            if typed and not typed2:
                impact.append((s["name"],proc["label"],pos+1,p["type"],len(ss),ss[:3]))
print("caller_strict slots relying solely on caller-param LOAD_DESC_C marker:",len(impact))
for e in impact: print(" ",e)
# remaining unproven slots markers
print("\nunproven tile slots caller markers:")
for s in data:
    for proc in s["debug"]["procs"]:
        if not proc["sig"].get("param_desc_tile"): continue
        for pos,p in enumerate(proc["params"]):
            if p.get("proven"): continue
            ss=sites.get((s["name"],proc["label"],pos),[])
            print(s["name"],proc["label"],"arg",pos+1,collections.Counter((mn,v) for mn,v,_,_ in ss))
