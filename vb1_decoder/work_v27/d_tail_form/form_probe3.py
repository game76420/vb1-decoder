#!/usr/bin/env python3
"""v27D 新子帶估計：menu下拉狀態 / z祖先後代（92支 rows）。"""
import pickle, collections, os
HERE=os.path.dirname(os.path.abspath(__file__))
rows=pickle.load(open(os.path.join(HERE,"..","..","work_v26","c_form","rows_after.pkl"),"rb"))
C=collections.Counter()
for r in rows:
 for f in r.get("forms") or []:
  ctls=f.get("controls") or []
  def ancestors(c):
    out=set(); p=c.get("parent_pos"); seen=0
    while p is not None and 0<=p<len(ctls) and seen<50:
        out.add(p); p=ctls[p].get("parent_pos"); seen+=1
    return out
  clean=[c for c in ctls if c.get("geometry_abs") and (c.get("appearance") or {}).get("visible") is not False
         and not c.get("outside_form_full") and c.get("class_name") not in ("Menu","Timer","VBX:CommonDialog")]
  pos={id(c):i for i,c in enumerate(ctls)}
  for c in ctls:
    m=c.get("menu") or {}
    if c.get("class_name")=="Menu" and m and (c.get("menu_level") or 0)>=1:
        confs=[m.get(k) for k in ("visible_confidence","enabled_confidence","checked_confidence","shortcut_confidence")]
        cap_ok=(c.get("caption_source") in ("menu-ff03","menu-array-03")) or \
               ((c.get("caption_source") or "").startswith("menu-stream") and not m.get("caption_absent")
                and (c.get("caption") or "") not in ("","-"))
        ok=cap_ok and all(x in ("證實","預設證實") for x in confs)
        C[f"menu_dropdown_ok={ok}|sep={bool(m.get('separator'))}"]+=1
    if c in clean:
        ga=c["geometry_abs"]; ovl=[]
        for o in clean:
            if o is c: continue
            gb=o["geometry_abs"]
            if min(ga[0]+ga[2],gb[0]+gb[2])>max(ga[0],gb[0]) and min(ga[1]+ga[3],gb[1]+gb[3])>max(ga[1],gb[1]):
                ovl.append(o)
        if not ovl: C["z_no_overlap"]+=1
        else:
            anc=ancestors(c)
            if all(pos[id(o)] in anc or pos[id(c)] in ancestors(o) for o in ovl):
                C["z_ancestor_only"]+=1
            else: C["z_other_overlap"]+=1
print(C)
