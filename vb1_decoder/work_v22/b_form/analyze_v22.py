#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v22 B 詳細分解：重疊對逐類 + 文字溢出逐類 + 繪製集類別普查。
口徑同 work_v20/b_form/stats_v20.analyze 的 new（隱藏祖先移出、
重疊 >50% 較小者面積、排除直接父子名）。用法 analyze_v22.py rows.pkl [label]"""
import collections, json, os, pickle, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v17/audit"))
sys.path.insert(0, os.path.join(ROOT, "work_v19"))
sys.path.insert(0, os.path.join(ROOT, "work_v20/b_form"))
from audit_visual import text_width_px
from stats_v19 import wrap_lines, WRAP_CLASSES
from stats_v20 import analyze, CONTAINER, DECOR, INTERACT

NONVISUAL = {  # MODEL 無 Visible / 類別語意非視覺（推定，逐類見報告）
 "Timer","VBX:CommonDialog","VBX:CommDlg","VBX:MsgBlaster","VBX:VBMsg",
 "VBX:MsgHook","VBX:Init","VBX:Ctl3D","VBX:BLCtl3D","VBX:BLFormEx",
 "VBX:SSMenu","VBX:VBMailslots","VBX:VBIO","VBX:DBTTip","VBX:vsPrinter",
 "VBX:MhInvisible","VBX:PictureClip","VBX:CSFORM","VBX:vsInForm",
 "VBX:VideoSoftAwk","VBX:CSPict","VBX:ClfFld100"}
# GUI 已有專屬分支的類別（依 _draw_control 分支表盤點）
BRANCHED = {"CommandButton","Line","Label","TextBox","ListBox","ComboBox",
 "DriveListBox","DirListBox","FileListBox","PictureBox","Image","Frame",
 "CheckBox","OptionButton","Shape","HScrollBar","VScrollBar",
 "VBX:MhInvisible","VBX:PictureClip","VBX:SSPanel","VBX:MhThreed",
 "VBX:SSFrame","VBX:SSCommand","VBX:SSCheck","VBX:SSOption","VBX:MhCardDeck",
 "VBX:MMControl","VBX:Grid","VBX:ClfFld100","VBX:GRAPH","VBX:TxtWnd",
 "VBX:Label3D","VBX:Mh3dButn","VBX:VideoSoftElastic","VBX:ctCHECK",
 "VBX:SpinButton","VBX:Spin","VBX:MListBox","VBX:BL3DPush",
 "VBX:AniPushButton","VBX:PicBtn","VBX:ctTIPS","VBX:CGroupBox",
 "VBX:BLCtl3D","VBX:BLFormEx","VBX:vsInForm"}

def drawn_set(f):
    ctrls = f["controls"]; byname = {}
    for ctl in ctrls: byname.setdefault(ctl["name"], ctl)
    def chain(ctl):
        out = []; cur = ctl; seen = set()
        for _ in range(15):
            pp = cur.get("parent_pos"); pn = cur.get("parent_name"); nxt = None
            if pp is not None and 0 <= pp < len(ctrls): nxt = ctrls[pp]
            elif pn and pn in byname: nxt = byname[pn]
            if nxt is None or id(nxt) in seen: break
            seen.add(id(nxt)); out.append(nxt); cur = nxt
        return out
    drawn = []
    for ctl in ctrls:
        if not ctl.get("geometry") or ctl.get("menu"): continue
        app = ctl.get("appearance") or {}
        if app.get("visible") is False: continue
        if ctl.get("outside_form_full"): continue
        anc = chain(ctl); ctl["_anc"] = anc
        if any((a.get("appearance") or {}).get("visible") is False for a in anc):
            continue
        drawn.append(ctl)
    return drawn

def main():
    rows = pickle.load(open(sys.argv[1], "rb"))
    label = sys.argv[2] if len(sys.argv) > 2 else sys.argv[1]
    for grp, subset in (("all92", [r for r in rows if r["group"] != "v20blind34"]),
                        ("all126", rows)):
        c, cat, ev = analyze(subset)
        print(f"[{label} {grp}] counter={json.dumps(c, ensure_ascii=False)}")
        print(f"[{label} {grp}] overlap_cat={cat} sum={sum(cat.values())}")
    rows92 = [r for r in rows if r["group"] != "v20blind34"]
    # ---- 重疊詳細分解（92 支，new 口徑）----
    pair_cls = collections.Counter(); pair_sample = collections.Counter()
    sub = collections.Counter(); examples = collections.defaultdict(list)
    drawn_cls = collections.Counter(); drawn_nonvis = collections.Counter()
    for r in rows92:
        for f in r["forms"]:
            drawn = drawn_set(f)
            for ctl in drawn:
                drawn_cls[ctl.get("class_name") or "?"] += 1
                if (ctl.get("class_name") or "") in NONVISUAL:
                    drawn_nonvis[ctl.get("class_name")] += 1
            for i in range(len(drawn)):
                a = drawn[i]; ga = a.get("geometry_abs") or a["geometry"]
                for b in drawn[i+1:]:
                    gb = b.get("geometry_abs") or b["geometry"]
                    ix = max(0, min(ga[0]+ga[2], gb[0]+gb[2]) - max(ga[0], gb[0]))
                    iy = max(0, min(ga[1]+ga[3], gb[1]+gb[3]) - max(ga[1], gb[1]))
                    if ga[2]*ga[3] <= 0 or gb[2]*gb[3] <= 0: continue
                    ia = ix*iy
                    if ia <= 0.5*min(ga[2]*ga[3], gb[2]*gb[3]): continue
                    if a.get("parent_name") == b["name"] or b.get("parent_name") == a["name"]:
                        continue
                    ca, cb = a.get("class_name") or "?", b.get("class_name") or "?"
                    pair_cls[tuple(sorted((ca, cb)))] += 1
                    pair_sample[r["sample"]] += 1
                    anc = id(b) in {id(x) for x in a["_anc"]} or id(a) in {id(x) for x in b["_anc"]}
                    # 子分類（互斥優先序）
                    if anc: k = "A_ancestor_descendant"
                    elif ca in NONVISUAL or cb in NONVISUAL: k = "H_nonvisual_involved"
                    elif ca in ("Line", "Shape") or cb in ("Line", "Shape"): k = "I_line_shape_bbox"
                    elif (a.get("appearance") or {}).get("back_style") == 0 or \
                         (b.get("appearance") or {}).get("back_style") == 0: k = "J_transparent_label"
                    else:
                        iou = ia/(ga[2]*ga[3]+gb[2]*gb[3]-ia)
                        contain_a = ia/(gb[2]*gb[3]); contain_b = ia/(ga[2]*ga[3])
                        if (contain_a > 0.95 and ca in CONTAINER) or (contain_b > 0.95 and cb in CONTAINER):
                            k = "B_container_contains"
                        elif iou > 0.85: k = "C_same_rect_stacked"
                        elif (contain_a > 0.95 or contain_b > 0.95) and (ca in DECOR or cb in DECOR):
                            k = "E1_decor_contains"
                        elif ca in DECOR or cb in DECOR: k = "E2_decor_overlap"
                        elif ca in INTERACT and cb in INTERACT: k = "F_interactive_candidate"
                        else: k = "G_other"
                    sub[k] += 1
                    if len(examples[k]) < 8:
                        examples[k].append((r["sample"], f.get("name"), ca, a["name"], ga, cb, b["name"], gb))
    print("\n== 重疊子分類（92支，含非視覺/Line-Shape/透明標籤拆分）==")
    for k, v in sub.most_common(): print(k, v)
    print("sum", sum(sub.values()))
    print("\n== 重疊類別對 top30 ==")
    for k, v in pair_cls.most_common(30): print(k, v)
    print("\n== 重疊樣本 top15 ==")
    for k, v in pair_sample.most_common(15): print(k, v)
    for k in sorted(examples):
        print(f"\n-- examples {k}")
        for e in examples[k]: print("  ", e)
    print("\n== clean drawn 類別普查（92支）==")
    for k, v in drawn_cls.most_common(): print(k, v, "" if k in BRANCHED else "  <-- 無專屬分支(通用灰框)")
    print("drawn total", sum(drawn_cls.values()))
    print("nonvisual drawn", dict(drawn_nonvis), sum(drawn_nonvis.values()))
    # ---- 文字溢出詳細（92支）----
    ov_cls = collections.Counter(); ov_sample = collections.Counter()
    ov_font = collections.Counter(); ov_ratio = collections.Counter()
    ov_align = collections.Counter(); ov_examples = []
    shown = 0; overflow = 0
    for r in rows92:
        for f in r["forms"]:
            for ctl in drawn_set(f):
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
                eff_w = max(width_px-px, 1) if cls in ("CheckBox","OptionButton","VBX:SSCheck","VBX:SSOption") else width_px
                is_ov = False; ratio = None
                if cls in WRAP_CLASSES:
                    lines = wrap_lines(cap, px, bold, eff_w)
                    need = lines*px*1.25
                    if need > height_px + px*0.3: is_ov = True; ratio = need/max(height_px,1)
                elif wpx > eff_w:
                    is_ov = True; ratio = wpx/max(eff_w,1)
                if is_ov:
                    overflow += 1; ov_cls[cls] += 1; ov_sample[r["sample"]] += 1
                    ov_font[(fd.get("name") if fd else None, bool(fd))] += 1
                    ov_align[(cls, app.get("alignment"))] += 1
                    b = "<1.1" if ratio < 1.1 else "1.1-1.5" if ratio < 1.5 else "1.5-2" if ratio < 2 else ">2"
                    ov_ratio[b] += 1
                    if len(ov_examples) < 200:
                        ov_examples.append((r["sample"], f.get("name"), cls, ctl["name"],
                                            cap[:40], ag, fd, round(ratio,2), app.get("alignment"),
                                            app.get("props")))
    print(f"\n== 文字溢出（92支）{overflow}/{shown} = {100*overflow/max(shown,1):.2f}% ==")
    print("by class", ov_cls.most_common())
    print("by sample top15", ov_sample.most_common(15))
    print("by font", ov_font.most_common(20))
    print("by ratio", ov_ratio)
    print("by align", ov_align.most_common(20))
    json.dump({"overlap_sub": dict(sub), "pair_cls": [[list(k), v] for k, v in pair_cls.most_common()],
               "drawn_cls": drawn_cls.most_common(), "overflow": overflow, "shown": shown,
               "ov_cls": ov_cls.most_common(), "ov_examples": ov_examples},
              open(os.path.join(HERE, f"analyze_{label}.json"), "w"), ensure_ascii=False, indent=1, default=str)

if __name__ == "__main__":
    main()
