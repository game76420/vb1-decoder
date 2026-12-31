import pickle, collections, sys, os
sys.path.insert(0, "pkg_before")
import vb1_gui as gui
rows = pickle.load(open("rows_before.pkl", "rb"))
# z inferred: partner draws-nothing / self visible false classes
zc = collections.Counter(); zex = {}
for r in rows:
    for f in r["forms"]:
        cs = [c for c in f["controls"] if c.get("class_name")]
        for i, c in enumerate(cs):
            ze = c.get("zorder_evidence") or {}
            if ze.get("basis_band") != "record_order_inferred":
                continue
            app = c.get("appearance") or {}
            if app.get("visible") is False:
                zc[("self_visible_false", c.get("class_name"),
                    (app.get("confidence") or {}).get("visible"))] += 1
                zex.setdefault(("svf", c.get("class_name")),
                               (r["sample"], f.get("name"), c.get("name"), app.get("props")))
            g = c.get("geometry_abs") or c.get("geometry")
            if not g:
                continue
            partners = []
            for j, o in enumerate(cs):
                if i == j:
                    continue
                og = o.get("geometry_abs") or o.get("geometry")
                if not og or o.get("class_name") in ("Menu", "Timer"):
                    continue
                if min(g[0]+g[2], og[0]+og[2]) > max(g[0], og[0]) and \
                   min(g[1]+g[3], og[1]+og[3]) > max(g[1], og[1]):
                    partners.append(o)
            if partners and all(gui._fp_draws_nothing_proven(p) for p in partners):
                zc[("all_partners_draw_nothing", c.get("class_name"),
                    tuple(sorted(p.get("class_name") for p in partners)))] += 1
            if partners and all((p.get("appearance") or {}).get("visible") is False
                                for p in partners):
                zc[("all_partners_visible_false", c.get("class_name"),
                    tuple(sorted((p.get("class_name"),
                                  ((p.get("appearance") or {}).get("confidence") or {}).get("visible"))
                                 for p in partners)))] += 1
print("Z special", zc.most_common(20))
for k, v in zex.items():
    print(k, v)
# font samecolor label back1 debug
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            app = c.get("appearance") or {}; conf = app.get("confidence") or {}
            if c.get("class_name") != "Label" or not c.get("geometry") or app.get("font"):
                continue
            bc = app.get("back_color") or app.get("back_color_default")
            fc = app.get("fore_color") or app.get("fore_color_default")
            back = app.get("back_style")
            if back is None:
                back = app.get("back_style_default")
            if (c.get("caption") or "").strip() and bc and fc and bc == fc and back == 1:
                print("SAMECOLOR", r["sample"], f.get("name"), c.get("name"),
                      repr(c.get("caption"))[:40], bc, fc,
                      conf.get("back_color"), conf.get("fore_color"),
                      conf.get("back_style"), (c.get("font_evidence") or {}).get("basis_band"))
# residual controls detail
targets = {"VBX:TxtWnd", "VBX:CGroupBox", "VBX:MsgBlaster", "VBX:GRAPH",
           "VBX:Mh3dCalendar", "VBX:CSPict"}
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            cls = c.get("class_name")
            app = c.get("appearance") or {}
            if cls in targets or (cls == "TextBox" and app.get("error")):
                print("RESID", r["sample"], f.get("name"), cls, c.get("name"),
                      "geom", c.get("geometry"), c.get("geometry_source"),
                      "parse_ok", app.get("parse_ok"), "err", app.get("error"),
                      "props", app.get("props"),
                      "back", app.get("back_color"), app.get("back_color_default"),
                      "fore", app.get("fore_color"), app.get("fore_color_default"),
                      "border", app.get("border_style"), app.get("border_style_default"),
                      (app.get("confidence") or {}))
# menu inferred detail
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            if c.get("class_name") == "Menu":
                me = c.get("menu_evidence") or {}
                if me.get("confidence") not in ("證實", "預設證實"):
                    print("MENU", r["sample"], f.get("name"), c.get("name"),
                          c.get("caption"), c.get("menu_level"), c.get("menu_parent"),
                          c.get("menu"), me)
