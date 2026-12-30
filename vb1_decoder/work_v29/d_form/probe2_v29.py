#!/usr/bin/env python3
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
C = collections.Counter(); EX = {}
def bump(k, ex=""):
    C[k] += 1; EX.setdefault(k, ex)
def ph(c):
    m = c.get("missing") or ""; return "空名槽" in m or "無控制項記錄" in m
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        ctls = f["controls"]; anc = []
        for i, c in enumerate(ctls):
            s = []; p = c.get("parent_pos"); seen = 0
            while p is not None and 0 <= p < len(ctls) and seen < 64:
                s.append(p); p = ctls[p].get("parent_pos"); seen += 1
            anc.append(s)
        def notdrawn(i, c):
            app = c.get("appearance") or {}; conf = app.get("confidence") or {}
            if not c.get("geometry"): return None
            if app.get("visible") is False and conf.get("visible") in ("證實", "預設證實"): return "own"
            for a in anc[i]:
                aa = ctls[a].get("appearance") or {}
                if aa.get("visible") is False and (aa.get("confidence") or {}).get("visible") in ("證實", "預設證實"):
                    return "anc"
            if c.get("outside_form_full") and (c.get("geometry_evidence") or {}).get("confidence") == "證實":
                return "outside"
            return None
        for i, c in enumerate(ctls):
            if ph(c): continue
            cls = c.get("class_name") or ""; app = c.get("appearance") or {}
            nd = notdrawn(i, c)
            if cls in ("TextBox","ListBox","ComboBox","DriveListBox","DirListBox","FileListBox"):
                bump(f"runtime_text cls={cls} cap={c.get('caption')!r:.30} src={c.get('caption_source')} conf={c.get('caption_confidence')} font={'Y' if app.get('font') else 'N'} nd={nd}",
                     f"{r['sample']} {f.get('name')} {c.get('name')}")
            if nd:
                bump(f"notdrawn cls={cls} kind={nd}")
                # color: default paint candidates
                bump(f"nd_color cls={cls} back_src={app.get('back_color_source')} fore_src={app.get('fore_color_source')} classif={app.get('color_classification')}")
                bump(f"nd_border cls={cls} bs_src={app.get('border_style_source')} fixed={app.get('fixed_chrome_proven')}")
            if cls == "CommandButton" and c.get("geometry"):
                bump(f"cmd color back_src={app.get('back_color_source')} back={app.get('back_color')} dflt={app.get('back_color_default')} nd={nd} pic={bool(c.get('pictures'))} style_props={sorted((app.get('props') or {}).keys())}",
                     f"{r['sample']} {f.get('name')} {c.get('name')} props={app.get('props')}")
            if cls == "Menu":
                me = c.get("menu_evidence") or {}
                if me.get("confidence") != "證實":
                    bump(f"menu_inf lvl={c.get('menu_level')} cap={c.get('caption')!r} src={c.get('caption_source')} menu={c.get('menu')}",
                         f"{r['sample']} {f.get('name')} {c.get('name')}")
        # clipped rect z: effective rect = geom_abs intersect ancestor rects + form rect
        fg = f.get("geometry")
        def eff(i, c):
            g = c.get("geometry_abs") or c.get("geometry")
            if not g: return None
            x0, y0, x1, y1 = g[0], g[1], g[0]+g[2], g[1]+g[3]
            for a in anc[i]:
                ag = ctls[a].get("geometry_abs") or ctls[a].get("geometry")
                if ag:
                    x0 = max(x0, ag[0]); y0 = max(y0, ag[1])
                    x1 = min(x1, ag[0]+ag[2]); y1 = min(y1, ag[1]+ag[3])
            if fg:
                x0 = max(x0, 0); y0 = max(y0, 0); x1 = min(x1, fg[2]); y1 = min(y1, fg[3])
            return (x0, y0, x1, y1)
        clean = []
        for i, c in enumerate(ctls):
            if ph(c): continue
            app = c.get("appearance") or {}
            if c.get("geometry") and app.get("visible") is not False and not c.get("outside_form_full") \
               and (c.get("class_name") or "") not in ("Menu","Timer","VBX:CommonDialog"):
                clean.append(i)
        effs = {i: eff(i, ctls[i]) for i in clean}
        for i in clean:
            ze = ctls[i].get("zorder_evidence") or {}
            if ze.get("confidence") == "證實": continue
            e = effs[i]
            if e is None or e[2] <= e[0] or e[3] <= e[1]:
                bump("z_inf_eff_empty", f"{r['sample']} {f.get('name')} {ctls[i].get('name')} {ctls[i].get('class_name')} geom={ctls[i].get('geometry_abs')} eff={e}")
                continue
            ovl = []
            for j in clean:
                if j == i: continue
                o = effs[j]
                if o and min(e[2], o[2]) > max(e[0], o[0]) and min(e[3], o[3]) > max(e[1], o[1]):
                    ovl.append(j)
            if not ovl:
                bump("z_inf_eff_no_overlap", f"{r['sample']} {f.get('name')} {ctls[i].get('name')} {ctls[i].get('class_name')}")
            elif all(j in anc[i] or i in anc[j] for j in ovl):
                bump("z_inf_eff_ancestor_only", f"{r['sample']} {f.get('name')} {ctls[i].get('name')}")
            else:
                # overlap only with transparent decor?
                others = [ctls[j] for j in ovl if j not in anc[i] and i not in anc[j]]
                def transparent(c):
                    a = c.get("appearance") or {}
                    return (c.get("class_name") == "Label" and a.get("back_style") == 0) or \
                           (c.get("class_name") == "Shape" and (a.get("back_style") in (0, None)) and a.get("fill_style") != 0) or \
                           c.get("class_name") == "Line"
                if all(transparent(c) for c in others):
                    bump("z_inf_ovl_transparent_only", f"{r['sample']} {f.get('name')} {ctls[i].get('name')} others={[(c.get('class_name'),c.get('name')) for c in others]}")
for k, v in C.most_common(160):
    print(v, k, "|", EX.get(k, "")[:200])
