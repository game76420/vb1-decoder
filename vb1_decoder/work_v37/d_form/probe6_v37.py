#!/usr/bin/env python3
# v37 probe6: CMDIALOG 字串靜態盤點 (不執行)
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D
for rel in ["work_v6/samples/vb3/game-of-the-amazons/CMDIALOG.VBX",
            "work_v13/blind/samples/BENV232_ZIP/extracted/CMDIALOG.VBX",
            "work_v11/blind/samples/BUBBLE20_ZIP/extracted/CMDIALOG.VBX"]:
    p = os.path.join(ROOT, rel)
    data = open(p, "rb").read()
    ne = D.NEFile(data)
    print("\n==", rel, len(data), "autodata", ne.autodata,
          "segs", len(ne.segments))
    for i, s in enumerate(ne.segments):
        d = ne.segment_bytes(s)
        strs = [m.group().decode("latin1")
                for m in re.finditer(rb"[\x20-\x7e]{3,}", d)]
        hits = [x for x in strs if any(k in x for k in
                ("Dialog", "Filter", "FileName", "MODEL", "Common"))]
        if hits:
            print(" seg", i + 1, "len", len(d), hits[:40])
