#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import collections, pickle, sys
rows=pickle.load(open(sys.argv[1],"rb"))
for r in rows:
    if r["sample"] not in ("InvestorsToolkit","WINTRIV.EXE","HoundsJackals"): continue
    print(r["sample"],r["ver"],r["rel"])
    for form in r["forms"]:
        fapp=form.get("appearance") or {}
        cmds=[c for c in form.get("controls") or [] if c.get("class_name")=="CommandButton"]
        backs=collections.Counter((c.get("appearance") or {}).get("back_color") for c in cmds)
        if cmds:
            print(" ",form.get("name"),"formback",fapp.get("back_color"),fapp.get("back_color_default"),
                  "cmds",len(cmds),backs.most_common(4),
                  [c.get("caption") for c in cmds[:4]])
