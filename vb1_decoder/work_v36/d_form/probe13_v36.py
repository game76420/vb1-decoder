#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D probe13: z 候選模擬2: 重疊區在表單/父容器裁切外、
透明 Label 對齊字形水平界、Shape 橢圓角落不交。讀 rows_before。"""
import collections, pickle, sys
sys.path.insert(0, "pkg_before")
import vb1_decoder as D
rows = pickle.load(open("rows_before.pkl", "rb"))
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            for p in c.get("pictures") or []:
                if p.get("payload_present"):
                    p["payload"] = b"x"

def subset_ext(c, o, inter, form_geom, ctls):
    """候選: o 或 c 繪製子集與 inter 不交 (裁切/對齊/橢圓角)。"""
    if D._fp_painted_subset_disjoint(c, o, inter):
        return True
    # 表單裁切: inter 全在表單 client 外 (form geom w/h, 原點0)
    if form_geom and (inter[0] >= form_geom[2] or inter[1] >= form_geom[3]
                      or inter[0] + inter[2] <= 0
                      or inter[1] + inter[3] <= 0):
        return True
    # 父容器裁切: c/o 任一有父且 inter 全在父矩形外
    for x in (c, o):
        p = x.get("parent_pos")
        if p is not None and 0 <= p < len(ctls):
            pg = ctls[p].get("geometry_abs") or ctls[p].get("geometry")
            if pg and (inter[0] >= pg[0] + pg[2]
                       or inter[1] >= pg[1] + pg[3]
                       or inter[0] + inter[2] <= pg[0]
                       or inter[1] + inter[3] <= pg[1]):
                return True
    # 透明 Label 對齊水平界: 已存字型, 單行, WordWrap False,
    # 字寬上界 1.2em/字元 (含 & 加速鍵不計), 對齊左: inter 在
    # 文字右界外; 對齊右: inter 在文字左界外; 置中: 兩側外
    for lab in (c, o):
        if lab.get("class_name") != "Label":
            continue
        app = lab.get("appearance") or {}
        conf = app.get("confidence") or {}
        g = lab.get("geometry_abs") or lab.get("geometry")
        cap = lab.get("caption") or ""
        font = app.get("font") or {}
        bs = app.get("border_style")
        if bs is None:
            bs = app.get("border_style_default")
        if not (g and cap and "\n" not in cap
                and app.get("back_style") == 0
                and conf.get("back_style") == "證實"
                and bs == 0 and conf.get("border_style") in
                ("證實", "預設證實")
                and font.get("size") and conf.get("font") == "證實"
                and app.get("word_wrap") is False
                and conf.get("word_wrap") in ("證實", "預設證實")):
            continue
        align = app.get("alignment")
        if align is None:
            align = app.get("alignment_default")
        if conf.get("alignment") not in ("證實", "預設證實"):
            continue
        text = cap.replace("&", "", 1)
        tw = int(len(text) * font["size"] * 20 * 1.2 + 0.999)
        if align == 0 and inter[0] >= g[0] + tw:
            return True
        if align == 1 and inter[0] + inter[2] <= g[0] + g[2] - tw:
            return True
        if align == 2:
            cx = g[0] + g[2] / 2
            if inter[0] + inter[2] <= cx - tw / 2 \
                    or inter[0] >= cx + tw / 2:
                return True
    # Shape 橢圓/圓透明填色: inter 全在橢圓外 (最近點距離)
    for shp in (c, o):
        if shp.get("class_name") != "Shape":
            continue
        app = shp.get("appearance") or {}
        conf = app.get("confidence") or {}
        g = shp.get("geometry_abs") or shp.get("geometry")
        back = app.get("back_style")
        if back is None:
            back = app.get("back_style_default")
        if not (g and app.get("shape") in (2, 3) and back == 0
                and conf.get("back_style") in ("證實", "預設證實")
                and app.get("fill_style") != 0):
            continue
        # inter 矩形與橢圓 (含邊框寬) 不交: 橢圓方程在 inter
        # 上最小值 >1 (凸函數, 最小在 clamp 中心投影近似:
        # 取 inter 內離中心最近點)
        cx, cy = g[0] + g[2] / 2, g[1] + g[3] / 2
        rx, ry = g[2] / 2, g[3] / 2
        if rx <= 0 or ry <= 0:
            continue
        nx = min(max(cx, inter[0]), inter[0] + inter[2])
        ny = min(max(cy, inter[1]), inter[1] + inter[3])
        if ((nx - cx) / rx) ** 2 + ((ny - cy) / ry) ** 2 > 1.05:
            return True
    return False

gain = collections.Counter(); ex = []
for r in rows:
    for f in r["forms"]:
        ctls = f["controls"]
        def clean(c):
            a = c.get("appearance") or {}
            return bool(c.get("geometry") and a.get("visible") is not False
                        and not c.get("outside_form_full")
                        and c.get("class_name") not in
                        ("Menu", "Timer", "VBX:CommonDialog"))
        clean_ctls = [c for c in ctls if clean(c)]
        anc = []
        for c in ctls:
            s = set(); p = c.get("parent_pos"); seen = 0
            while p is not None and 0 <= p < len(ctls) and seen < 64:
                s.add(p); p = ctls[p].get("parent_pos"); seen += 1
            anc.append(s)
        pos_of = {id(c): i for i, c in enumerate(ctls)}
        for i, c in enumerate(ctls):
            if not c.get("geometry") or not clean(c):
                continue
            if (c.get("zorder_evidence") or {}).get(
                    "confidence") == "證實":
                continue
            g = c.get("geometry_abs") or c["geometry"]
            others = []
            for o in clean_ctls:
                if o is c:
                    continue
                og = o.get("geometry_abs") or o["geometry"]
                ix0, iy0 = max(g[0], og[0]), max(g[1], og[1])
                ix1 = min(g[0] + g[2], og[0] + og[2])
                iy1 = min(g[1] + g[3], og[1] + og[3])
                if ix1 > ix0 and iy1 > iy0:
                    others.append((o, (ix0, iy0, ix1 - ix0, iy1 - iy0)))
            if not others:
                continue
            def ok(o, inter):
                oi = pos_of[id(o)]
                return (oi in anc[i] or i in anc[oi]
                        or D._fp_draws_nothing_proven(o)
                        or subset_ext(c, o, inter, f.get("geometry"), ctls)
                        or (D._fp_flat_paint_color_at(c, inter)
                            and D._fp_flat_paint_color_at(c, inter)
                            == D._fp_flat_paint_color_at(o, inter)))
            if all(ok(o, inter) for o, inter in others):
                gain[c.get("class_name")] += 1
                if len(ex) < 20:
                    ex.append((r["sample"], f["name"], c.get("class_name"),
                               c.get("name"),
                               [o.get("class_name") for o, _ in others]))
print("z_gain2 total", sum(gain.values()), gain.most_common())
for e in ex:
    print(" ", e)
