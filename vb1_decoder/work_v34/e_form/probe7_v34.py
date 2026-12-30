#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v34E 探針7：0x80 型表單原始串流（只靜態讀，不執行樣本）。
INFOTHEK Editform TextBox prop41、BubbleChart CheckBox prop23、
FileListBox prop16 候選型別試走。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_gui as gui

def blobs_of(rel):
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = gui.core.NEFile(data)
    return {res["id"]: ne.resource_bytes(res)
            for res in ne.resources if res["type"] == "RCDATA"}

for rel, ver in [("work_v13/blind/samples/INFOTK15_ZIP/extracted/"
                  "INFOTHEK.EXE", 3),
                 ("work_v11/blind/samples/BUBBLE20_ZIP/extracted/"
                  "BUBBLES.EXE", 3)]:
    print("==", rel)
    for rid, blob in sorted(blobs_of(rel).items()):
        if blob[:3] not in (b"\xff\xcc\x2b", b"\xff\xcc\x2c"):
            continue
        print(" rid", rid, "magic4", blob[:4].hex(), "len", len(blob))
        recs, anoms, rstart, ract, rend = \
            gui._fp_parse_vb23_record_list(blob)
        print("  recs", len(recs), "anoms", anoms[:3],
              "rstart", rstart)
        for rec in recs:
            info = gui._fp_parse_control_stream(rec["stream"], None)
            app = info.get("appearance") or {}
            if app.get("parse_error"):
                print("  ", info.get("class_name"), rec["index"],
                      app.get("parse_error"),
                      rec["stream"].hex())
# 候選型別試走：TextBox41 / CheckBox23 / FileListBox16
import copy
for cls, pid in [("TextBox", 41), ("CheckBox", 23),
                 ("FileListBox", 16)]:
    for typ in ("str", "u8", "bool", "u16", "i16", "i32"):
        gui._FP_PROP_TYPES[(cls, pid)] = typ
        ok = tot = 0
        vals = []
        for rel in ("work_v13/blind/samples/INFOTK15_ZIP/extracted/"
                    "INFOTHEK.EXE",
                    "work_v11/blind/samples/BUBBLE20_ZIP/extracted/"
                    "BUBBLES.EXE"):
            for rid, blob in sorted(blobs_of(rel).items()):
                if blob[:3] not in (b"\xff\xcc\x2b", b"\xff\xcc\x2c"):
                    continue
                recs, *_ = gui._fp_parse_vb23_record_list(blob)
                for rec in recs:
                    info = gui._fp_parse_control_stream(
                        rec["stream"], None)
                    if info.get("class_name") != cls:
                        continue
                    app = info.get("appearance") or {}
                    if str(pid) in (app.get("props") or {}) or \
                            f"prop {pid}" in str(
                                app.get("parse_error")):
                        tot += 1
                        if app.get("parse_ok"):
                            ok += 1
                            vals.append(app["props"].get(str(pid)))
        print(f"CAND {cls} prop{pid} type={typ}: ok {ok}/{tot} "
              f"vals={vals[:8]}")
        del gui._FP_PROP_TYPES[(cls, pid)]
