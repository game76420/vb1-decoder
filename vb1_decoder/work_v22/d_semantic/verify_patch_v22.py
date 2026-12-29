#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v22 D patch 副本驗證：VB2/VB3 20 支 restored 前後 + 目標句文字。"""
import os, sys, json
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(ROOT,"work_v9","structure"))
import decoder_v22d as D
from common_v9 import VB23
pools=json.load(open(os.path.join(HERE,"pools_v22.json"),encoding="utf-8"))["totals"]
out={}; tot_b=tot_a=tot_s=0
for ver,name,rel,blind in VB23:
    r=D.analyze(os.path.join(ROOT,rel), os.path.join(ROOT,f"work_v6/runtime/VBRUN{ver}00.DLL"))
    b=pools[name]["restored"]; a=r["totals"]["pseudo_restored"]; s=r["totals"]["pseudo_statements"]
    out[name]={"before":b,"after":a,"statements":s,"delta":a-b}
    tot_b+=b; tot_a+=a; tot_s+=s
    if a!=b: print(name,b,"->",a,"/",s)
    for m in r["modules"]:
        for k,lines in m["pseudo_basic"].items():
            for l in lines:
                if any(t in l for t in ("@0x460","@0x2552","Sgn(0#)","Sgn(1#)","Sgn((-1))","Sgn(6865135)")):
                    print(" ",name,k,l.strip()[:160])
print(f"TOTAL {tot_b} -> {tot_a} / {tot_s} delta {tot_a-tot_b}")
out["_total"]={"before":tot_b,"after":tot_a,"statements":tot_s,"delta":tot_a-tot_b}
json.dump(out,open(os.path.join(HERE,"verify_patch_v22.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
