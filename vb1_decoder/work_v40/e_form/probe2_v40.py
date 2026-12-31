import pickle, collections
rows=pickle.load(open("../../work_v39/e_form/rows_after.pkl","rb"))
# z inferred partners
c3=collections.Counter(); vis=collections.Counter(); contain=collections.Counter(); ex={}
for r in rows:
    for f in r["forms"]:
        cs=[c for c in f["controls"] if c.get("class_name")]
        for i,c in enumerate(cs):
            ze=c.get("zorder_evidence") or {}
            if ze.get("basis_band")!="record_order_z_index_assigned": continue
            g=c.get("geometry_abs") or c.get("geometry")
            if not g: continue
            partners=[]
            for j,o in enumerate(cs):
                if i==j: continue
                og=o.get("geometry_abs") or o.get("geometry")
                if not og or o.get("class_name") in ("Menu","Timer"): continue
                if min(g[0]+g[2],og[0]+og[2])>max(g[0],og[0]) and min(g[1]+g[3],og[1]+og[3])>max(g[1],og[1]):
                    partners.append(o)
            pk=tuple(sorted(p.get("class_name") for p in partners))
            c3[(c.get("class_name"),pk)]+=1
            app=c.get("appearance") or {}
            vis[(app.get("visible"),app.get("visible_confidence"),
                 tuple(sorted(str((p.get("appearance") or {}).get("visible")) for p in partners)))]+=1
            # containment: partner fully inside c or c inside partner, same parent?
            for p in partners:
                pg=p.get("geometry_abs") or p.get("geometry")
                inside_p = pg[0]>=g[0] and pg[1]>=g[1] and pg[0]+pg[2]<=g[0]+g[2] and pg[1]+pg[3]<=g[1]+g[3]
                inside_c = g[0]>=pg[0] and g[1]>=pg[1] and g[0]+g[2]<=pg[0]+pg[2] and g[1]+g[3]<=pg[1]+pg[3]
                contain[(c.get("class_name"),p.get("class_name"),inside_p,inside_c,
                         c.get("parent_pos")==p.get("parent_pos"),
                         (p.get("appearance") or {}).get("back_style"),
                         (c.get("appearance") or {}).get("back_style"))]+=1
print("Z inferred total",sum(c3.values()))
for k,v in c3.most_common(20): print(v,k)
print("visible",vis.most_common(8))
print("contain top")
for k,v in contain.most_common(25): print(v,k)
# color default_property_paint_inferred by class: replicate color_tiers roughly via appearance fields
import importlib.util
spec=importlib.util.spec_from_file_location("m","measure_v40.py"); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cc=collections.Counter(); cex={}
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            if not c.get("class_name") or c.get("class_name")=="Menu" or not c.get("geometry"): continue
            pt,pb,rt,rb=m.color_tiers(c.get("appearance") or {}, c["class_name"])
            if rt!="proven":
                # check color_evidence band upgrade in measure
                ce=c.get("color_evidence") or {}
                if ce.get("basis_band") in (m.NEW_BANDS_V29|m.NEW_BANDS_V31): continue
                k=(c["class_name"],rb,(c.get("appearance") or {}).get("back_color") is not None,
                   (c.get("appearance") or {}).get("back_color_default") is not None,
                   (c.get("appearance") or {}).get("fore_color") is not None,
                   (c.get("appearance") or {}).get("fore_color_default") is not None)
                cc[k]+=1; cex.setdefault(k,(r["sample"],f.get("name"),c.get("name"),str(c.get("appearance"))[:250]))
print("\nCOLOR inferred",sum(cc.values()))
for k,v in cc.most_common(20): print(v,k,cex[k][:3])
# font inferred by class (TEXT_BEARING, geom, no fd, no proven band)
fc=collections.Counter(); fex={}
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            cls=c.get("class_name")
            if cls not in m.TEXT_BEARING or not c.get("geometry"): continue
            app=c.get("appearance") or {}; fd=app.get("font") or c.get("font_detail")
            fe=c.get("font_evidence") or {}
            if fd and (app.get("confidence") or {}).get("font")=="證實": continue
            if not fd and fe.get("basis_band") in (m.NEW_BANDS_V28|m.NEW_BANDS_V29|m.NEW_BANDS_V30|m.NEW_BANDS_V32|m.NEW_BANDS_V37): continue
            k=(cls, bool(fd), app.get("font_default") is not None, (app.get("confidence") or {}).get("font"),
               bool((c.get("caption") or "").strip("& ")), fe.get("basis_band"))
            fc[k]+=1; fex.setdefault(k,(r["sample"],c.get("name"),repr(c.get("caption"))[:30],repr(c.get("text"))[:30]))
print("\nFONT inferred",sum(fc.values()))
for k,v in fc.most_common(25): print(v,k,fex[k])
# picture form icon inferred: non-sentinel form pics, control_box etc
pc=collections.Counter()
for r in rows:
    for f in r["forms"]:
        app=f.get("appearance") or {}; props=app.get("props") or {}
        for pic in f.get("pictures") or []:
            if pic.get("sentinel"): continue
            pc[(pic.get("prop"),pic.get("format"),app.get("border_style"),props.get("38"),props.get("39"),props.get("40"))]+=1
print("\nFORM non-sentinel pics",pc.most_common(20),sum(pc.values()))
