#!/usr/bin/env python3
"""新 strict 檢查候選欄位分布稽核 (exports_integrated)。"""
import collections, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXP = os.path.join(ROOT, "work_v35/exports_integrated")
WANT = {"BorderStyle", "LinkMode", "Value", "Interval", "MaxLength",
        "DrawWidth", "BorderWidth", "HelpContextID", "Charset",
        "NegotiatePosition", "WindowList", "OLEDropMode", "DragIcon",
        "MouseIcon", "Icon", "Picture", "ListIndex", "SelStart",
        "Columns", "TopIndex", "ItemData", "NewIndex"}
dist = collections.defaultdict(collections.Counter)
for proj in sorted(os.listdir(EXP)):
    pdir = os.path.join(EXP, proj)
    for fn in sorted(os.listdir(pdir)):
        if not fn.lower().endswith(".frm"): continue
        stack = []
        for ln in open(os.path.join(pdir, fn), "rb").read().decode("latin1").split("\n"):
            s = ln.strip().rstrip("\r")
            m = re.match(r"Begin\s+(\S+)\s+(\S+)\s*$", s)
            if m: stack.append(m.group(1)); continue
            if s.startswith("BeginProperty"): stack.append("BeginProperty"); continue
            if s in ("End", "EndProperty"):
                if stack: stack.pop()
                continue
            pm = re.match(r"([A-Za-z_]\w*)\s*=\s*(.*)$", s)
            if pm and pm.group(1) in WANT and stack:
                v = pm.group(2).split("'")[0].strip()
                if ".frx" in v.lower(): v = "<frx>"
                elif v.startswith('"'): v = "<str>"
                dist[(stack[-1], pm.group(1))][v] += 1
for (cls, prop) in sorted(dist):
    c = dist[(cls, prop)]
    print(cls, prop, sum(c.values()), dict(c.most_common(12)))
