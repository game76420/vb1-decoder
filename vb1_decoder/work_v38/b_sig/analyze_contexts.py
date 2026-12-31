#!/usr/bin/env python3
"""v38 B GT census: param slot access contexts vs proven type (sig34)."""
import json, collections, os
HERE=os.path.dirname(os.path.abspath(__file__))
data=json.load(open(os.path.join(HERE,"census_sig34.json")))

def slot_accesses(sample, proc):
    """param index -> list of (mn, next1, next2, next3, operand)"""
    tpl=sample["debug"]["templates"].get(str(proc["w10"])) or sample["debug"]["templates"].get(proc["w10"]) or []
    insns=proc["insns"]
    out={}
    for j,p in enumerate(proc["params"]):
        fr=p.get("frame_offset")
        if fr is None: continue
        # candidate operands: insn operand0 whose template word == fr
        cand=set()
        for mn,ops,tok in insns:
            if ops and 4<=ops[0]<0x8000 and (ops[0]-4)//2 < len(tpl) and tpl[(ops[0]-4)//2]==fr:
                cand.add(ops[0])
        # if multiple candidates, keep all but mark ambiguous via operand in tuple
        acc=[]
        for i,(mn,ops,tok) in enumerate(insns):
            if ops and ops[0] in cand:
                nxt=[insns[k][0] if k<len(insns) else "" for k in (i+1,i+2,i+3)]
                acc.append((mn,nxt[0],nxt[1],nxt[2],ops[0],len(cand)))
        out[j]=acc
    return out

patterns={
 "DESC_C+RUNTIME": lambda a: a[0]=="LOAD_DESC_C" and a[1]=="RUNTIME_CALL_FRAME",
 "DESC_C+DESC_C+FILECOPY": lambda a: a[0]=="LOAD_DESC_C" and a[1]=="LOAD_DESC_C" and a[2]=="FILECOPY_STMT",
 "DESC_C+DESC_C+STRbin": lambda a: a[0]=="LOAD_DESC_C" and a[1]=="LOAD_DESC_C" and a[2] in ("STR_EQ","STR_NE","STR_CONCAT","STR_LT","STR_GT","STR_LE","STR_GE"),
 "DESC_CURRENCY_B": lambda a: a[0]=="LOAD_DESC_CURRENCY_B",
 "DESC_C+FARREF_C+STRING_OP": lambda a: a[0]=="LOAD_DESC_C" and a[1]=="LOAD_DESC_FARREF_C" and a[2]=="STRING_OP",
 "DESC_C+CALL": lambda a: a[0]=="LOAD_DESC_C" and a[1] in ("CALL_PROC","CALL_PROC_C","CALL_DESC"),
 "DESC_C+DESC_C+CALL": lambda a: a[0]=="LOAD_DESC_C" and a[1]=="LOAD_DESC_C" and a[2] in ("CALL_PROC","CALL_PROC_C","CALL_DESC"),
 "DESC_C+ASSIGN_REF": lambda a: a[0]=="LOAD_DESC_C" and a[1].startswith("ASSIGN_REF"),
 "DESC_C+OPEN": lambda a: a[0]=="LOAD_DESC_C" and "OPEN" in a[3],
}
for name,pred in patterns.items():
    proven=collections.Counter(); unproven=0; amb=0; examples=[]
    for s in data:
        for proc in s["debug"]["procs"]:
            if not proc["sig"].get("param_desc_tile"): continue
            accs=slot_accesses(s,proc)
            for j,p in enumerate(proc["params"]):
                hits=[a for a in accs.get(j,[]) if pred(a)]
                if not hits: continue
                if any(a[5]>1 for a in hits): amb+=1
                if p.get("proven"):
                    proven[(p.get("type"),p.get("byref"))]+=1
                else:
                    unproven+=1
                    if len(examples)<25: examples.append((s["name"],proc["label"],j,hits[:2]))
    print(f"\n{name}: proven {dict(proven)} unproven_slots {unproven} ambiguous_cand {amb}")
    for e in examples: print("  unproven",e)

# all desc-access contexts for unproven slots (type-only group)
print("\n=== unproven slot contexts (tile, nparam proven) ===")
ctx=collections.Counter()
for s in data:
    for proc in s["debug"]["procs"]:
        if not proc["sig"].get("param_desc_tile"): continue
        accs=slot_accesses(s,proc)
        for j,p in enumerate(proc["params"]):
            if p.get("proven"): continue
            hits=accs.get(j,[])
            if not hits:
                ctx[("NO_ACCESS",)]+=1
                print(s["name"],proc["label"],"arg",j+1,"NO_ACCESS tag",p.get("desc_tag"))
            for a in hits:
                ctx[(a[0],a[1])]+=1
print(ctx.most_common(40))
