#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪 C：副本插樁普查敘述結束堆疊殘留（VB2/VB3 主 20 支）。
只靜態分析；不改主程式。產出 census_residual.json。"""
import os, sys, json, collections
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(ROOT,"work_v9","structure"))
import decoder_instr as D
from common_v9 import VB23
# common_v9 imports vb1_decoder for lists only; analyze via instrumented copy
per_sample={}
for ver,name,rel,blind in VB23:
    D.RESID_CENSUS.clear(); D.RESID_EXAMPLES.clear()
    r=D.analyze(os.path.join(ROOT,rel), os.path.join(ROOT,f"work_v6/runtime/VBRUN{ver}00.DLL"))
    ex=[dict(e,sample=name,version=ver) for e in D.RESID_EXAMPLES]
    per_sample[name]={"version":ver,"restored":r["totals"]["pseudo_restored"],
        "statements":r["totals"]["pseudo_statements"],
        "census":{str(k):v for k,v in sorted(D.RESID_CENSUS.items())},
        "examples":ex}
    print(name, r["totals"]["pseudo_restored"], dict(D.RESID_CENSUS))
json.dump(per_sample,open(os.path.join(HERE,"census_residual.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
# summary: rendered+restored residual by resid & shape
tot=collections.Counter(); shapes=collections.Counter()
for name,d in per_sample.items():
    for e in d["examples"]:
        tot[e["resid"]]+=1
        p=e["parts"][0] if e["parts"] else ""
        import re
        shape=("If" if p.startswith("If ") else "ElseIf" if p.startswith("ElseIf")
               else "assign" if "=" in p and not p.startswith("'")
               else "Call" if p.startswith("Call ") else "For" if p.startswith("For ")
               else "Select/Case" if p.startswith(("Select","Case"))
               else "method" if ".method" in p else "other")
        shapes[(shape,e["resid"])]+=1
print("rendered+restored residual by resid:",dict(tot),"total",sum(tot.values()))
for k,v in shapes.most_common(): print(k,v)
