#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v30 D probe1: 推定池逐維度組成 (讀 rows pkl, 靜態)。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
TEXT = {"Label","CommandButton","CheckBox","OptionButton","Frame",
 "VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck","VBX:SSOption",
 "VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox","TextBox",
 "ListBox","ComboBox","DriveListBox","DirListBox","FileListBox",
 "VBX:Grid","VBX:GRAPH","VBX:ClfFld100","VBX:TxtWnd"}
font_inf = collections.Counter(); font_cap = collections.Counter()
font_stored_vals = collections.Counter(); font_missing_h = collections.Counter()
color_inf = collections.Counter(); border_inf = collections.Counter()
z_inf = collections.Counter(); menu_inf = []; cap_inf = []
coord_inf = collections.Counter(); pic_inf = collections.Counter()
form_color = collections.Counter(); stored_font_by_cls = collections.Counter()
missing_font_by_cls = collections.Counter()
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        fa = f.get("appearance") or {}
        if f.get("geometry"):
            if fa.get("back_color") is not None:
                form_color[("stored", (fa.get("confidence") or {}).get("back_color"))] += 1
            elif fa.get("back_color_default") is not None:
                form_color[("default",)] += 1
            else:
                form_color[("approx", r["sample"])] += 1
        for c in f["controls"]:
            cls = c.get("class_name") or ""
            app = c.get("appearance") or {}; conf = app.get("confidence") or {}
            geom = c.get("geometry")
            if cls == "Menu":
                me = c.get("menu_evidence") or {}
                if me.get("confidence") != "證實":
                    menu_inf.append((r["sample"], f.get("name"), c.get("name"),
                        c.get("caption"), c.get("caption_source"),
                        c.get("menu_level"), c.get("menu")))
                continue
            if cls in ("Timer", "VBX:CommonDialog"): continue
            # coord
            gc = (c.get("geometry_evidence") or {}).get("confidence")
            if geom and gc != "證實":
                coord_inf[(cls, gc, str(c.get("geometry_source"))[:60])] += 1
            if not geom:
                coord_inf[(cls, "geom_none", str(c.get("missing"))[:40])] += 1
            # caption inferred
            if c.get("caption_confidence") not in ("證實", "預設證實") and \
               c.get("caption_source") not in ("ff00","ff00-seq","vbx-prop11-seq",
                   "vbx-prop15-seq","vbx-prop22-seq","vbx-prop33-seq", None):
                cap_inf.append((r["sample"], cls, c.get("name"), c.get("caption"),
                                c.get("caption_source")))
            # font
            if cls in TEXT and geom:
                fd = app.get("font")
                if fd:
                    stored_font_by_cls[cls] += 1
                    font_stored_vals[(fd.get("name"), fd.get("size"),
                                      fd.get("style_bits"))] += 1
                else:
                    missing_font_by_cls[cls] += 1
                    fe = c.get("font_evidence") or {}
                    if fe.get("confidence") != "證實":
                        cap = c.get("caption")
                        font_inf[cls] += 1
                        font_cap[(cls, "cap_none" if cap is None else
                                  "cap_empty" if cap == "" else "cap_text",
                                  c.get("caption_source"))] += 1
                        if geom[3]:
                            font_missing_h[(cls, geom[3])] += 1
            # color approx classes: no stored/default used
            # border approx
            # z
            ze = c.get("zorder_evidence") or {}
            if geom and ze.get("confidence") != "證實":
                z_inf[(cls, ze.get("overlap_clean_count"))] += 1
            for p in c.get("pictures") or []:
                if p.get("prop") == 0x2B:
                    pic_inf[("dragicon", cls)] += 1
        for p in f.get("pictures") or []:
            if p.get("prop") == 0x23 and not p.get("sentinel"):
                pic_inf[("form_icon", p.get("width"), p.get("height"),
                         p.get("decode_ok"), p.get("decode_partial"))] += 1
print("== font inferred (no font, not proven-irrelevant) by cls")
for k, v in font_inf.most_common(): print(k, v)
print("== font inferred caption kinds")
for k, v in font_cap.most_common(30): print(k, v)
print("== stored font values top")
for k, v in font_stored_vals.most_common(20): print(k, v)
print("== stored/missing font by cls")
for cls in sorted(set(stored_font_by_cls) | set(missing_font_by_cls)):
    print(cls, "stored", stored_font_by_cls[cls], "missing", missing_font_by_cls[cls])
print("== missing-font height top (Label/CommandButton/CheckBox)")
for cls in ("Label", "CommandButton", "CheckBox", "OptionButton", "TextBox"):
    hs = [(h, n) for (c2, h), n in font_missing_h.items() if c2 == cls]
    print(cls, sorted(hs, key=lambda x: -x[1])[:8])
print("== coord inferred/none")
for k, v in coord_inf.most_common(40): print(k, v)
print("== caption inferred", cap_inf[:10])
print("== menu inferred", len(menu_inf))
for m in menu_inf: print(m)
print("== form color", form_color.most_common(20))
print("== pic", pic_inf.most_common(20))
print("== z inferred total", sum(z_inf.values()))
zc = collections.Counter()
for (cls, n), v in z_inf.items(): zc[cls] += v
print(zc.most_common(20))
