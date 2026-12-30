#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v30 D probe3: Text prop11 by version/parse_ok/font; ff00 caption examples."""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
c = collections.Counter(); examples = []
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        for ctl in f["controls"]:
            cls = ctl.get("class_name") or ""
            if cls not in ("TextBox","ComboBox","ListBox","DriveListBox","DirListBox","FileListBox","VBX:Grid","VBX:GRAPH"):
                continue
            app = ctl.get("appearance") or {}; props = app.get("props") or {}
            if not ctl.get("geometry"): continue
            text = props.get("11") if cls in ("TextBox","ComboBox") else None
            kind = ("absent" if text is None else "empty" if text == ""
                    else "space" if text.strip() == "" else "text")
            c[(cls, r["ver"], app.get("parse_ok"), kind,
               bool(app.get("font")),
               (ctl.get("font_evidence") or {}).get("basis_band"))] += 1
            if ctl.get("caption_source") == "ff00" and len(examples) < 15:
                examples.append((r["sample"], r["ver"], cls, ctl.get("name"),
                                 repr(ctl.get("caption")), repr(text),
                                 sorted(props.keys())))
            if cls == "ListBox":
                strp = tuple(sorted(k for k,v in props.items() if isinstance(v,str)))
                c[("ListBox_strprops", strp)] += 1
for k,v in sorted(c.items(), key=lambda x:-x[1]): print(v,k)
print("ff00 examples:")
for e in examples: print(e)
