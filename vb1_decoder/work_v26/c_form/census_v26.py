#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 C 普查：rows_before.pkl 推定桶逐類/字型儲存分布/caption 缺存/
選單/z-order 重疊實例/VBX flood·font3d 儲存/溢出模型。只讀快取。"""
import collections, pickle, re, sys

rows = pickle.load(open(sys.argv[1], "rb"))
CAP = {"Label", "CommandButton", "CheckBox", "OptionButton", "Frame",
       "VBX:SSCommand", "VBX:SSPanel", "VBX:SSFrame", "VBX:SSCheck",
       "VBX:SSOption", "VBX:MhThreed", "VBX:Label3D", "VBX:Mh3dButn",
       "VBX:CGroupBox"}
TEXT = CAP | {"TextBox", "ListBox", "ComboBox", "DriveListBox",
              "DirListBox", "FileListBox", "VBX:Grid", "VBX:GRAPH",
              "VBX:ClfFld100", "VBX:TxtWnd"}
NONVIS = {"Menu", "Timer", "VBX:CommonDialog"}

def is_ph(c):
    m = c.get("missing") or ""
    return "空名槽" in m or "無控制項記錄" in m

font_stored = collections.Counter()      # (ver,name,size,flag&15)
font_absent = collections.Counter()      # (ver,cls,parse_ok)
font_present_cls = collections.Counter()
cap = collections.Counter()              # (ver,cls,kind)
cap_examples = collections.defaultdict(list)
menu_c = collections.Counter()
z_c = collections.Counter()
vbx_props = collections.Counter()        # (cls,pid) stored nonzero
color_inf = collections.Counter()
border_inf = collections.Counter()
form_font = collections.Counter()
ctl_font_vs_form = collections.Counter()
for r in rows:
    if r.get("error"):
        continue
    ver = r["ver"]
    for form in r["forms"]:
        fapp = form.get("appearance") or {}
        ffd = fapp.get("font")
        form_font[(ver, (ffd or {}).get("name"),
                   (ffd or {}).get("size"))] += 1
        ctls = [c for c in form["controls"] if not is_ph(c)]
        # z overlap instances (clean-ish: geometry + visible not False)
        drawn = [c for c in ctls if c.get("geometry")
                 and c.get("class_name") not in NONVIS
                 and (c.get("appearance") or {}).get("visible") is not False
                 and not c.get("outside_form_full")]
        overlap_ids = set()
        pairs = 0
        for i, a in enumerate(drawn):
            ax, ay, aw, ah = a.get("geometry_abs") or a["geometry"]
            for b in drawn[i + 1:]:
                bx, by, bw, bh = b.get("geometry_abs") or b["geometry"]
                if min(ax + aw, bx + bw) > max(ax, bx) and \
                        min(ay + ah, by + bh) > max(ay, by):
                    pairs += 1
                    overlap_ids.add(id(a)); overlap_ids.add(id(b))
        z_c[("drawn_clean", ver)] += len(drawn)
        z_c[("overlap_pairs_clean", ver)] += pairs
        z_c[("overlap_instances_clean", ver)] += len(overlap_ids)
        z_c[("no_overlap_instances_clean", ver)] += \
            len(drawn) - len(overlap_ids)
        # sibling/parent structure
        for c in ctls:
            if c.get("geometry") and c.get("class_name") not in NONVIS:
                z_c[("depth", c.get("depth") or 0)] += 1
                z_c[("parent_known", c.get("parent_pos") is not None)] += 1
        for c in ctls:
            cls = c.get("class_name") or ""
            app = c.get("appearance") or {}
            if cls == "Menu":
                m = c.get("menu") or {}
                menu_c[("level", c.get("menu_level"))] += 1
                menu_c[("cap_src", c.get("caption_source"))] += 1
                menu_c[("level0_visible", c.get("menu_level") == 0,
                        m.get("visible"))] += 1
                menu_c[("mnemonic", "&" in (c.get("caption") or ""))] += 1
                menu_c[("window_list", m.get("window_list"))] += 1
                continue
            if cls in NONVIS:
                continue
            if cls in TEXT:
                fd = app.get("font")
                if fd:
                    font_stored[(ver, fd.get("name"), fd.get("size"),
                                 fd.get("style_bits"))] += 1
                    font_present_cls[cls] += 1
                    ctl_font_vs_form[("stored_eq_form", ver,
                                      bool(ffd) and fd.get("name") ==
                                      ffd.get("name") and
                                      fd.get("size") == ffd.get("size"))] += 1
                else:
                    font_absent[(ver, cls, app.get("parse_ok"))] += 1
                    ctl_font_vs_form[("absent_form_font", ver,
                                      (ffd or {}).get("name"),
                                      (ffd or {}).get("size"))] += 1
            if cls in CAP:
                src = c.get("caption_source") or "(none)"
                caption = c.get("caption")
                name = (c.get("name") or "").split("[")[0]
                if "absent" in src or "未儲存" in src:
                    kind = "absent"
                elif caption == "":
                    kind = "stored_empty"
                elif caption == name:
                    kind = "stored_eq_name"
                else:
                    kind = "stored_other"
                cap[(ver, cls, kind)] += 1
                cap[("src", src, cls)] += 1
                if kind == "absent" and len(cap_examples[cls]) < 6:
                    cap_examples[cls].append(
                        (r["sample"], form.get("name"), c.get("name"),
                         caption, src, app.get("parse_ok")))
            if cls.startswith("VBX:"):
                for pid, val in (app.get("props") or {}).items():
                    if val not in (None, 0, "", False):
                        vbx_props[(cls, pid)] += 1

print("== font stored (ver,name,size,style) top40")
for k, v in font_stored.most_common(40):
    print(" ", v, k)
print("font stored total", sum(font_stored.values()))
print("== font absent by ver/parse_ok")
agg = collections.Counter()
for (ver, cls, ok), v in font_absent.items():
    agg[(ver, ok)] += v
for k in sorted(agg, key=str):
    print(" ", k, agg[k])
print("font absent cls top", collections.Counter(
    {cls: sum(v for (vv, cc, ok), v in font_absent.items() if cc == cls)
     for cls in set(c for _, c, _ in font_absent)}).most_common(15))
print("== form font top15", form_font.most_common(15))
print("== ctl vs form font")
for k in sorted(ctl_font_vs_form, key=str):
    print(" ", k, ctl_font_vs_form[k])
print("== caption by ver/cls/kind")
for k in sorted(cap, key=str):
    if k[0] != "src":
        print(" ", k, cap[k])
print("== caption absent examples")
for cls, ex in cap_examples.items():
    print(" ", cls, ex)
print("== menu")
for k in sorted(menu_c, key=str):
    print(" ", k, menu_c[k])
print("== zorder")
for k in sorted(z_c, key=str):
    print(" ", k, z_c[k])
print("== VBX stored props of interest (SSPanel flood 30-34, font3d, shadow)")
for (cls, pid), v in sorted(vbx_props.items()):
    if cls in ("VBX:SSPanel", "VBX:SSCommand", "VBX:SSFrame",
               "VBX:SSCheck", "VBX:SSOption", "VBX:Label3D",
               "VBX:SSRibbon") and pid in (
            "24", "25", "26", "27", "28", "29", "30", "31", "32",
            "33", "34", "35", "36"):
        print(" ", cls, pid, v)
