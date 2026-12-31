#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v39E VB4 16-bit 表單九維度評估（另列分母，不混入 92 支）。
11 支真樣本、v38 基線 decoder (pkg_after) analyze() 靜態分析。
分級: 已存且來源標證實=證實; 記錄序 z/無重疊=證實子帶同
VB1-3 邏輯; appearance/font/picture 在 v38 基線未解析
(None/[]) 一律未解不灌分 (B 路 v39 已深化, 整合後重測)。"""
import collections, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(HERE,"pkg_after"))
import vb1_decoder as D
SAMPLES=[
 ("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
 ("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
 ("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
 ("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
 ("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),
 ("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
 ("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
 ("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
 ("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),
 ("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
 ("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]
CAP={"Label","CommandButton","CheckBox","OptionButton","Frame"}
TEXT=CAP|{"TextBox","ListBox","ComboBox","DriveListBox","DirListBox","FileListBox"}
M=collections.defaultdict(collections.Counter); C=collections.Counter()
per=[]
for name,rel in SAMPLES:
    rep=D.analyze(os.path.join(ROOT,rel))
    C["samples"]+=1
    for f in rep["forms"]:
        C["forms"]+=1
        ctls=f["control_records"]
        # z no-overlap (clean=有幾何非 Menu/Timer)
        drawn=[c for c in ctls if c.get("geometry") and c.get("class_guess") not in ("Menu","Timer")]
        for c in ctls:
            cls=c.get("class_guess") or ""; geom=c.get("geometry")
            C["instances"]+=1
            if cls=="Menu":
                C["menus"]+=1
                cap=c.get("caption")
                M["menu"]["proven" if cap else "unresolved"]+=1
                continue
            if cls=="Timer":
                C["nonvisual"]+=1; continue
            C["visual"]+=1
            proven_geom=bool(geom and "證實" in str(c.get("geometry_source")))
            M["coord"]["proven" if proven_geom else "inferred" if geom else "unresolved"]+=1
            M["size"]["proven" if proven_geom and geom[2]>0 and geom[3]>0 else "inferred" if geom else "unresolved"]+=1
            if cls in CAP:
                M["caption"]["proven" if c.get("caption_confidence")=="證實" else "unresolved"]+=1
            # color: form+control; appearance None in v38 base
            M["color"]["unresolved"]+=1
            if cls in TEXT:
                M["font"]["unresolved"]+=1
            if cls not in ("CheckBox","OptionButton"):
                M["border"]["unresolved"]+=1
            if geom:
                ovl=0
                for o in drawn:
                    if o is c: continue
                    og=o["geometry"]
                    if min(geom[0]+geom[2],og[0]+og[2])>max(geom[0],og[0]) and min(geom[1]+geom[3],og[1]+og[3])>max(geom[1],og[1]):
                        ovl+=1
                M["zorder"]["proven" if ovl==0 else "inferred"]+=1
            else:
                M["zorder"]["unresolved"]+=1
            for pic in c.get("pictures") or []:
                C["pictures"]+=1; M["picture"]["unresolved"]+=1
        M["color"]["unresolved"]+=1  # form back
    per.append({"name":name,"totals":rep["totals"]})
out={"counters":dict(C),"dimensions":{}}
for k in ("coord","size","caption","color","font","border","zorder","picture","menu"):
    d=sum(M[k].values())
    out["dimensions"][k]={"denominator":d,"proven":M[k]["proven"],
        "inferred":M[k]["inferred"],"unresolved":M[k]["unresolved"],
        "proven_pct":round(100*M[k]["proven"]/d,2) if d else None}
dims=[v["proven_pct"] for v in out["dimensions"].values() if v["denominator"]]
out["equal_weight_proven_pct"]=round(sum(dims)/len(dims),2)
out["note"]="VB4 另列分母不混算; v38 基線 appearance/font/picture 未解析計未解; B路整合後須重測"
out["samples"]=per
json.dump(out,open(os.path.join(HERE,"measure_vb4_v39.json"),"w"),ensure_ascii=False,indent=1)
print(json.dumps({k:out[k] for k in ("counters","dimensions","equal_weight_proven_pct")},ensure_ascii=False,indent=1))
