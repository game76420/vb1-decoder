import pickle, collections
rows=pickle.load(open("../../work_v27/d_tail_form/rows_after.pkl","rb"))
CAPONLY={"Label","CommandButton","CheckBox","OptionButton","Frame","VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck","VBX:SSOption","VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox"}
C=collections.Counter(); ex={}
def bump(k,d=""):
    C[k]+=1; ex.setdefault(k,d)
for r in rows:
  for f in r.get("forms") or []:
    for c in f.get("controls") or []:
      cls=c.get("class_name") or ""; app=c.get("appearance") or {}; conf=app.get("confidence") or {}
      if cls=="Menu":
        me=c.get("menu_evidence") or {}
        if me.get("confidence")!="證實":
          m=c.get("menu") or {}
          bump(f"menu_inf cap={c.get('caption')!r} level={c.get('menu_level')} keys={sorted(m.keys())} sep={m.get('separator')} haschild={m.get('has_children')} checked={m.get('checked')} shortcut={m.get('shortcut')}",str(m)[:300])
        continue
      if cls in CAPONLY and c.get("geometry") and not app.get("font") and c.get("caption")=="":
        bump(f"font_empty cls={cls} capconf={c.get('caption_confidence')} capsrc={c.get('caption_source')} fontconf={conf.get('font')} vis={app.get('visible')}")
      # border approx replicate: geom, not border_exclude, not proven paths
      # color approx palette classes
      if c.get("geometry"):
        used={"Label":("back_color","fore_color"),"CommandButton":("back_color","fore_color"),"Frame":("back_color","fore_color"),"CheckBox":("back_color","fore_color"),"OptionButton":("back_color","fore_color"),"TextBox":("back_color","fore_color"),"ListBox":("back_color","fore_color"),"ComboBox":("back_color","fore_color"),"PictureBox":("back_color",),"Image":("back_color",),"Shape":("border_color","fill_color"),"Line":("border_color",)}
        u=used.get(cls,())
        if u and not any(app.get(x) is not None for x in u) and not any(app.get(x+"_default") is not None for x in u):
          bump(f"color_no_field cls={cls} classif={app.get('color_classification')} parse_ok={app.get('parse_ok')}")
for k,v in C.most_common(80): print(v,k,"||",ex[k][:220])
