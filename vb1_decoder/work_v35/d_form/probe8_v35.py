#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v35D probe8: Form prop48 型別試走 (靜態, 單樣本)。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_gui as gui
CASES = [("Infothek", "work_v13/blind/samples/INFOTK15_ZIP/extracted/INFOTHEK.EXE",
          "work_v6/runtime/VBRUN300.DLL"),
         ("BubbleChart", "work_v11/blind/samples/BUBBLE20_ZIP/extracted/BUBBLES.EXE",
          "work_v6/runtime/VBRUN300.DLL")]
for name, rel, rt in CASES:
    exe = os.path.join(ROOT, rel)
    rep = gui.decode_file(exe, os.path.join(ROOT, rt))
    blobs = {}
    ne = gui.core.NEFile(open(exe, "rb").read())
    for res in ne.resources:
        if res["type"] == "RCDATA":
            blobs[res["id"]] = ne.resource_bytes(res)
    for form in rep.get("forms") or []:
        blob = blobs.get(form.get("rcdata_id"))
        if not blob or len(blob) < 15:
            continue
        _r, _a, rstart, _act, _e = gui._fp_parse_vb23_record_list(blob)
        head = blob[15:rstart]
        base = gui._fp_parse_props(head, "Form")
        if base[1]:
            continue
        print(name, form.get("name"), "headlen", len(head),
              "hex", head[:80].hex(), "base", base)
        for typ in ("bool", "u8", "u16", "i32", "str"):
            print("  try48", typ, gui._fp_parse_props_once(
                head, "Form", _type_override={48: typ}))
