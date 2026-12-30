import pickle, collections
rows=pickle.load(open("../../work_v27/d_tail_form/rows_after.pkl","rb"))
C=collections.Counter()
for r in rows:
  for f in r.get("forms") or []:
    ctls=f.get("controls") or []
    for i,c in enumerate(ctls):
      cls=c.get("class_name") or ""; app=c.get("appearance") or {}; conf=app.get("confidence") or {}
      if cls=="Menu":
        me=c.get("menu_evidence") or {}; m=c.get("menu") or {}
        if me.get("confidence")!="證實" and not m.get("separator"):
          C[f"menu_inf_nonsep level={c.get('menu_level')} cap={c.get('caption')!r} src={c.get('caption_source')} absent={m.get('caption_absent')} unknown={m.get('unknown_tail')} sample={r['sample']}"]+=1
      ze=c.get("zorder_evidence") or {}
      if c.get("geometry") and ze.get("confidence")!="證實" and cls not in ("Menu","Timer","VBX:CommonDialog"):
        # ancestor invisible?
        anc_inv=False; p=c.get("parent_pos"); seen=0
        while p is not None and 0<=p<len(ctls) and seen<64:
          pa=ctls[p].get("appearance") or {}
          if pa.get("visible") is False and (pa.get("confidence") or {}).get("visible") in ("證實","預設證實"): anc_inv=True
          p=ctls[p].get("parent_pos"); seen+=1
        geomconf=(c.get("geometry_evidence") or {}).get("confidence")
        own_inv=app.get("visible") is False and conf.get("visible") in ("證實","預設證實")
        C[f"z_inf own_inv_proven={own_inv} anc_inv={anc_inv} outside={bool(c.get('outside_form_full'))} geomconf={geomconf}"]+=1
        if own_inv or anc_inv or c.get("outside_form_full"): C["z_inf_notdrawn_candidate"]+=1
        if own_inv or anc_inv: C["z_inf_invisible_candidate"]+=1
        if c.get("outside_form_full") and geomconf=="證實": C["z_inf_outside_geomproven"]+=1
for k,v in C.most_common(60): print(v,k)
