#!/usr/bin/env python3
"""盲測缺口探針:PictureThis desync / Vegas parse_error / Ultima+Scat unknown 分布 / Aztec 100% 核對。只靜態分析。"""
import collections, importlib.util, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
def load(p):
    s=importlib.util.spec_from_file_location("dec",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
D=load(os.path.join(HERE,"vb1_decoder.py"))
sel={s["name"]:s for s in json.load(open(os.path.join(HERE,"sources.json")))["selected"]}
def ana(name):
    s=sel[name]; return D.analyze(os.path.join(ROOT,s["exe_path"]),os.path.join(ROOT,RT[s["vb_version"]]))
# Aztec totals
r=ana("Aztec"); print("AZTEC totals",json.dumps(r["totals"],ensure_ascii=False)[:800])
# Vegas parse_error
r=ana("Vegas")
for f in r.get("forms") or []:
    if not isinstance(f,dict): continue
    for c in f.get("controls") or []:
        if isinstance(c,dict) and (c.get("appearance") or {}).get("parse_error"):
            print("VEGAS perr form",f.get("name"),"ctrl",{k:c.get(k) for k in ("name","class","type","control_type")},
                  "appearance",json.dumps(c.get("appearance"),ensure_ascii=False)[:600])
print("VEGAS forms keys",[ (f.get('name'),len(f.get('controls') or [])) for f in r.get('forms') or [] if isinstance(f,dict)])
# PictureThis desync
r=ana("PictureThis10"); print("PTTD totals",r["totals"])
for mod in r.get("modules",[]):
    for p in mod.get("procs") or mod.get("procedures") or []:
        if isinstance(p,dict) and p.get("desync_off") is not None:
            print("PTTD desync mod",mod.get("name"),"proc",p.get("name"),hex(p["desync_off"]))
            ins=p.get("instructions") or []
            for i,x in enumerate(ins):
                if x.get("desync") or (isinstance(x.get("off"),int) and abs(x["off"]-p["desync_off"])<40):
                    print("  ins",i,json.dumps(x,ensure_ascii=False)[:400])
    # module-level keys
print("PTTD module keys",[list(m.keys()) for m in r.get("modules",[])][:3])
for mod in r.get("modules",[]):
    print(" mod",mod.get("name"),"stats",json.dumps(mod.get("stats"),ensure_ascii=False)[:500])
