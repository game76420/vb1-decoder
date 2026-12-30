#!/usr/bin/env python3
"""v29D 普查：九維度推定池細分 + 重疊/溢出根因候選。只讀 rows pkl。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
C = collections.Counter(); EX = {}
def bump(k, ex=""):
    C[k] += 1; EX.setdefault(k, ex)
def ph(c):
    m = c.get("missing") or ""
    return "空名槽" in m or "無控制項記錄" in m
TEXT = {"Label","CommandButton","CheckBox","OptionButton","Frame","TextBox",
 "ListBox","ComboBox","DriveListBox","DirListBox","FileListBox","VBX:Grid",
 "VBX:GRAPH","VBX:ClfFld100","VBX:TxtWnd","VBX:SSCommand","VBX:SSPanel",
 "VBX:SSFrame","VBX:SSCheck","VBX:SSOption","VBX:MhThreed","VBX:Label3D",
 "VBX:Mh3dButn","VBX:CGroupBox"}
CAPONLY = {"Label","CommandButton","CheckBox","OptionButton","Frame",
 "VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck","VBX:SSOption",
 "VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox"}
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        ctls = f["controls"]
        # ancestor hidden proven / any
        anc = []
        for i, c in enumerate(ctls):
            s = set(); p = c.get("parent_pos"); seen = 0
            while p is not None and 0 <= p < len(ctls) and seen < 64:
                s.add(p); p = ctls[p].get("parent_pos"); seen += 1
            anc.append(s)
        fapp = f.get("appearance") or {}
        ffont = fapp.get("font")
        for i, c in enumerate(ctls):
            if ph(c): continue
            cls = c.get("class_name") or ""; app = c.get("appearance") or {}
            conf = app.get("confidence") or {}; geom = c.get("geometry")
            if cls in ("Menu", "Timer", "VBX:CommonDialog"): continue
            own_inv = app.get("visible") is False and conf.get("visible") in ("證實", "預設證實")
            own_inv_inf = app.get("visible") is False and not own_inv
            anc_inv = any((ctls[a].get("appearance") or {}).get("visible") is False
                          and ((ctls[a].get("appearance") or {}).get("confidence") or {}).get("visible") in ("證實", "預設證實")
                          for a in anc[i])
            outside = bool(c.get("outside_form_full")) and (c.get("geometry_evidence") or {}).get("confidence") == "證實"
            notdrawn = bool(geom and (own_inv or anc_inv or outside))
            nd_kind = "own" if own_inv else "anc" if anc_inv else "outside" if outside else "-"
            # font inferred pool
            if cls in TEXT and geom and not app.get("font"):
                fe = c.get("font_evidence") or {}
                if fe.get("basis_band") != "font_no_glyphs_empty_caption_proven":
                    cap = c.get("caption")
                    bump(f"font_inf cls={cls} ver={r['ver']} cap={'empty' if cap=='' else 'none' if cap is None else 'text'} notdrawn={nd_kind} owninv_inf={own_inv_inf} formfont={'Y' if ffont else 'N'} parse_ok={app.get('parse_ok')}",
                         f"{r['sample']} {f.get('name')} {c.get('name')} cap={cap!r:.60} geom={geom} ffont={ffont}")
                    if notdrawn: bump("font_inf_notdrawn_total")
                    if cap not in ("", None) and not notdrawn:
                        bump(f"font_inf_drawn_text ver={r['ver']} cls={cls}")
            if cls in TEXT and geom and app.get("font"):
                fd = app["font"]
                bump(f"font_stored ver={r['ver']} name={fd.get('name')} size={fd.get('size')} bold={fd.get('bold')}")
            # color inferred approx: replicate measure logic roughly
            # border inferred
            # z inferred
            ze = c.get("zorder_evidence") or {}
            if geom and ze.get("confidence") != "證實":
                bump(f"z_inf cls={cls} ver={r['ver']} ovl_clean={ze.get('overlap_clean_count')} parent={c.get('parent_pos') is not None}",
                     f"{r['sample']} {f.get('name')} {c.get('name')} geom={c.get('geometry_abs') or geom}")
            # geom inferred/unresolved
            ge = c.get("geometry_evidence") or {}
            if ge.get("confidence") != "證實":
                bump(f"geom_{ge.get('confidence')} cls={cls} basis={str(ge.get('basis'))[:60]}",
                     f"{r['sample']} {f.get('name')} {c.get('name')} geom={geom} ev={ge}")
            # pictures inferred
            for pic in c.get("pictures") or []:
                if pic.get("payload_present", True) and not pic.get("sentinel"):
                    bump(f"pic cls={cls} prop={pic.get('prop')} size={pic.get('width')}x{pic.get('height')} geom={geom} notdrawn={nd_kind} mode={c.get('picture_mode')}",
                         f"{r['sample']} {f.get('name')} {c.get('name')}")
        for pic in f.get("pictures") or []:
            if pic.get("payload_present", True) and not pic.get("sentinel"):
                bump(f"formpic prop={pic.get('prop')} size={pic.get('width')}x{pic.get('height')} fgeom={f.get('geometry')}",
                     f"{r['sample']} {f.get('name')}")
        # menus inferred
        for c in ctls:
            if c.get("class_name") != "Menu": continue
            me = c.get("menu_evidence") or {}; m = c.get("menu") or {}
            if me.get("confidence") != "證實":
                bump(f"menu_inf level={c.get('menu_level')} cap={c.get('caption')!r} src={c.get('caption_source')} m={m}",
                     f"{r['sample']} {f.get('name')} {c.get('name')}")
for k, v in C.most_common(220):
    print(v, k, "|", EX.get(k, "")[:160])
