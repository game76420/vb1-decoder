#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v35D probe4: Datacontrol/TextBox42 原始串流 + 型別試走 (靜態)。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_gui as gui

CASES = [("Infothek", "work_v13/blind/samples/INFOTK15_ZIP/extracted/INFOTHEK.EXE",
          "work_v6/runtime/VBRUN300.DLL", "Datacontrol"),
         ("SimpleLauncher", "work_v13/blind/samples/SL20_ZIP/extracted/SL.EXE",
          "work_v6/runtime/VBRUN200.DLL", "Text2")]
for name, rel, rt, want in CASES:
    exe = os.path.join(ROOT, rel)
    rep = gui.decode_file(exe, os.path.join(ROOT, rt))
    blobs = {}
    ne = gui.core.NEFile(open(exe, "rb").read())
    for res in ne.resources:
        if res["type"] == "RCDATA":
            blobs[res["id"]] = ne.resource_bytes(res)
    print(name, "forms", [(f.get("name"), f.get("rcdata_id"))
                          for f in rep.get("forms") or []])
    for form in rep.get("forms") or []:
        blob = blobs.get(form.get("rcdata_id"))
        if not blob:
            continue
        recs = gui._fp_parse_vb23_record_list(blob)[0]
        for rec in recs:
            s = rec["stream"]
            if s and (s[0] > 0x20 and s[0] != 0xFF or s[0] == 0x15
                      or b"Datacontrol" in s or want == "Text2"
                      and gui._fp_parse_props(s, "TextBox")[2]
                      and "42" in str(gui._fp_parse_props(s, "TextBox")[2])):
                print(name, form.get("name"), want, "len", len(s),
                      "hex", s.hex())
                for cls in ("Data", "TextBox"):
                    print(" parse", cls, gui._fp_parse_props(s, cls))
                # TextBox42 型別試走
                for typ in ("u8", "u16", "i16", "i32", "str", "bool",
                            "u16arr", "geom8"):
                    try:
                        r = gui._fp_parse_props_once(
                            s, "TextBox", _type_override={42: typ})
                    except Exception as exc:  # noqa: BLE001
                        r = repr(exc)
                    print("  try42", typ, r)
