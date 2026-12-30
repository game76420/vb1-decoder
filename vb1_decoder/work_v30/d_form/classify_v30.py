#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v30D 分類：重疊真缺陷子集（荒謬掃描幾何）/ Text 溢出子集 /
座標推定分類。讀 rows pkl（修前或修後皆可），靜態。"""
import collections, pickle, sys
sys.path.insert(0, ".")
from overflow_v30 import text_w_twips
rows = pickle.load(open(sys.argv[1], "rb"))

def clean(c):
    a = c.get("appearance") or {}
    return bool(c.get("geometry") and a.get("visible") is not False
                and not c.get("outside_form_full")
                and c.get("class_name") not in
                ("Menu", "Timer", "VBX:CommonDialog")
                and not ("空名槽" in (c.get("missing") or "")
                         or "無控制項記錄" in (c.get("missing") or "")))

absurd_pairs = collections.Counter(); absurd_ctls = []
text_shown = text_ov = 0; text_by = collections.Counter()
coord_cls = collections.Counter()
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        fg = f.get("geometry")
        ctls = f["controls"]
        drawn = [c for c in ctls if clean(c)]
        def absurd(c):
            g = c.get("geometry_abs") or c["geometry"]
            if g[2] > 20000 or g[3] > 20000: return True
            if fg and (g[2] > fg[2] * 1.5 or g[3] > fg[3] * 1.5):
                return True
            return False
        for c in drawn:
            if absurd(c):
                absurd_ctls.append((r["sample"], f.get("name"),
                                    c.get("class_name"), c.get("name"),
                                    c.get("geometry_abs") or c["geometry"],
                                    fg[2:] if fg else None,
                                    c.get("geometry_source")))
        # overlap pairs >50% smaller area, non-parent (analyze 口徑近似)
        anc = []
        for c in ctls:
            s = set(); p = c.get("parent_pos"); seen = 0
            while p is not None and 0 <= p < len(ctls) and seen < 64:
                s.add(p); p = ctls[p].get("parent_pos"); seen += 1
            anc.append(s)
        idx = {id(c): i for i, c in enumerate(ctls)}
        for ii in range(len(drawn)):
            a = drawn[ii]; ga = a.get("geometry_abs") or a["geometry"]
            for b in drawn[ii + 1:]:
                gb = b.get("geometry_abs") or b["geometry"]
                ix = max(0, min(ga[0] + ga[2], gb[0] + gb[2])
                         - max(ga[0], gb[0]))
                iy = max(0, min(ga[1] + ga[3], gb[1] + gb[3])
                         - max(ga[1], gb[1]))
                if ga[2] * ga[3] <= 0 or gb[2] * gb[3] <= 0: continue
                if ix * iy <= 0.5 * min(ga[2] * ga[3], gb[2] * gb[3]):
                    continue
                if a.get("parent_name") == b["name"] or \
                        b.get("parent_name") == a["name"]:
                    continue
                if absurd(a) or absurd(b):
                    absurd_pairs[(a.get("class_name"),
                                  b.get("class_name"))] += 1
        for c in ctls:
            cls = c.get("class_name") or ""
            ge = c.get("geometry_evidence") or {}
            if c.get("geometry") and ge.get("confidence") == "推定":
                basis = ge.get("basis") or ""
                kind = ("extension_prop2_unresolved" if "ff02" in basis
                        else "anchored_parse_incomplete"
                        if "文法未走完" in basis
                        else "anchored_disagree_or_ambiguous"
                        if "不一致" in basis or "歧義" in basis
                        else "pure_scan")
                coord_cls[(cls, kind)] += 1
            if cls in ("TextBox", "ComboBox") and clean(c):
                app = c.get("appearance") or {}
                text = c.get("text")
                if text is None:
                    text = (app.get("props") or {}).get("11")
                if text:
                    text_shown += 1
                    fd = app.get("font")
                    size = fd["size"] if fd else 8.25
                    bold = bool(fd and fd.get("bold"))
                    g = c.get("geometry_abs") or c["geometry"]
                    avail = g[2] - 90 - (300 if cls == "ComboBox" else 0)
                    # MultiLine TextBox 換行不計單行溢出
                    if not (cls == "TextBox" and app.get("multi_line")):
                        if text_w_twips(text.replace("&", ""), size,
                                        bold) > avail:
                            text_ov += 1; text_by[cls] += 1
print("absurd_geometry_controls", len(absurd_ctls))
for e in absurd_ctls: print(" ", e)
print("absurd_overlap_pairs(>50%口徑)", sum(absurd_pairs.values()),
      absurd_pairs.most_common(10))
print(f"text_shown={text_shown} text_singleline_overflow={text_ov} "
      f"by={dict(text_by)}")
print("coord_inferred_classify", sum(coord_cls.values()))
for k, v in coord_cls.most_common(20): print(" ", v, k)
