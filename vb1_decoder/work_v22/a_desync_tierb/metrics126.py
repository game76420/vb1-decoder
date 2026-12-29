#!/usr/bin/env python3
"""全功能指標盤點：totals + pseudo stats + 事件/Declare/字串/表單。只靜態。
用法 metrics126.py <decoder> <out.json>"""
import collections, importlib.util, json, os, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v21")); sys.path.insert(0,os.path.join(ROOT,"work_v19/b"))
from collect126 import plan126
import collect as C
spec=importlib.util.spec_from_file_location("dec",os.path.abspath(sys.argv[1]))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
agg=collections.Counter(); pseudo=collections.Counter(); per={}
for name,rel,ver,grp in plan126():
    try: r=D.analyze(os.path.join(ROOT,rel), os.path.join(ROOT,C.RT[ver]))
    except Exception as e: print("ERR",name,e); continue
    t=r.get("totals") or {}
    for k,v in t.items():
        if isinstance(v,(int,float)) and not isinstance(v,bool):
            agg[k]+=v; agg[f"VB{ver}:{k}"]+=v
    for mod in r.get("modules",[]):
        ps=(mod.get("stats") or {}).get("pseudo") or {}
        for k,v in ps.items():
            if isinstance(v,(int,float)): pseudo[k]+=v; pseudo[f"VB{ver}:{k}"]+=v
        agg["declares"]+=len(mod.get("declares") or [])
        agg["declare_named"]+=sum(1 for d in (mod.get("declares") or []) if d.get("name"))
        agg["declare_link_matched"]+=sum(1 for d in (mod.get("declares") or []) if d.get("desc_off") is not None)
        agg["form_strings"]+=len(mod.get("form_strings") or [])
        agg["scalar_assignments"]+=len(mod.get("scalar_assignments") or [])
        for e in (mod.get("events") or []):
            agg["events"]+=1
            en=str(e.get("event") or e.get("name") or "")
            agg["events_named" if en and not en.startswith("event_ff") else "events_ff"]+=1
    # forms controls parse
    def walk(o):
        if isinstance(o,dict):
            if "appearance" in o and isinstance(o.get("appearance"),dict):
                yield o
            for v in o.values(): yield from walk(v)
        elif isinstance(o,list):
            for v in o: yield from walk(v)
    for c in walk(r.get("forms")):
        app=c["appearance"]; agg["controls"]+=1
        agg["controls_parse_ok" if app.get("parse_ok") else "controls_parse_fail"]+=1
        if "VARIANT" in (app.get("props") or {}): agg["controls_variant"]+=1
        if c.get("geometry"): agg["controls_geometry"]+=1
        if c.get("caption"): agg["controls_caption"]+=1
    print(grp,ver,name,flush=True)
out=dict(totals=dict(agg),pseudo=dict(pseudo))
json.dump(out,open(sys.argv[2],"w"),ensure_ascii=False,indent=1)
for k in sorted(agg):
    if ":" not in k: print(k,agg[k])
