#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D probe12: 目標樣本控制項串流/外觀明細 (靜態解碼不執行)。"""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "pkg_after"))
import vb1_gui as G
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
# 樣本路徑由 collect plan 取得
sys.argv = ["collect", "pkg_after", "x.pkl"]
src = open("collect_v36.py").read().split('if __name__')[0]
g = {"__name__": "collect", "__file__": os.path.abspath("collect_v36.py")}
exec(compile(src, "collect_head", "exec"), g)
plan = {n: (rel, ver) for n, rel, ver, grp in g["plan92"]()}
TARGETS = {
    "Typefacial": {"VBX:MhTool"},
    "PrintSwitch": {"VBX:VBMsg"},
    "QDialer": {"VBX:vsInForm", "VBX:CSFORM", "VBX:VideoSoftAwk",
                "VBX:VideoSoftIndexTab", "VBX:vsPrinter"},
    "VirtualElectronicScorebook": {"VBX:VBAScroll", "VBX:Mh3dCalendar"},
    "SimpleLauncher": {"TextBox"},
    "LabStats": {"VBX:MhSpread", "VBX:MhInput", "VBX:MHChart"},
    "LottoWin": {"VBX:CurTimeCtl"},
    "Register": {"VBX:CGroupBox"},
    "MultiLabel": {"VBX:CSPict", "Menu"},
    "ICICLE.EXE": {"VBX:MhInvisible"},
}
for name, classes in list(TARGETS.items())[:4]:
    rel, ver = plan[name]
    exe = os.path.join(ROOT, rel)
    rep = G.decode_file(exe, os.path.join(ROOT, RT[ver]))
    forms = G.form_preview_data(rep, exe)
    print(f"\n== {name} ver{ver} {rel} forms={len(forms)}")
    for f in forms:
        for c in f["controls"]:
            if c.get("class_name") in classes:
                app = c.get("appearance") or {}
                if name == "SimpleLauncher" and app.get("parse_ok"):
                    continue
                if name == "MultiLabel" and c.get("class_name") == "Menu" \
                        and (c.get("menu_evidence") or {}).get(
                            "confidence") in ("證實", "預設證實"):
                    continue
                print(f" {f['name']} {c.get('class_name')} {c.get('name')} "
                      f"geom={c.get('geometry')} src={c.get('geometry_source')} "
                      f"gev={(c.get('geometry_evidence') or {}).get('confidence')}/"
                      f"{(c.get('geometry_evidence') or {}).get('basis')} "
                      f"parse_ok={app.get('parse_ok')} err={app.get('parse_error')} "
                      f"props={app.get('props')}")
