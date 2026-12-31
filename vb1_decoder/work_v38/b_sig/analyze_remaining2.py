#!/usr/bin/env python3
"""v38 B: 剩餘型別槽 caller 站點/ARG_FRAME_STORE_B 前置普查。"""
import json, collections, os, ast
HERE=os.path.dirname(os.path.abspath(__file__))
data=json.load(open(os.path.join(HERE,"census_sig34.json")))
TARGETS={("GradeBook302","seg5_Proc19"),("3DXWD.EXE","Message_Proc4"),
("Spades27","seg5_Proc19"),("Spades27","seg7_Proc9"),("Spades27","seg13_Proc0"),
("Spades27","frmAbout_Proc6"),("Spades27","frmAbout_Proc7"),("Spades27","frmTabDlg_Proc0")}
for s in data:
    im={ast.literal_eval(k):v for k,v in s["debug"]["indirect_map"].items()}
    by_desc={p["desc_off"]:p for p in s["debug"]["procs"]}
    targets={p["desc_off"]:p["label"] for p in s["debug"]["procs"] if (s["name"],p["label"]) in TARGETS}
    if not targets: continue
    for label in targets.values():
        p=[x for x in s["debug"]["procs"] if x["label"]==label][0]
        print("\n",s["name"],label,p["params"],"markers",s["debug"]["caller_markers32"].get(str(p["desc_off"])))
    for proc in s["debug"]["procs"]:
        insns=proc["insns"]
        for i,(mn,ops,tok) in enumerate(insns):
            if not mn.startswith("CALL") or len(ops)<2: continue
            tgt=ops[1] if ops[1] in targets else im.get((proc["seg"],ops[1]))
            if tgt not in targets: continue
            lo=i
            while lo>0 and not insns[lo][0].startswith("BOS"): lo-=1
            print(" ",proc["label"],"->",targets[tgt],[(x[0],x[1]) for x in insns[lo:i+1]])
# ARG_FRAME_STORE_B prev census for currency slots: all call sites to those procs, marker at position
print("\nARG_FRAME_STORE_B prev distribution (all segmented user calls):")
prev_ct=collections.Counter()
for s in data:
    im={ast.literal_eval(k):v for k,v in s["debug"]["indirect_map"].items()}
    owner={int(k):tuple(v) for k,v in s["debug"]["desc_owner"].items()}
    by_key={(p["seg"],p["idx"]):p for p in s["debug"]["procs"]}
    for proc in s["debug"]["procs"]:
        insns=proc["insns"]
        for i,(mn,ops,tok) in enumerate(insns):
            if mn!="ARG_FRAME_STORE_B": continue
            prev=insns[i-1][0] if i else ""
            prev_ct[prev]+=1
print(prev_ct.most_common(20))
