#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import collections, pickle, sys
rows=pickle.load(open(sys.argv[1],"rb"))
menu_cap=collections.Counter(); combo_style=collections.Counter()
coord_bad=[]; z_census=collections.Counter()
for r in rows:
    if r.get("error"): continue
    for form in r["forms"]:
        ctls=form.get("controls") or []
        for ctl in ctls:
            cls=ctl.get("class_name") or ""
            if cls=="Menu":
                m=ctl.get("menu") or {}
                menu_cap[(ctl.get("caption_source"),ctl.get("caption")=="",
                          ctl.get("caption") is None,m.get("caption_absent"),
                          bool(m.get("unknown_tail")),m.get("separator"))]+=1
            if cls=="ComboBox":
                props=(ctl.get("appearance") or {}).get("props") or {}
                combo_style[(props.get("31"),ctl.get("text") is None,
                             ctl.get("text")=="",ctl.get("text")==ctl.get("name"))]+=1
            gev=ctl.get("geometry_evidence") or {}
            if gev.get("confidence")=="推定" and "未走完" in (gev.get("basis") or ""):
                coord_bad.append((r["sample"],form.get("name"),ctl.get("name"),cls,
                                  gev.get("basis"),ctl.get("geometry"),
                                  (ctl.get("appearance") or {}).get("parse_error")))
print("MENU_CAP")
for k,v in menu_cap.most_common(20): print(" ",v,k)
print("COMBO style31,textNone,textEmpty,textEqName")
for k,v in combo_style.most_common(20): print(" ",v,k)
print("COORD_GRAMMAR_INCOMPLETE")
for c in coord_bad: print(" ",c)
