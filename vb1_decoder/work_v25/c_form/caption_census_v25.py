#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v25 C: caption stored/absent 分布（166 rows 快取，靜態）。"""
import pickle, collections, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
rows = pickle.load(open(os.path.join(ROOT, "work_v24/c_form/rows_after.pkl"), "rb"))
def is_ph(c):
    m = c.get("missing") or ""
    return "空名槽" in m or "無控制項記錄" in m
stat = collections.Counter(); examples = collections.defaultdict(list)
for r in rows:
    for f in r["forms"]:
        for ctl in f["controls"]:
            if is_ph(ctl): continue
            cls = ctl.get("class_name") or ""
            if cls not in ("Label","CommandButton","CheckBox","OptionButton","Frame",
                           "VBX:SSPanel","VBX:SSCommand","VBX:SSFrame","VBX:SSCheck",
                           "VBX:SSOption","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox","VBX:MhThreed"):
                continue
            src = ctl.get("caption_source") or ""
            cap = ctl.get("caption"); name = ctl.get("name") or ""
            base = re.sub(r"\[\d+\]$", "", name)
            if src.endswith("-seq") or src == "ff00-seq":
                kind = "stored"
                if cap == base: kind = "stored_eq_base"
                elif cap == "": kind = "stored_empty"
                elif re.fullmatch(r"(Label|Frame|Command|Check|Option|Panel3D|Command3D|Frame3D|Check3D|Option3D)\d*", cap or ""):
                    kind = "stored_defaultlike"
                stat[(r["ver"], cls, kind)] += 1
                if kind in ("stored_eq_base","stored_defaultlike") and len(examples[(cls,kind)]) < 8:
                    examples[(cls,kind)].append((r["sample"], name, cap))
            elif "absent" in src:
                stat[(r["ver"], cls, "absent:" + src.split("（")[0])] += 1
                if len(examples[(cls,"absent")]) < 8:
                    examples[(cls,"absent")].append((r["sample"], name, cap))
            else:
                stat[(r["ver"], cls, "other:" + src.split("（")[0])] += 1
for k, v in sorted(stat.items()):
    print(f"{v:6d} VB{k[0]} {k[1]:16s} {k[2]}")
print()
for k in sorted(examples):
    print(k, examples[k])
