#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v41E VB4 16-bit 表單九維度（另列分母，不混入 92 支）。
用法 measure_vb4_v41.py <pkg_dir> <out.json>。11 支同 v39 清單。
分級：幾何/caption/Font 物件=證實；v41E 顏色/邊框 pid 語意
VB40016 propmap 證實 (stored=證實/缺存預設=預設證實,
固定 chrome 無 BorderStyle 槽證實同 VB1-3 border_render);
MIRROR=v40conservative 排除本輪新證實重現修前 52.02%。
z 依 preview zorder_evidence。"""
import collections, json, os, sys
CONS = os.environ.get('MIRROR') == 'v40conservative'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PKG = sys.argv[1]; OUT = sys.argv[2]
sys.path.insert(0, os.path.join(HERE, PKG))
import vb1_decoder as D, vb1_gui as G
SAMPLES = [
 ("QUOTEDAY", "work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
 ("WORDADAY", "work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
 ("APHVB423", "work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
 ("RUMMY516", "work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
 ("GINRUM16", "work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),
 ("TDEMO40", "work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
 ("T1VB416", "work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
 ("T2VB416", "work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
 ("fishoot", "work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),
 ("ctltk16", "work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
 ("SETUP1", "work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]
CAP = {"Label", "CommandButton", "CheckBox", "OptionButton", "Frame"}
TEXT = CAP | {"TextBox", "ListBox", "ComboBox", "DriveListBox",
              "DirListBox", "FileListBox", "PictureBox"}
M = collections.defaultdict(collections.Counter)
C = collections.Counter(); prev = collections.Counter()
for name, rel in SAMPLES:
    exe = os.path.join(ROOT, rel)
    rep = D.analyze(exe)
    forms = G.form_preview_data(rep, exe)
    C["samples"] += 1
    prev["preview_forms"] += len(forms)
    for pf in forms:
        for c in pf.get("controls") or []:
            prev["preview_controls"] += 1
            if c.get("geometry"):
                prev["prev_geometry"] += 1
            if c.get("geometry_abs"):
                prev["prev_geometry_abs"] += 1
            if c.get("caption"):
                prev["prev_caption"] += 1
            app = c.get("appearance") or {}
            if app.get("back_color") or app.get("back_color_default"):
                prev["prev_back_color"] += 1
            if app.get("fore_color") or app.get("fore_color_default"):
                prev["prev_fore_color"] += 1
            if app.get("border_style") is not None or \
                    app.get("border_style_default") is not None:
                prev["prev_border_style"] += 1
            if app.get("font"):
                prev["prev_font_stored"] += 1
            elif app.get("font_default"):
                prev["prev_font_default"] += 1
            if app.get("visible") is False:
                prev["prev_visible_false"] += 1
            _ac = (app.get("confidence") or {}).get(
                "appearance_style")
            if _ac in ("證實", "預設證實"):
                prev["prev_appearance_proven"] += 1
            if app.get("appearance_style") == 0:
                prev["prev_appearance_flat"] += 1
            if c.get("missing") is None and c.get("geometry"):
                prev["prev_drawable"] += 1
            if c.get("class_name") not in ("Menu", "Timer"):
                ze = c.get("zorder_evidence") or {}
                if not c.get("geometry"):
                    M["zorder"]["unresolved"] += 1
                elif ze.get("confidence") == "證實" and not (
                        CONS and ze.get("basis_band") not in (
                            "no_overlap_z_irrelevant",
                            "ancestor_descendant_z_proven")
                        and not c.get("outside_form_full")):
                    # 保守口徑排除 v41 Visible 證實衍生 z 新帶
                    M["zorder"]["proven"] += 1
                else:
                    M["zorder"]["inferred"] += 1
    for f in rep["forms"]:
        C["forms"] += 1
        fapp = f.get("appearance") or {}
        fconf = (fapp.get("confidence") or {}).get("back_color")
        M["color"]["proven" if fconf in ("證實", "預設證實")
                   and not CONS else
                   "inferred" if fconf in ("推定", "預設推定",
                                            "證實", "預設證實")
                   else "unresolved"] += 1
        for pic in f.get("pictures") or []:
            if not pic.get("sentinel"):
                C["pictures"] += 1
                M["picture"]["inferred"] += 1
        for c in f["control_records"]:
            cls = c.get("class_guess") or ""
            geom = c.get("geometry")
            app = c.get("appearance") or {}
            conf = app.get("confidence") or {}
            C["instances"] += 1
            if cls == "Menu":
                C["menus"] += 1
                M["menu"]["proven" if c.get("caption") is not None
                          else "inferred"] += 1
                continue
            if cls == "Timer":
                C["nonvisual"] += 1
                continue
            C["visual"] += 1
            ge = (c.get("geometry_evidence") or {}).get("confidence")
            M["coord"]["proven" if geom and ge == "證實" else
                       "inferred" if geom else "unresolved"] += 1
            size_ok = bool(geom and ((geom[2] > 0 and geom[3] > 0)
                                     or c.get("line_points")))
            M["size"]["proven" if size_ok and ge == "證實" else
                      "inferred" if geom else "unresolved"] += 1
            if cls in CAP:
                M["caption"]["proven"
                             if c.get("caption_confidence") == "證實"
                             else "inferred" if c.get("name")
                             else "unresolved"] += 1
            tiers = [conf.get(k) for k in
                     ("back_color", "fore_color", "border_color",
                      "fill_color")]
            if any(t in ("證實", "預設證實") for t in tiers) \
                    and not CONS:
                M["color"]["proven"] += 1
            elif any(t in ("推定", "預設推定", "證實",
                           "預設證實") for t in tiers):
                M["color"]["inferred"] += 1
            else:
                M["color"]["unresolved"] += 1
            if cls in TEXT:
                if app.get("font") and conf.get("font") == "證實":
                    M["font"]["proven"] += 1
                elif app.get("font") or app.get("font_default"):
                    M["font"]["inferred"] += 1
                else:
                    M["font"]["unresolved"] += 1
            if cls not in ("CheckBox", "OptionButton"):
                bc = conf.get("border_style")
                if (bc in ("證實", "預設證實")
                        or app.get("fixed_chrome_proven")) \
                        and not CONS:
                    M["border"]["proven"] += 1
                elif bc in ("推定", "預設推定", "證實",
                            "預設證實") or \
                        app.get("fixed_chrome_proven"):
                    M["border"]["inferred"] += 1
                else:
                    M["border"]["unresolved"] += 1
            for pic in c.get("pictures") or []:
                if not pic.get("sentinel"):
                    C["pictures"] += 1
                    M["picture"]["inferred"] += 1
out = {"pkg": PKG, "counters": dict(C), "preview": dict(prev),
       "dimensions": {}}
for k in ("coord", "size", "caption", "color", "font", "border",
          "zorder", "picture", "menu"):
    d = sum(M[k].values())
    out["dimensions"][k] = {
        "denominator": d, "proven": M[k]["proven"],
        "inferred": M[k]["inferred"],
        "unresolved": M[k]["unresolved"],
        "proven_pct": round(100 * M[k]["proven"] / d, 2) if d else None,
        "coverage_pct": round(
            100 * (M[k]["proven"] + M[k]["inferred"]) / d, 2)
        if d else None}
dims = [v["proven_pct"] for v in out["dimensions"].values()
        if v["denominator"]]
covs = [v["coverage_pct"] for v in out["dimensions"].values()
        if v["denominator"]]
out["equal_weight_proven_pct"] = round(sum(dims) / len(dims), 2)
out["equal_weight_coverage_pct"] = round(sum(covs) / len(covs), 2)
out["note"] = ("VB4 另列分母不混算 92 支；v41E 顏色/邊框 "
               "pid 語意 VB40016 propmap 證實；保守口徑 "
               "MIRROR=v40conservative 排除新證實")
json.dump(out, open(os.path.join(HERE, OUT), "w"),
          ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
