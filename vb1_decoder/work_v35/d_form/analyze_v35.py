#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v24 C 分析：重疊/溢出同口徑（stats_v20 new）+ 字型/邊框/z-order 普查。
用法 analyze_v24.py rows.pkl label [out.json]。樣本只靜態分析不執行。"""
import collections, json, os, pickle, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v17/audit"))
sys.path.insert(0, os.path.join(ROOT, "work_v19"))
sys.path.insert(0, os.path.join(ROOT, "work_v20/b_form"))
sys.path.insert(0, os.path.join(ROOT, "work_v22/b_form"))
from audit_visual import text_width_px
from stats_v19 import wrap_lines, WRAP_CLASSES
from stats_v20 import analyze, CONTAINER, DECOR, INTERACT
from analyze_v22 import drawn_set, NONVISUAL

# 型別表 font pid（v23 本體 _FP_PROP_TYPES 盤點，寫死供普查對照）
FONT_PIDS = {"CheckBox":[12],"ComboBox":[12],"CommandButton":[11],
 "DirListBox":[16],"DriveListBox":[16],"FileListBox":[23],"Form":[12],
 "Frame":[12],"Label":[12],"ListBox":[11],"OptionButton":[12],
 "PictureBox":[12],"TextBox":[12],"VBX:FXLabel":[10],"VBX:Grid":[10],
 "VBX:Label3D":[12],"VBX:Mh3dLabel":[9],"VBX:MhThreed":[11],
 "VBX:SSCheck":[12],"VBX:SSCommand":[12],"VBX:SSFrame":[12],
 "VBX:SSOption":[12],"VBX:SSPanel":[12,16],"VBX:VideoSoftElastic":[17],
 "VBX:ctCHECK":[17],"VBX:ctTIPS":[6],"VBX:vsInForm":[7],"VBX:vsPrinter":[4]}
BORDER_CAND = {"Form":34,"Label":19,"TextBox":19,"PictureBox":36,"Image":15,
 "Shape":13,"Line":11,"VBX:Grid":41,"VBX:GRAPH":14,"VBX:ImageMan":18,
 "VBX:MDIChild":14,"VBX:MMControl":1,"VBX:Mh3dLabel":28}

def subsets(rows):
    return (("all92", [r for r in rows if r["group"] not in
                        ("v20blind34","v22blind21","v23blind19")]),
            ("all126", [r for r in rows if r["group"] not in
                         ("v22blind21","v23blind19")]),
            ("all166", rows))

def census(rows):
    """字型/邊框/z-order/溢出/重疊細分（clean drawn new 口徑）。"""
    font_cls = collections.Counter(); font_missed = collections.Counter()
    font_names = collections.Counter(); border_cls = collections.Counter()
    border_vals = collections.Counter(); zorder = collections.Counter()
    ov_cls = collections.Counter(); ov_sample = collections.Counter()
    ov_fontsrc = collections.Counter(); ov_ratio = collections.Counter()
    ov_examples = []
    sub = collections.Counter(); pair_cls = collections.Counter()
    pair_sample = collections.Counter(); examples = collections.defaultdict(list)
    drawn_cls = collections.Counter()
    shown = overflow = 0
    for r in rows:
        if r.get("error"): continue
        for f in r["forms"]:
            # 表單本身字型/邊框
            for ctl in [f] + list(f["controls"]):
                app = ctl.get("appearance") or {}
                cls = ctl.get("class_name") or ("Form" if ctl is f else "?")
                props = app.get("props") or {}
                if app.get("font"):
                    font_cls[(cls, "parsed")] += 1
                    font_names[(app["font"].get("name") or "?")] += 1
                else:
                    # props 中有 font 型別值（tuple list 長3）但 appearance 未讀
                    hit = [p for p in FONT_PIDS.get(cls, [])
                           if isinstance(props.get(str(p)), list)
                           and len(props[str(p)]) == 3]
                    if hit:
                        font_missed[(cls, tuple(hit))] += 1
                        font_cls[(cls, "missed_in_props")] += 1
                    else:
                        font_cls[(cls, "none")] += 1
                bp = BORDER_CAND.get(cls)
                if bp is not None:
                    if app.get("border_style") is not None:
                        border_cls[(cls, "parsed")] += 1
                        border_vals[(cls, app["border_style"])] += 1
                    elif str(bp) in props:
                        border_cls[(cls, "stored_not_parsed")] += 1
                        border_vals[(cls, props[str(bp)])] += 1
                    else:
                        border_cls[(cls, "not_stored")] += 1
                ze = ctl.get("zorder_evidence") or {}
                if ze:
                    zorder[("confidence", ze.get("confidence"))] += 1
                    zorder[("overlap>0", bool(ze.get("overlap_count")))] += 1
                    zorder[("parent", ze.get("parent_name") is not None)] += 1
            drawn = drawn_set(f)
            for ctl in drawn:
                drawn_cls[ctl.get("class_name") or "?"] += 1
                cap = (ctl.get("caption") or "").replace("&", "")
                if not cap: continue
                shown += 1
                ag = ctl.get("geometry_abs") or ctl["geometry"]
                app = ctl.get("appearance") or {}; fd = app.get("font")
                size = fd["size"] if fd else 8.25; px = size*20/15.0
                bold = bool(fd and fd.get("bold"))
                wpx = text_width_px(cap, px, bold)
                width_px = ag[2]/15.0; height_px = ag[3]/15.0
                cls = ctl.get("class_name") or ""
                eff_w = max(width_px-px, 1) if cls in (
                    "CheckBox","OptionButton","VBX:SSCheck","VBX:SSOption") \
                    else width_px
                is_ov = False
                if cls in WRAP_CLASSES:
                    lines = wrap_lines(cap, px, bold, eff_w)
                    is_ov = lines*px*1.25 > height_px + px*0.3
                elif wpx > eff_w:
                    is_ov = True
                if is_ov:
                    overflow += 1
                    ov_cls[cls] += 1; ov_sample[r["sample"]] += 1
                    ov_fontsrc["parsed" if fd else "default8.25"] += 1
                    ratio = wpx/max(eff_w, 1)
                    ov_ratio[">2" if ratio > 2 else "1.5-2" if ratio > 1.5
                             else "1.1-1.5" if ratio > 1.1 else "<=1.1"] += 1
                    if len(ov_examples) < 25:
                        ov_examples.append((r["sample"], f.get("name"), cls,
                            ctl["name"], ag, cap[:40],
                            (fd or {}).get("name"), round(ratio, 2)))
            for i in range(len(drawn)):
                a = drawn[i]; ga = a.get("geometry_abs") or a["geometry"]
                for b in drawn[i+1:]:
                    gb = b.get("geometry_abs") or b["geometry"]
                    ix = max(0, min(ga[0]+ga[2], gb[0]+gb[2])-max(ga[0], gb[0]))
                    iy = max(0, min(ga[1]+ga[3], gb[1]+gb[3])-max(ga[1], gb[1]))
                    if ga[2]*ga[3] <= 0 or gb[2]*gb[3] <= 0: continue
                    ia = ix*iy
                    if ia <= 0.5*min(ga[2]*ga[3], gb[2]*gb[3]): continue
                    if a.get("parent_name") == b["name"] or \
                       b.get("parent_name") == a["name"]: continue
                    ca, cb = a.get("class_name") or "?", b.get("class_name") or "?"
                    pair_cls[tuple(sorted((ca, cb)))] += 1
                    pair_sample[r["sample"]] += 1
                    anc = id(b) in {id(x) for x in a["_anc"]} or \
                          id(a) in {id(x) for x in b["_anc"]}
                    if anc: k = "A_ancestor_descendant"
                    elif ca in NONVISUAL or cb in NONVISUAL:
                        k = "H_nonvisual_involved"
                    elif ca in ("Line","Shape") or cb in ("Line","Shape"):
                        k = "I_line_shape_bbox"
                    elif (a.get("appearance") or {}).get("back_style") == 0 or \
                         (b.get("appearance") or {}).get("back_style") == 0:
                        k = "J_transparent_label"
                    else:
                        iou = ia/(ga[2]*ga[3]+gb[2]*gb[3]-ia)
                        contain_a = ia/(gb[2]*gb[3]); contain_b = ia/(ga[2]*ga[3])
                        if (contain_a > 0.95 and ca in CONTAINER) or \
                           (contain_b > 0.95 and cb in CONTAINER):
                            k = "B_container_contains"
                        elif iou > 0.85: k = "C_same_rect_stacked"
                        elif (contain_a > 0.95 or contain_b > 0.95) and \
                             (ca in DECOR or cb in DECOR):
                            k = "E1_decor_contains"
                        elif ca in DECOR or cb in DECOR:
                            k = "E2_decor_overlap"
                        elif ca in INTERACT and cb in INTERACT:
                            k = "F_interactive_candidate"
                        else: k = "G_other"
                    sub[k] += 1
                    if len(examples[k]) < 6:
                        examples[k].append((r["sample"], f.get("name"), ca,
                            a["name"], ga, cb, b["name"], gb))
    return {"font_cls": {str(k): v for k, v in font_cls.most_common()},
            "font_missed": {str(k): v for k, v in font_missed.most_common()},
            "font_names_top": font_names.most_common(25),
            "border_cls": {str(k): v for k, v in border_cls.most_common()},
            "border_vals": {str(k): v for k, v in border_vals.most_common()},
            "zorder": {str(k): v for k, v in zorder.items()},
            "text_shown": shown, "text_overflow": overflow,
            "ov_cls": ov_cls.most_common(), "ov_sample": ov_sample.most_common(15),
            "ov_fontsrc": dict(ov_fontsrc), "ov_ratio": dict(ov_ratio),
            "ov_examples": ov_examples,
            "overlap_sub": dict(sub), "overlap_sum": sum(sub.values()),
            "pair_cls_top": [(list(k), v) for k, v in pair_cls.most_common(20)],
            "pair_sample_top": pair_sample.most_common(15),
            "overlap_examples": {k: v for k, v in examples.items()},
            "drawn_cls": drawn_cls.most_common()}

def main():
    rows = pickle.load(open(sys.argv[1], "rb"))
    label = sys.argv[2] if len(sys.argv) > 2 else sys.argv[1]
    out = {"label": label, "subsets": {}}
    for grp, subset in subsets(rows):
        c, cat, _ev = analyze(subset)
        cen = census(subset)
        out["subsets"][grp] = {"n": len(subset), "counter": c,
                               "overlap_cat": cat, "census": cen}
        print(f"[{label} {grp}] n={len(subset)} counter="
              f"{json.dumps(c, ensure_ascii=False)}")
        print(f"[{label} {grp}] overlap_cat={cat} sum={sum(cat.values())}")
        print(f"[{label} {grp}] overlap_sub={cen['overlap_sub']} "
              f"sum={cen['overlap_sum']}")
        print(f"[{label} {grp}] overflow {cen['text_overflow']}/"
              f"{cen['text_shown']} ov_cls={cen['ov_cls'][:10]}")
        print(f"[{label} {grp}] font_missed={cen['font_missed']}")
        print(f"[{label} {grp}] border_cls={cen['border_cls']}")
        print(f"[{label} {grp}] border_vals={cen['border_vals']}")
        print(f"[{label} {grp}] zorder={cen['zorder']}")
    if len(sys.argv) > 3:
        json.dump(out, open(sys.argv[3], "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1, default=str)
        print("wrote", sys.argv[3])

if __name__ == "__main__":
    main()
