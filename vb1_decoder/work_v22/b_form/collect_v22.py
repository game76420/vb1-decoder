#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v22 B 路收集：以指定 pkg 目錄的 vb1_gui 收集 126 支表單控制項。
用法 collect_v22.py <pkg_dir> <out.pkl>。樣本只靜態分析不執行。"""
import os, pickle, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PKG = os.path.abspath(sys.argv[1]); OUT = sys.argv[2]
sys.path.insert(0, PKG); sys.path.insert(0, os.path.join(ROOT, "work_v21"))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
import vb1_gui as gui
from collect126 import plan126
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}

def one(item):
    name, rel, ver, grp = item; exe = os.path.join(ROOT, rel)
    try:
        rep = gui.decode_file(exe, os.path.join(ROOT, RT[ver]))
        forms = gui.form_preview_data(rep, exe)
    except Exception as exc:
        return {"sample": name, "ver": ver, "group": grp, "rel": rel,
                "error": str(exc), "forms": []}
    for f in forms:
        for c in f["controls"]:
            for p in c.get("pictures") or []: p.pop("payload", None)
        for p in f.get("pictures") or []: p.pop("payload", None)
    return {"sample": name, "ver": ver, "group": grp, "rel": rel, "forms": forms}

if __name__ == "__main__":
    plan = plan126()
    with Pool(4) as pool: rows = pool.map(one, plan)
    pickle.dump(rows, open(OUT, "wb"))
    print("samples", len(rows), "errors", sum(1 for r in rows if r.get("error")),
          "forms", sum(len(r["forms"]) for r in rows),
          "controls", sum(len(f["controls"]) for r in rows for f in r["forms"]))
