#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v25 C: 候選槽 stored/absent/parse_ok 普查 (all92 rows 快取) + 型別表。"""
import pickle, collections, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D
rows = pickle.load(open(os.path.join(ROOT, "work_v24/c_form/rows_after.pkl"), "rb"))
rows92 = [r for r in rows if r["group"] not in ("v20blind34","v22blind21","v23blind19")]
# (cls, pid, label)
CAND = [
 ("VBX:SSPanel",3,"Back"),("VBX:SSPanel",22,"Fore"),("VBX:SSPanel",25,"BevelOuter"),
 ("VBX:SSPanel",26,"BevelInner"),("VBX:SSPanel",23,"BevelWidth"),("VBX:SSPanel",24,"BorderWidth"),
 ("VBX:SSPanel",28,"Outline"),("VBX:SSPanel",36,"Alignment"),
 ("VBX:SSCommand",3,"Fore"),("VBX:SSCommand",24,"BevelWidth"),("VBX:SSCommand",26,"Outline"),
 ("VBX:SSFrame",3,"Fore"),("VBX:SSFrame",26,"ShadowStyle"),("VBX:SSFrame",22,"Alignment"),
 ("VBX:SSCheck",3,"Fore"),("VBX:SSOption",3,"Fore"),
 ("VBX:SSRibbon",3,"Back"),("VBX:SSRibbon",24,"BevelWidth"),("VBX:SSRibbon",25,"Outline"),
 ("VBX:Label3D",3,"Back"),("VBX:Label3D",23,"Fore"),("VBX:Label3D",25,"BorderState"),
 ("VBX:Label3D",26,"BorderThickness"),("VBX:Label3D",24,"Alignment"),
 ("VBX:MhCardDeck",18,"Back"),
 ("VBX:VideoSoftElastic",1,"Back"),("VBX:VideoSoftElastic",2,"Fore"),
 ("VBX:VideoSoftElastic",29,"BevelInner"),("VBX:VideoSoftElastic",30,"BevelOuter"),
 ("VBX:Grid",2,"Back"),("VBX:Grid",3,"Fore"),("VBX:Grid",41,"BorderStyle"),
 ("VBX:Mh3dButn",3,"Back"),("VBX:Mh3dButn",26,"Fore"),
 ("VBX:MhThreed",18,"Back"),("VBX:MhThreed",19,"Fore"),
 ("VBX:CGroupBox",4,"Back"),("VBX:CGroupBox",5,"Fore"),
 ("VBX:Spin",2,"Back"),("VBX:MMControl",1,"BorderStyle"),
 ("VBX:GRAPH",14,"BorderStyle"),("VBX:vsPrinter",2,"BorderStyle"),("VBX:vsPrinter",3,"Back"),
 ("VBX:MDIChild",14,"BorderStyle"),("VBX:MDIChild",2,"Back"),
 ("VBX:SSDir",4,"BorderStyle"),("VBX:SSDir",37,"Back"),("VBX:SSDir",5,"Fore"),
 ("VBX:SSFile",4,"BorderStyle"),("VBX:SSFile",42,"Back"),("VBX:SSFile",5,"Fore"),
 ("VBX:SSDrive",32,"Back"),("VBX:SSDrive",4,"Fore"),
 ("VBX:MhCommand",3,"Back"),("VBX:MhCommand",26,"Fore"),
 ("VBX:MhState",14,"Back"),("VBX:Gauge",12,"Back"),("VBX:Gauge",13,"Fore"),
 ("VBX:HMeter",2,"Back"),("VBX:ToolButton",2,"Back"),
 ("VBX:ImageMan",2,"Back"),("VBX:ImageMan",18,"BorderStyle"),
 ("VBX:MhInput",0,"Back"),("VBX:MhInput",1,"BorderStyle"),("VBX:MhInput",12,"Fore"),
 ("VBX:VideoSoftIndexTab",25,"Back"),("VBX:VideoSoftIndexTab",26,"Fore"),
 ("CommandButton",3,"Back"),("Label",31,"BackStyle"),("Shape",16,"BackStyle"),
 ("Label",20,"Alignment"),("TextBox",36,"Alignment"),
]
def is_ph(c):
    m = c.get("missing") or ""
    return "空名槽" in m or "無控制項記錄" in m
stat = collections.Counter(); vals = collections.defaultdict(collections.Counter)
for r in rows92:
    for f in r["forms"]:
        for ctl in f["controls"]:
            if is_ph(ctl): continue
            cls = ctl.get("class_name") or ""
            if not ctl.get("geometry"): continue
            app = ctl.get("appearance") or {}
            props = app.get("props") or {}
            for c, pid, label in CAND:
                if c != cls: continue
                if str(pid) in props:
                    stat[(cls,pid,label,"stored")] += 1
                    v = props[str(pid)]
                    if isinstance(v,(int,str)) and label not in ("Back","Fore"):
                        vals[(cls,pid,label)][v] += 1
                    elif label in ("Back","Fore"):
                        vals[(cls,pid,label)][hex(v & 0xffffffff) if isinstance(v,int) else str(v)] += 1
                elif app.get("parse_ok"):
                    stat[(cls,pid,label,"absent_parseok")] += 1
                else:
                    stat[(cls,pid,label,"absent_parsefail")] += 1
for c, pid, label in CAND:
    s = stat[(c,pid,label,"stored")]; a = stat[(c,pid,label,"absent_parseok")]
    pf = stat[(c,pid,label,"absent_parsefail")]
    if s+a+pf == 0: continue
    t = D._FP_PROP_TYPES.get((c,pid))
    print(f"{c:24s} pid{pid:3d} {label:16s} type={str(t):8s} stored={s:4d} absent_ok={a:4d} absent_fail={pf:3d} vals={dict(vals[(c,pid,label)].most_common(8))}")
