import pickle, collections
rows = pickle.load(open("rows_before.pkl", "rb"))
c3 = collections.Counter(); contain = collections.Counter(); vis = collections.Counter()
for r in rows:
    for f in r["forms"]:
        cs = [c for c in f["controls"] if c.get("class_name")]
        for i, c in enumerate(cs):
            ze = c.get("zorder_evidence") or {}
            if ze.get("basis_band") != "record_order_inferred":
                continue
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
            if not partners:
                c3[("NO_PARTNER", c.get("class_name"))] += 1
                continue
            c3[(c.get("class_name"),
                tuple(sorted(p.get("class_name") for p in partners)))] += 1
            app = c.get("appearance") or {}
            vis[(app.get("visible"),
                 (app.get("confidence") or {}).get("visible"))] += 1
            for p in partners:
                pg = p.get("geometry_abs") or p.get("geometry")
                ip = pg[0] >= g[0] and pg[1] >= g[1] and \
                    pg[0]+pg[2] <= g[0]+g[2] and pg[1]+pg[3] <= g[1]+g[3]
                ic = g[0] >= pg[0] and g[1] >= pg[1] and \
                    g[0]+g[2] <= pg[0]+pg[2] and g[1]+g[3] <= pg[1]+pg[3]
                contain[(c.get("class_name"), p.get("class_name"), ip, ic,
                         c.get("parent_pos") == p.get("parent_pos"),
                         (p.get("appearance") or {}).get("back_style"),
                         (c.get("appearance") or {}).get("back_style"),
                         (p.get("appearance") or {}).get("visible"),
                         (c.get("appearance") or {}).get("visible"))] += 1
print("Z inferred", sum(c3.values()), "visible", vis.most_common())
for k, v in c3.most_common(15):
    print(v, k)
print("contain")
for k, v in contain.most_common(30):
    print(v, k)
fc = collections.Counter(); amp = collections.Counter()
for r in rows:
    for f in r["forms"]:
        fapp = f.get("appearance") or {}
        fback = fapp.get("back_color") or fapp.get("back_color_default")
        fconf = (fapp.get("confidence") or {}).get("back_color")
        for c in f["controls"]:
            cls = c.get("class_name"); app = c.get("appearance") or {}
            conf = app.get("confidence") or {}
            if not c.get("geometry") or app.get("font"):
                continue
            cap = c.get("caption") or ""
            if cap and cap.strip("&") == "":
                amp[(cls, repr(cap))] += 1
            bc = app.get("back_color") or app.get("back_color_default")
            fcol = app.get("fore_color") or app.get("fore_color_default")
            back = app.get("back_style")
            if back is None:
                back = app.get("back_style_default")
            if cap.strip() and bc and fcol and bc == fcol and \
               conf.get("back_color") in ("證實", "預設證實") and \
               conf.get("fore_color") in ("證實", "預設證實"):
                fc[("samecolor", cls, back, conf.get("back_style"))] += 1
            if cls == "Label" and cap.strip() and back == 0 and \
               conf.get("back_style") == "證實" and fcol and fback and \
               fcol == fback and conf.get("fore_color") in ("證實", "預設證實") and \
               fconf in ("證實", "預設證實"):
                fc[("transp_label_formback", c.get("parent_pos") is None)] += 1
            if cls in ("TextBox", "ComboBox", "ListBox") and \
               (c.get("text") or "").strip() and bc and fcol and bc == fcol:
                fc[("text_samecolor", cls, conf.get("back_color"),
                    conf.get("fore_color"))] += 1
print("amp-only caption", amp.most_common())
print("font samecolor", fc.most_common(20))
gc = collections.Counter()
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            ge = c.get("geometry_evidence") or {}
            if c.get("class_name") and c.get("class_name") not in ("Menu", "Timer") \
               and ge.get("confidence") != "證實":
                gc[(c.get("class_name"), ge.get("confidence"),
                    str(c.get("geometry_source"))[:60],
                    c.get("geometry") is not None)] += 1
print("geom non-proven", gc.most_common(20))
bc2 = collections.Counter()
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            app = c.get("appearance") or {}; conf = app.get("confidence") or {}
            if c.get("geometry") and c.get("class_name") not in ("Menu", "Timer", None):
                be = c.get("border_evidence") or {}
                if be.get("confidence") != "證實" and \
                   conf.get("border_style") not in ("證實", "預設證實"):
                    bc2[(c.get("class_name"), conf.get("border_style"),
                         app.get("border_style"), app.get("parse_ok"),
                         app.get("error"))] += 1
print("border non-proven-ish", bc2.most_common(20))
