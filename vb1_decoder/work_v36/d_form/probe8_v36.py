#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D probe8: 候選 z 平塗擴充模擬 + font 特殊 + color approx 組成。
讀 v35 rows_after, 只靜態。flat_at 邏輯複刻 v35 + 候選擴充。"""
import collections, pickle, sys
sys.path.insert(0, "pkg_before")
import vb1_decoder as D
rows = pickle.load(open("../../work_v35/d_form/rows_after.pkl", "rb"))
for _r in rows:  # collect 剝除 payload, 以 payload_present 還原判準
    for _f in _r["forms"]:
        for _c in _f["controls"]:
            for _p in _c.get("pictures") or []:
                if _p.get("payload_present"):
                    _p["payload"] = b"x"

def cap_empty(c):
    return bool(c.get("caption") == "" and (
        c.get("caption_confidence") in ("證實", "預設證實")
        or c.get("caption_source") in (
            "ff00", "ff00-seq", "caption-absent-empty-proven",
            "vbx-prop11-seq", "vbx-prop15-seq")))

def flat_ext(c, inter):
    """候選: 有字控制項重疊區避開字形帶的平塗。回顏色或 None。"""
    base = D._fp_flat_paint_color_at(c, inter)
    if base:
        return base
    cls = c.get("class_name") or ""
    app = c.get("appearance") or {}
    conf = app.get("confidence") or {}
    g = c.get("geometry_abs") or c.get("geometry")
    if not g or not app.get("parse_ok"):
        return None
    col = app.get("back_color") or app.get("back_color_default")
    col_ok = bool(col and conf.get("back_color") in ("證實", "預設證實"))
    font = app.get("font") or {}
    size = font.get("size")
    band = int(size * 20 * 1.5 + 0.999) if size else None
    bs = app.get("border_style")
    if bs is None:
        bs = app.get("border_style_default")
    bs_ok = conf.get("border_style") in ("證實", "預設證實")
    def inset(m):
        return (inter[0] >= g[0] + m and inter[1] >= g[1] + m
                and inter[0] + inter[2] <= g[0] + g[2] - m
                and inter[1] + inter[3] <= g[1] + g[3] - m)
    cap = c.get("caption") or ""
    # Label 有字不透明: inter 全在字形帶下方 (單行, WordWrap False)
    if cls == "Label" and cap and "\n" not in cap and col_ok and band \
            and conf.get("font") == "證實" \
            and app.get("word_wrap") is False \
            and conf.get("word_wrap") in ("證實", "預設證實"):
        back = app.get("back_style")
        if back is None:
            back = app.get("back_style_default")
        if back == 1 and conf.get("back_style") in ("證實", "預設證實") \
                and bs in (0, 1) and bs_ok \
                and inter[1] >= g[1] + band and inset(30 if bs == 1 else 0):
            return col
        return None
    # Frame/SSPanel 有字: inter 內縮且在 caption 帶下方
    if cls in ("Frame", "VBX:SSPanel") and cap and col_ok and band \
            and conf.get("font") == "證實" \
            and inter[1] >= g[1] + band and inset(120 if cls == "Frame" else 90):
        return col
    # CheckBox/Option 有字: inter 在字形盒右側且字形帶下方
    if cls in ("CheckBox", "OptionButton") and cap and "\n" not in cap \
            and col_ok and band and conf.get("font") == "證實" \
            and inter[0] >= g[0] + 270 and inter[1] >= g[1] + band:
        return col
    # TextBox 有字單行: inter 在首行帶下方
    if cls == "TextBox" and c.get("text") and col_ok and band \
            and conf.get("font") == "證實" \
            and app.get("multi_line") is False \
            and conf.get("multi_line") in ("證實", "預設證實") \
            and bs in (0, 1) and bs_ok \
            and inter[1] >= g[1] + band and inset(45 if bs == 1 else 0):
        return col
    # CommandButton 有字: inter 全在置中字形帶上方或下方, 內縮斜邊
    if cls == "CommandButton" and cap and "\n" not in cap and band \
            and conf.get("font") == "證實" \
            and app.get("back_color") \
            and conf.get("back_color") == "證實" and inset(60) \
            and not any(p.get("payload") for p in c.get("pictures") or []):
        cy = g[1] + g[3] / 2
        if inter[1] + inter[3] <= cy - band / 2 \
                or inter[1] >= cy + band / 2:
            return app["back_color"]
        return None
    # Shape 橢圓/圓實心: inter 四角在橢圓內 (內縮邊框)
    if cls == "Shape" and app.get("shape") in (2, 3) \
            and app.get("fill_style") == 0:
        fcol = app.get("fill_color") or app.get("fill_color_default")
        if fcol and conf.get("fill_color") in ("證實", "預設證實"):
            m = max(app.get("border_width") or 1, 1) * 15 + 15
            cx, cy = g[0] + g[2] / 2, g[1] + g[3] / 2
            rx, ry = g[2] / 2 - m, g[3] / 2 - m
            if rx > 0 and ry > 0 and all(
                    ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1
                    for x in (inter[0], inter[0] + inter[2])
                    for y in (inter[1], inter[1] + inter[3])):
                return fcol
        return None
    return None

z_gain = collections.Counter(); z_gain_ex = []
font_special = collections.Counter(); color_approx = collections.Counter()
for r in rows:
    for f in r["forms"]:
        ctls = f["controls"]  # parent_pos 為原始索引, 不可過濾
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
            cls = c.get("class_name") or ""
            app = c.get("appearance") or {}
            geom = c.get("geometry")
            # font 特殊
            if geom and not app.get("font") and (c.get("font_evidence")
                    or {}).get("confidence") != "證實" \
                    and cls not in ("Menu", "Timer", "VBX:CommonDialog",
                                    "PictureBox", "Image", "Line", "Shape"):
                cap = c.get("caption") or ""
                txt = c.get("text") or ""
                if geom[3] <= 60:
                    font_special[("height<=60", cls, geom[3])] += 1
                if geom[2] <= 60:
                    font_special[("width<=60", cls, geom[2])] += 1
                if cap and cap.replace("&", "").strip() == "":
                    font_special[("cap_amp_only", cls, repr(cap))] += 1
                if txt and txt.replace("&", "").strip() == "":
                    font_special[("txt_amp_only", cls, repr(txt))] += 1
            # z 候選
            zev = c.get("zorder_evidence") or {}
            if not geom or not clean(c) or zev.get("confidence") == "證實":
                continue
            g = c.get("geometry_abs") or geom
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
            def ok(o, inter, fn):
                oi = pos_of[id(o)]
                return (oi in anc[i] or i in anc[oi]
                        or D._fp_draws_nothing_proven(o)
                        or (fn(c, inter) and fn(c, inter) == fn(o, inter)))
            if all(ok(o, inter, flat_ext) for o, inter in others):
                z_gain[cls] += 1
                if len(z_gain_ex) < 15:
                    z_gain_ex.append((r["sample"], f["name"], cls,
                                      c.get("name"),
                                      [o.get("class_name") for o, _ in others]))
print("z_gain total", sum(z_gain.values()), z_gain.most_common())
for e in z_gain_ex:
    print(" ", e)
print("font_special", font_special.most_common(30))
