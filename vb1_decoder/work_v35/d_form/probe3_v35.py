#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v35D probe3: z flat-at 普查 + FrameLout 影響 + 欄位盤點 (靜態快取)。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))

def clean(c):
    a = c.get("appearance") or {}
    return bool(c.get("geometry") and a.get("visible") is not False
                and not c.get("outside_form_full")
                and c.get("class_name") not in ("Menu", "Timer", "VBX:CommonDialog"))

def cap_empty_proven(c):
    return bool(c.get("caption") == "" and (
        c.get("caption_confidence") in ("證實", "預設證實")
        or c.get("caption_source") in ("ff00", "ff00-seq", "caption-absent-empty-proven",
                                       "vbx-prop11-seq", "vbx-prop15-seq")))

def flat_at(c, inter):
    """inter 區間 c 證實單色平塗回顏色, 否則 None (候選判準)。"""
    cls = c.get("class_name") or ""
    app = c.get("appearance") or {}
    conf = app.get("confidence") or {}
    if not app.get("parse_ok"):
        return None
    g = c.get("geometry_abs") or c.get("geometry")
    if not g:
        return None
    inset = lambda m: (inter[0] >= g[0] + m and inter[1] >= g[1] + m
                       and inter[0] + inter[2] <= g[0] + g[2] - m
                       and inter[1] + inter[3] <= g[1] + g[3] - m)
    col = app.get("back_color") or app.get("back_color_default")
    col_ok = col and conf.get("back_color") in ("證實", "預設證實")
    bs = app.get("border_style")
    if bs is None:
        bs = app.get("border_style_default")
    bs_ok = conf.get("border_style") in ("證實", "預設證實")
    if cls == "Label" and cap_empty_proven(c) and col_ok:
        back = app.get("back_style")
        if back is None:
            back = app.get("back_style_default")
        if back == 1 and conf.get("back_style") in ("證實", "預設證實"):
            if bs == 0 and bs_ok:
                return col
            if bs == 1 and bs_ok and inset(30):
                return col
    if cls == "PictureBox" and col_ok and not any(
            p.get("payload_present") and not p.get("sentinel")
            for p in c.get("pictures") or []):
        if bs == 0 and bs_ok:
            return col
        if bs == 1 and bs_ok and inset(30):
            return col
    if cls == "Shape":
        # 矩形 (shape 缺存預設0?) + FillStyle 0 實心 + FillColor 證實/預設
        fcol = app.get("fill_color") or app.get("fill_color_default")
        if (app.get("shape") in (None, 0) and app.get("fill_style") == 0
                and fcol and conf.get("fill_color") in ("證實", "預設證實")
                and inset(max(app.get("border_width") or 1, 1) * 15 + 15)):
            return fcol
    if cls == "TextBox" and col_ok and c.get("text") == "" \
            and c.get("text_confidence") in ("證實", "預設證實") \
            and bs in (0, 1) and bs_ok and inset(45 if bs == 1 else 0):
        return col
    if cls == "Frame" and cap_empty_proven(c) and col_ok and inset(120):
        return col
    if cls == "VBX:SSPanel" and cap_empty_proven(c) and col_ok and inset(90):
        return col
    if cls in ("CheckBox", "OptionButton") and cap_empty_proven(c) and col_ok \
            and inter[0] >= g[0] + 270:
        return col
    if cls == "CommandButton" and cap_empty_proven(c) and col_ok \
            and app.get("back_color") and inset(60) \
            and not any(p.get("payload_present") for p in c.get("pictures") or []):
        return col
    return None

gain = collections.Counter(); gain_ex = []
fields = collections.Counter()
for r in rows:
    if r.get("error"):
        continue
    for f in r["forms"]:
        ctls = f.get("controls") or []
        if f.get("name") == "FormLout":
            print("FormLout geom", f.get("geometry"), "nctl", len(ctls))
            for c in ctls:
                if c.get("class_name") == "Frame" or c.get("parent_name"):
                    print("  ", c.get("class_name"), c.get("name"),
                          c.get("geometry"), "parent", c.get("parent_name"),
                          c.get("parent_pos"), "cap", c.get("caption"))
        anc = []
        for c in ctls:
            s = set(); p = c.get("parent_pos"); seen = 0
            while p is not None and 0 <= p < len(ctls) and seen < 64:
                s.add(p); p = ctls[p].get("parent_pos"); seen += 1
            anc.append(s)
        pos_of = {id(c): i for i, c in enumerate(ctls)}
        clean_ctls = [c for c in ctls if clean(c)]
        for pos, ctl in enumerate(ctls):
            cls = ctl.get("class_name") or ""
            app = ctl.get("appearance") or {}
            if cls in ("Shape", "VBX:SSPanel", "TextBox", "Frame"):
                fields[(cls, "shape", app.get("shape"),
                        (app.get("confidence") or {}).get("shape"),
                        "fill", app.get("fill_style"),
                        "bev", app.get("bevel_outer"), app.get("bevel_inner"),
                        "sb", app.get("scroll_bars"))] += 1
            ze = ctl.get("zorder_evidence") or {}
            if not ctl.get("geometry") or ze.get("confidence") != "推定" \
                    or not clean(ctl):
                continue
            g = ctl.get("geometry_abs") or ctl["geometry"]
            others = []
            for o in clean_ctls:
                if o is ctl:
                    continue
                og = o.get("geometry_abs") or o["geometry"]
                ix0, iy0 = max(g[0], og[0]), max(g[1], og[1])
                ix1 = min(g[0] + g[2], og[0] + og[2])
                iy1 = min(g[1] + g[3], og[1] + og[3])
                if ix1 > ix0 and iy1 > iy0:
                    others.append((o, (ix0, iy0, ix1 - ix0, iy1 - iy0)))
            if not others:
                continue
            # 全部對象: 祖先/後代 或 flat_at 同色 (本體 flat_at 逐對象)
            ok = True; kinds = []
            for o, inter in others:
                if pos_of[id(o)] in anc[pos] or pos in anc[pos_of[id(o)]]:
                    kinds.append("anc"); continue
                fc, fo = flat_at(ctl, inter), flat_at(o, inter)
                if fc and fo and fc == fo:
                    kinds.append((cls, o.get("class_name"))); continue
                ok = False; break
            if ok:
                gain[(cls, tuple(sorted(set(str(k) for k in kinds))))] += 1
                if len(gain_ex) < 15:
                    gain_ex.append((r["sample"], f.get("name"), cls,
                                    ctl.get("name"), kinds))
print("z_flat_at_gain", sum(gain.values()))
for k, v in gain.most_common(30):
    print(" ", v, k)
print(gain_ex)
for k, v in fields.most_common(25):
    print("FIELD", v, k)
