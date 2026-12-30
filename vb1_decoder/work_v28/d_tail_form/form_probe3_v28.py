import pickle, collections, importlib.util
s=importlib.util.spec_from_file_location("meas","measure_v28.py"); M=importlib.util.module_from_spec(s); s.loader.exec_module(M)
rows=pickle.load(open("../../work_v27/d_tail_form/rows_after.pkl","rb"))
C=collections.Counter()
for r in rows:
  for f in r.get("forms") or []:
    for c in f.get("controls") or []:
      if M.is_ph(c): continue
      cls=c.get("class_name") or ""; geom=c.get("geometry"); app=c.get("appearance") or {}; conf=app.get("confidence") or {}
      if cls in ("Menu","Timer","VBX:CommonDialog"): continue
      if geom:
        pt,pb,rt,rb=M.color_tiers(app,cls)
        if rt!="proven": C[f"color {rb} cls={cls} classif={app.get('color_classification')} parse_ok={app.get('parse_ok')} vis={app.get('visible')}"]+=1
        if cls not in M.BORDER_EXCLUDE:
          bs=app.get("border_style"); bconf=conf.get("border_style")
          bev=M.BEVEL_FIELDS.get(cls,()); bev_proven=bool(bev) and all(conf.get(x) in ("證實","預設證實") for x in bev)
          proven=(cls in M.BORDER_STYLE_CLASSES and bconf in ("證實","預設證實")) or bev_proven or (cls in M.FIXED_CHROME and app.get("fixed_chrome_proven"))
          if not proven: C[f"border_inferred cls={cls} bs={bs} bconf={bconf} parse_ok={app.get('parse_ok')} vis={app.get('visible')} props_border_cand={[k for k in (app.get('props') or {})]}"]+=0
          if not proven: C[f"border_inferred cls={cls} bconf={bconf} parse_ok={app.get('parse_ok')}"]+=1
      if geom and (c.get("geometry_evidence") or {}).get("confidence")!="證實":
        C[f"coord_inferred cls={cls} conf={(c.get('geometry_evidence') or {}).get('confidence')} basis={(c.get('geometry_evidence') or {}).get('basis')}"]+=1
for k,v in C.most_common(70):
  if v: print(v,k[:180])
