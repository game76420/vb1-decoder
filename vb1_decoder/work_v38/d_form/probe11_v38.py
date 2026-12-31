#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe11: 透明 Label 同色字型候選逐例背景/重疊模擬。"""
import pickle
rows = pickle.load(open("rows_before.pkl", "rb"))
def inter(a, b):
    return a and b and a[0] < b[0] + b[2] and b[0] < a[0] + a[2] \
        and a[1] < b[1] + b[3] and b[1] < a[1] + a[3]
n = 0
for r in rows:
    for f in r["forms"]:
        fapp = f.get("appearance") or {}
        fback = fapp.get("back_color") or fapp.get("back_color_default")
        fconf = (fapp.get("confidence") or {}).get("back_color")
        for c in f["controls"]:
            if c.get("class_name") != "Label":
                continue
            app = c.get("appearance") or {}
            conf = app.get("confidence") or {}
            fev = c.get("font_evidence") or {}
            if fev.get("confidence") == "證實":
                continue
            if app.get("font"):
                continue
            fore = app.get("fore_color") or app.get("fore_color_default")
            if not fore or conf.get("fore_color") not in ("證實", "預設證實"):
                continue
            if app.get("back_style") != 0:
                continue
            n += 1
            ga = c.get("geometry_abs") or c.get("geometry")
            ovs = []
            for o in f["controls"]:
                if o is c or o.get("class_name") in ("Menu", "Timer"):
                    continue
                og = o.get("geometry_abs") or o.get("geometry")
                if inter(ga, og):
                    oapp = o.get("appearance") or {}
                    ovs.append((o.get("class_name"), o.get("name"),
                                og, oapp.get("back_color")
                                or oapp.get("back_color_default"),
                                oapp.get("visible"),
                                (oapp.get("confidence") or {}).get("visible")))
            print(n, r["sample"], f.get("name"), c.get("name"),
                  "fore", fore, "formback", fback, fconf,
                  "cap", repr(c.get("caption"))[:40], "geom", ga)
            for o in ovs:
                print("   ov", o)
print("total", n)
