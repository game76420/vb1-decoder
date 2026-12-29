#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v22 D: resid 普查（副本插樁，VB2/VB3 20 支，只靜態分析）。"""
import os, sys, json, collections
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(ROOT,"work_v9","structure"))
import decoder_instr as D
from common_v9 import VB23
per={}
for ver,name,rel,blind in VB23:
    D.RESID_CENSUS.clear(); D.RESID_EXAMPLES.clear()
    r=D.analyze(os.path.join(ROOT,rel), os.path.join(ROOT,f"work_v6/runtime/VBRUN{ver}00.DLL"))
    per[name]={"version":ver,"restored":r["totals"]["pseudo_restored"],
      "statements":r["totals"]["pseudo_statements"],
      "census":{str(k):v for k,v in D.RESID_CENSUS.items()},
      "examples":[dict(e,sample=name,version=ver) for e in D.RESID_EXAMPLES]}
    print(name,r["totals"]["pseudo_restored"],dict(D.RESID_CENSUS))
json.dump(per,open(os.path.join(HERE,"census_residual_v22.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
