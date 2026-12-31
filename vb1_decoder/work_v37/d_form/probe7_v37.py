#!/usr/bin/env python3
# v37 probe7: CMDIALOG MODEL 手動定位 (靜態)
import os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D
COMMON = {-1: "Name", -2: "Index", -3: "hWnd", -4: "BackColor",
          -5: "ForeColor", -6: "Left", -7: "Top", -8: "Width",
          -9: "Height", -10: "Enabled", -11: "Visible", -12: "MousePointer",
          -13: "Caption", -14: "FontName", -20: "TabIndex",
          -21: "Parent", -22: "DragMode", -23: "DragIcon", -26: "Tag",
          -29: "BorderStyle"}
p = os.path.join(ROOT, "work_v6/samples/vb3/game-of-the-amazons/CMDIALOG.VBX")
data = open(p, "rb").read(); ne = D.NEFile(data)
d = ne.segment_bytes(ne.segments[ne.autodata - 1])
strings = {m.start(): m.group().decode("latin1")
           for m in re.finditer(rb"[\x20-\x7e]{2,}", d)}
for off, s in sorted(strings.items()):
    print(hex(off), repr(s))
print("== words referencing CommonDialog/CMDialog strings")
targets = {o: s for o, s in strings.items()
           if s in ("CommonDialog", "CMDialog")}
for off in range(0, len(d) - 1, 2):
    v = struct.unpack_from("<H", d, off)[0]
    if v in targets:
        ctx = struct.unpack_from("<8H", d, max(0, off - 4))
        print(hex(off), targets[v], [hex(x) for x in ctx],
              [strings.get(x) for x in ctx])
