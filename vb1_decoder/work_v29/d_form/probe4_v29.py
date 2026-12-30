#!/usr/bin/env python3
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
C = collections.Counter(); EX = {}
def bump(k, ex=""):
    C[k] += 1; EX.setdefault(k, ex)
def ph(c):
    m = c.get("missing") or ""; return "空名槽" in m or "無控制項記錄" in m
COLOR_USED = {
 "Label":("back_color","fore_color"),"CommandButton":("back_color",),
 "Frame":("back_color","fore_color"),"CheckBox":("back_color","fore_color"),
 "OptionButton":("back_color","fore_color"),"TextBox":("back_color","fore_color"),
 "ListBox":("back_color","fore_color"),"ComboBox":("back_color","fore_color"),
 "DriveListBox":("back_color","fore_color"),"DirListBox":("back_color","fore_color"),
 "FileListBox":("back_color","fore_color"),"PictureBox":("back_color",),
 "Image":("back_color",),"Shape":("back_color","border_color","fill_color"),
 "Line":("border_color",)}
def color_render_band(app, cls):
    conf = app.get("confidence") or {}
    used = COLOR_USED.get(cls, ())
    defaults = [f for f in ("back_color","fore_color","border_color","fill_color") if app.get(f+"_default") is not None]
    if any(app.get(f) is not None and conf.get(f) == "證實" for f in used): return "proven_stored"
    if cls == "Image" and app.get("color_classification") == "no_color_property" and app.get("transparent_proven"): return "proven_transparent"
    if any(f in defaults and not (f == "back_color" and cls in ("CommandButton","Label","Frame","CheckBox","OptionButton","Image","VBX:SSPanel","VBX:SSFrame","VBX:SSCommand","VBX:Label3D","VBX:MhThreed","VBX:Mh3dLabel","VBX:CGroupBox","VBX:Spin","VBX:HMeter","VBX:MDIChild")) for f in used): return "proven_default"
    if any(app.get(f) is not None for f in used): return "inf_stored"
    if defaults: return "inf_default_paint"
    return "inf_palette"
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        ctls = f["controls"]; anc = []
        for i, c in enumerate(ctls):
            s = []; p = c.get("parent_pos"); seen = 0
            while p is not None and 0 <= p < len(ctls) and seen < 64:
                s.append(p); p = ctls[p].get("parent_pos"); seen += 1
            anc.append(s)
        def nd_kind(i, c):
            app = c.get("appearance") or {}; conf = app.get("confidence") or {}
            if not c.get("geometry"): return None
            if app.get("visible") is False and conf.get("visible") in ("證實","預設證實"): return "own"
            for a in anc[i]:
                aa = ctls[a].get("appearance") or {}
                if aa.get("visible") is False and (aa.get("confidence") or {}).get("visible") in ("證實","預設證實"): return "anc"
            if c.get("outside_form_full") and (c.get("geometry_evidence") or {}).get("confidence") == "證實": return "outside"
            return None
        for i, c in enumerate(ctls):
            if ph(c): continue
            cls = c.get("class_name") or ""; app = c.get("appearance") or {}; geom = c.get("geometry")
            if cls == "Menu":
                me = c.get("menu_evidence") or {}
                if me.get("confidence") != "證實":
                    bump(f"menu_inf lvl={c.get('menu_level')} cap={c.get('caption')!r} src={c.get('caption_source')} sep={(c.get('menu') or {}).get('separator')} vis={(c.get('menu') or {}).get('visible')}/{(c.get('menu') or {}).get('visible_confidence')} en={(c.get('menu') or {}).get('enabled_confidence')} chk={(c.get('menu') or {}).get('checked_confidence')} sc={(c.get('menu') or {}).get('shortcut_confidence')} absent={(c.get('menu') or {}).get('caption_absent')}",
                         f"{r['sample']} {f.get('name')} {c.get('name')} menu={c.get('menu')}")
                continue
            if cls in ("Timer","VBX:CommonDialog"): continue
            nd = nd_kind(i, c)
            if geom:
                band = color_render_band(app, cls) if not cls.startswith("VBX:") else "vbx_skip"
                if band.startswith("inf"):
                    bump(f"color_{band} cls={cls} nd={nd}", f"{r['sample']} {f.get('name')} {c.get('name')}")
                if cls.startswith("VBX:"):
                    # approx palette if no stored/default in used-ish fields
                    bump(f"color_vbx cls={cls} classif={app.get('color_classification')} nd={nd}")
            # caption bearing inferred
            if cls in ("Label","CommandButton","CheckBox","OptionButton","Frame","VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck","VBX:SSOption","VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox"):
                if c.get("caption_confidence") not in ("證實","預設證實"):
                    bump(f"caption_inf cls={cls} src={c.get('caption_source')} conf={c.get('caption_confidence')} cap={c.get('caption')!r:.40}",
                         f"{r['sample']} {f.get('name')} {c.get('name')}")
            if cls == "VBX:SSRibbon" and (c.get("picture_mode") or {}).get("autosize") is None:
                bump("ssribbon_autosize_none", f"{r['sample']} {f.get('name')} {c.get('name')} geom={geom} pics={[(p.get('prop'),p.get('width'),p.get('height')) for p in c.get('pictures') or []]}")
        # z nothing-partner
        clean = [i for i, c in enumerate(ctls) if not ph(c) and c.get("geometry")
                 and (c.get("appearance") or {}).get("visible") is not False
                 and not c.get("outside_form_full")
                 and (c.get("class_name") or "") not in ("Menu","Timer","VBX:CommonDialog")]
        def draws_nothing(c):
            cls = c.get("class_name") or ""; app = c.get("appearance") or {}
            bs = app.get("border_style"); 
            if bs is None: bs = app.get("border_style_default")
            if cls == "Line" and bs == 0: return True
            if cls == "Shape" and bs == 0 and app.get("back_style") in (0, None) and app.get("fill_style") != 0: return True
            if cls == "Label" and app.get("back_style") == 0 and not (c.get("caption") or "") and bs in (0, None): return True
            if cls == "Image" and not [p for p in c.get("pictures") or [] if p.get("payload_present", True) and not p.get("sentinel")] and bs in (0, None): return True
            return False
        for i in clean:
            ze = ctls[i].get("zorder_evidence") or {}
            if ze.get("confidence") == "證實": continue
            g = ctls[i].get("geometry_abs") or ctls[i]["geometry"]
            others = []
            for j in clean:
                if j == i: continue
                o = ctls[j].get("geometry_abs") or ctls[j]["geometry"]
                if min(g[0]+g[2], o[0]+o[2]) > max(g[0], o[0]) and min(g[1]+g[3], o[1]+o[3]) > max(g[1], o[1]):
                    others.append(j)
            nonanc = [j for j in others if j not in anc[i] and i not in anc[j]]
            if nonanc and all(draws_nothing(ctls[j]) for j in nonanc):
                bump("z_inf_ovl_nothing_only", f"{r['sample']} {f.get('name')} {ctls[i].get('name')} others={[(ctls[j].get('class_name'),ctls[j].get('name')) for j in nonanc]}")
            if others and all(draws_nothing(ctls[j]) or j in anc[i] or i in anc[j] for j in others):
                bump("z_inf_ovl_nothing_or_anc")
for k, v in C.most_common(120):
    print(v, k, "|", EX.get(k, "")[:240])
