import pickle, collections
rows=pickle.load(open("../../work_v39/e_form/rows_after.pkl","rb"))
def controls():
    for r in rows:
        for f in r["forms"]:
            for c in f["controls"]:
                yield r,f,c
# font inferred approx
c1=collections.Counter(); ex={}
for r,f,c in controls():
    fe=c.get("font_evidence") or {}
    if fe.get("band")=="approx_hardcoded_no_parsed_font" or (c.get("font") is None and fe.get("confidence") not in ("證實","預設證實","不適用")):
        key=(c.get("class_name"), bool((c.get("caption") or "").strip()), bool((c.get("text") or "").strip()) if isinstance(c.get("text"),str) else None,
             (c.get("appearance") or {}).get("visible"), fe.get("confidence"))
        c1[key]+=1; ex.setdefault(key,(r["sample"],f.get("name"),c.get("name"),repr(c.get("caption"))[:40],repr(c.get("text"))[:40],fe))
print("FONT approx-ish",sum(c1.values()))
for k,v in c1.most_common(25): print(v,k,ex[k])
# color inferred
c2=collections.Counter(); ex2={}
for r,f,c in controls():
    ce=c.get("color_evidence") or {}
    if ce.get("confidence") not in ("證實","預設證實","不適用",None):
        k=(c.get("class_name"),ce.get("band"),ce.get("confidence"))
        c2[k]+=1; ex2.setdefault(k,(r["sample"],c.get("name"),ce,c.get("back_color"),c.get("fore_color")))
print("\nCOLOR non-proven",sum(c2.values()))
for k,v in c2.most_common(20): print(v,k,ex2[k])
# form color
cf=collections.Counter()
for r in rows:
    for f in r["forms"]:
        app=f.get("appearance") or {}
        cf[(app.get("back_color") is not None, (app.get("color_evidence") or {}).get("confidence"))]+=1
print("FORM color",cf)
# z inferred overlap partners
c3=collections.Counter(); vis=collections.Counter()
for r in rows:
    for f in r["forms"]:
        cs=f["controls"]
        for i,c in enumerate(cs):
            ze=c.get("zorder_evidence") or {}
            if ze.get("band")!="record_order_z_index_assigned": continue
            g=c.get("geometry_abs") or c.get("geometry")
            if not g: continue
            partners=[]
            for j,o in enumerate(cs):
                if i==j: continue
                og=o.get("geometry_abs") or o.get("geometry")
                if not og or o.get("class_name") in ("Menu","Timer"): continue
                if min(g[0]+g[2],og[0]+og[2])>max(g[0],og[0]) and min(g[1]+g[3],og[1]+og[3])>max(g[1],og[1]):
                    partners.append(o)
            c3[(c.get("class_name"), tuple(sorted(collections.Counter(p.get("class_name") for p in partners).items()))[:2], len(partners))]+=1
            vis[((c.get("appearance") or {}).get("visible"), tuple(sorted(str((p.get("appearance") or {}).get("visible")) for p in partners)))]+=1
print("\nZ inferred visible combos",vis.most_common(10))
for k,v in c3.most_common(15): print(v,k)
# picture form icon inferred: form props
c4=collections.Counter(); ex4={}
for r in rows:
    for f in r["forms"]:
        for pic in f.get("pictures") or []:
            app=f.get("appearance") or {}; props=app.get("props") or {}
            k=(pic.get("kind"),pic.get("format"),props.get("7"),props.get("8"),props.get("9"),props.get("10"),app.get("border_style"),app.get("control_box"),app.get("max_button"),app.get("min_button"))
            c4[k]+=1; ex4.setdefault(k,(r["sample"],f.get("name"),pic, {kk:props.get(kk) for kk in list(props)[:20]}))
print("\nFORM pictures")
for k,v in c4.most_common(20): print(v,k,ex4[k][0],ex4[k][1],str(ex4[k][2])[:200],ex4[k][3])
