#!/usr/bin/env python3
"""v38 B: sig34 debug census dump (template/sig/insns). 靜態分析不執行樣本。"""
import importlib.util, json, os, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v25","e_blind"))
import collect as C
from quant_v25 import plan206
DEC=None
def load(p):
    s=importlib.util.spec_from_file_location("dec_mod",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(): 
    global DEC; DEC=load(os.path.join(HERE,"debug_decoder.py"))
def one(item):
    name,rel,ver,grp=item
    r=DEC.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
    return dict(name=name,rel=rel,ver=ver,debug=DEC.DEBUG38,
                declares=[{k:d.get(k) for k in ("name","dll","desc_off","desc_offs","nargs","frame_bytes","call_sites","signature_typed_complete","signature_typed_complete_strict","signature_typed_complete_transfer","transfer_source","alias_inferred_vb_name","arg_types","arg_types_transfer")} for d in (r.get("declares") or [])])
if __name__=="__main__":
    items=[p for p in plan206() if p[3] in ("main31","v22blind21") and p[2] in (2,3)]
    print("samples",len(items),flush=True)
    with Pool(4,initializer=init) as pool:
        out=pool.map(one,items)
    json.dump(out,open(os.path.join(HERE,"census_sig34.json"),"w"),ensure_ascii=False,default=str)
    print("done",sum(len(s["debug"]["procs"]) for s in out))
