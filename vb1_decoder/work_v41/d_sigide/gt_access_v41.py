#!/usr/bin/env python3
"""v41-D GT: 參數存取 mnemonic 集合 -> 證實型別/ByRef 分布 (census_sig34)。
目標: Grocery UDT 7 支未證實槽 + Spades frmAbout_Proc6/7 存取形判別力。
靜態, 不執行樣本。"""
import collections, json, os
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
data=json.load(open(os.path.join(ROOT,"work_v38","b_sig","census_sig34.json")))
def frame_of(p):
    w=p["words"]; return (w[7]>>8)*2 if len(w)>7 else None
def access_map(s,p):
    """param idx -> set(mnemonic) 經 template word 對映 frame offset。"""
    tpl=s["debug"]["templates"].get(str(p["w10"])) or []
    res={}
    for j,prm in enumerate(p["params"]):
        fr=prm.get("frame_offset")
        if fr is None:
            n=len(p["params"])
            if frame_of(p)==4*n and n: fr=6+4*(n-1-j)
            else: continue
        cand={ops[0] for mn,ops,tok in p["insns"] if ops and 4<=ops[0]<0x8000
              and (ops[0]-4)//2<len(tpl) and tpl[(ops[0]-4)//2]==fr}
        mns=frozenset(mn for mn,ops,tok in p["insns"] if ops and ops[0] in cand)
        res[j]=mns
    return res
out={}
# A access-set -> proven (type,byref)
dist=collections.defaultdict(collections.Counter)
for s in data:
    for p in s["debug"]["procs"]:
        am=access_map(s,p)
        for j,prm in enumerate(p["params"]):
            if prm.get("proven") and j in am:
                dist[am[j]][(prm.get("type"),prm.get("byref"))]+=1
print("A distinct access sets (proven):",len(dist))
for mns,c in sorted(dist.items(),key=lambda kv:-sum(kv[1].values()))[:40]:
    print(" ",sorted(mns),dict(c))
out["A"]={str(sorted(k)): {str(kk):vv for kk,vv in v.items()} for k,v in dist.items()}
# B targets
targets={"GroceryManager202":["seg4_Proc2","seg4_Proc13","seg4_Proc22","seg4_Proc32","seg4_Proc40","seg4_Proc45","seg4_Proc46"],
         "Spades27":["frmAbout_Proc6","frmAbout_Proc7"]}
for s in data:
    if s["name"] not in targets: continue
    for p in s["debug"]["procs"]:
        if p["label"] in targets[s["name"]]:
            am=access_map(s,p)
            print(f"\nB {s['name']} {p['label']} seg{p['seg']} words={p['words']}")
            print("  sig",p["sig"])
            for j,prm in enumerate(p["params"]):
                print(f"  arg{j+1}",prm,"access",sorted(am.get(j,[])),
                      "GTdist",dict(dist.get(am.get(j,frozenset()),{})))
            print("  insns mn seq:",[mn for mn,ops,tok in p["insns"]])
            out.setdefault("B",{})[p["label"]]={
                "params":p["params"],
                "access":{str(j):sorted(v) for j,v in am.items()},
                "mn_seq":[mn for mn,ops,tok in p["insns"]]}
# C sets containing currency/record mnemonics anywhere in body, param proven dist
for needle in ("CURRENCY","RECORD","UDT","TYPE_"):
    c=collections.Counter(); ex=[]
    for s in data:
        for p in s["debug"]["procs"]:
            am=access_map(s,p)
            for j,prm in enumerate(p["params"]):
                if any(needle in m for m in am.get(j,[])):
                    c[(prm.get("type"),prm.get("byref"),prm.get("proven"))]+=1
                    if len(ex)<8: ex.append((s["name"],p["label"],j+1,prm.get("type"),prm.get("byref"),sorted(am[j])))
    print(f"\nC access contains {needle}:",dict(c),ex)
    out[f"C_{needle}"]={str(k):v for k,v in c.items()}
# D: Function return Long + 1 param slot4 plain, access set distribution (frmAbout shape)
c=collections.Counter(); ex=[]
for s in data:
    for p in s["debug"]["procs"]:
        if p["sig"].get("kind")=="Function" and p["sig"].get("return_type")=="Long" and len(p["params"])==1:
            am=access_map(s,p); prm=p["params"][0]
            c[(prm.get("type"),prm.get("byref"),prm.get("proven"),tuple(sorted(am.get(0,[]))))]+=1
print("\nD Func Long 1-param:")
for k,v in c.most_common(20): print(" ",k,v)
out["D"]={str(k):v for k,v in c.items()}
json.dump(out,open(os.path.join(HERE,"gt_access_v41.json"),"w"),ensure_ascii=False,indent=1)
print("\nwrote gt_access_v41.json")
