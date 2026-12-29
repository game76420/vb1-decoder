#!/usr/bin/env python3
"""v27D 表單子帶普查2：menu下拉狀態/z重疊型態/color/font（92支 rows）。"""
import pickle, collections, json, os
HERE=os.path.dirname(os.path.abspath(__file__))
rows=pickle.load(open(os.path.join(HERE,"..","..","work_v26","c_form","rows_after.pkl"),"rb"))
C=collections.Counter(); ex={}
def bump(k,example=None):
    C[k]+=1; ex.setdefault(k,example)
for r in rows:
  for f in r.get("forms") or []:
    ctls=f.get("controls") or []
    # z overlap pairs
    drawn=[c for c in ctls if c.get("geometry_abs") and (c.get("appearance") or {}).get("visible") is not False
           and not c.get("outside_form_full") and c.get("class_name") not in ("Menu","Timer","VBX:CommonDialog")]
    for i,a in enumerate(drawn):
      ga=a["geometry_abs"]
      for b in drawn[i+1:]:
        gb=b["geometry_abs"]
        if min(ga[0]+ga[2],gb[0]+gb[2])>max(ga[0],gb[0]) and min(ga[1]+ga[3],gb[1]+gb[3])>max(ga[1],gb[1]):
            same_parent=a.get("parent_pos")==b.get("parent_pos")
            parent_child=(a.get("parent_pos") is not None and ctls[a["parent_pos"]] is b) or \
                         (b.get("parent_pos") is not None and ctls[b["parent_pos"]] is a)
            contain=(ga[0]<=gb[0] and ga[1]<=gb[1] and ga[0]+ga[2]>=gb[0]+gb[2] and ga[1]+ga[3]>=gb[1]+gb[3]) or \
                    (gb[0]<=ga[0] and gb[1]<=ga[1] and gb[0]+gb[2]>=ga[0]+ga[2] and gb[1]+gb[3]>=ga[1]+ga[3])
            bump(f"zpair|same_parent={same_parent}|parent_child={parent_child}|contain={contain}|{a.get('class_name')}/{b.get('class_name')}",
                 (r.get("sample"),f.get("name"),a.get("name"),b.get("name")))
            bump(f"zpair_total|same_parent={same_parent}|parent_child={parent_child}|contain={contain}")
    for c in ctls:
      cls=c.get("class_name"); app=c.get("appearance") or {}; m=c.get("menu") or {}
      if cls=="Menu" and m:
        lvl=c.get("menu_level")
        confs=tuple(m.get(k) for k in ("visible_confidence","enabled_confidence","checked_confidence","shortcut_confidence"))
        bump(f"menu|lvl={lvl}|sep={bool(m.get('separator'))}|cap_absent={m.get('caption_absent')}|vis={m.get('visible')}|conf={confs}",
             (r.get("sample"),f.get("name"),c.get("name"),c.get("caption_source")))
        bump(f"menu_total|lvl0={lvl==0}")
      if cls=="CommandButton":
        bump(f"cmdbutton|back_src={app.get('back_color_source')}|back={app.get('back_color')}|def={app.get('back_color_default')}|conf={(app.get('confidence') or {}).get('back_color')}")
      # font absent by class/ver
      if cls in ("Label","CommandButton","CheckBox","OptionButton","Frame","TextBox","ListBox","ComboBox"):
        fd=app.get("font") or c.get("font_detail")
        bump(f"font|{cls}|VB{r.get('ver')}|parsed={bool(fd)}|conf={(app.get('confidence') or {}).get('font')}")
for k,v in C.most_common(80):
    if k.startswith(("menu_total","zpair_total","cmdbutton")) or v>=200:
        print(v,k,ex.get(k) or "")
json.dump(dict(C),open(os.path.join(HERE,"form_probe2.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
