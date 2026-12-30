#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import collections, pickle, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure_v31 as M
rows = pickle.load(open(sys.argv[1], "rb"))
border_inf=collections.Counter(); color_inf=collections.Counter()
combo=collections.Counter(); ssrib=[]; menus=[]
z_other=collections.Counter(); z_pair=collections.Counter()
frame_inter=0; img_subset=0; label_transp=0; inter_outside=0; z_inf_total=0
scroll=collections.Counter()
for r in rows:
    if r.get("error"): continue
    for form in r["forms"]:
        fgeom=form.get("geometry")
        ctls=[c for c in form.get("controls") or [] if not M.is_ph(c)]
        # clean set like decoder
        def clean(c):
            a=c.get("appearance") or {}
            return bool(c.get("geometry") and a.get("visible") is not False
                        and not c.get("outside_form_full")
                        and c.get("class_name") not in ("Menu","Timer","VBX:CommonDialog"))
        clean_ctls=[c for c in ctls if clean(c)]
        anc=[]
        for c in ctls:
            s=set(); p=c.get("parent_pos"); seen=0
            # parent_pos indexes original controls list; ctls filtered may shift!
            anc.append(s)
        for ctl in ctls:
            cls=ctl.get("class_name") or ""; geom=ctl.get("geometry")
            app=ctl.get("appearance") or {}
            if cls=="Menu":
                mev=ctl.get("menu_evidence") or {}
                if mev.get("confidence") not in ("證實","預設證實"):
                    menus.append((r["sample"],form.get("name"),ctl.get("name"),
                                  ctl.get("caption"),ctl.get("menu_level"),
                                  ctl.get("menu"),ctl.get("geometry"),
                                  app.get("visible"),app.get("parse_ok"),
                                  ctl.get("missing")))
                continue
            if cls in M.NONVISUAL: continue
            if cls=="ComboBox":
                props=app.get("props") or {}
                combo[(ctl.get("text") is None, ctl.get("text")=="",
                       ctl.get("text_confidence"), props.get("13"),
                       props.get("14"), app.get("parse_ok"))]+=1
            if cls=="VBX:SSRibbon" and ctl.get("pictures"):
                pm=ctl.get("picture_mode") or {}
                if pm.get("autosize") not in (0,1,2):
                    ssrib.append((r["sample"],form.get("name"),ctl.get("name"),
                                  pm, app.get("parse_ok"),
                                  sorted((app.get("props") or {}).keys())))
            if geom and cls not in M.BORDER_EXCLUDE:
                # replicate border_render
                _bs=app.get("border_style"); _ac=app.get("confidence") or {}
                _bc=_ac.get("border_style"); _bev=M.BEVEL_FIELDS.get(cls,())
                _bev_proven=bool(_bev) and all(_ac.get(f) in ("證實","預設證實") for f in _bev)
                bev_ev=ctl.get("border_evidence") or {}
                proven = ((cls in M.BORDER_STYLE_CLASSES and _bc in ("證實","預設證實"))
                          or _bev_proven
                          or (cls in M.FIXED_CHROME and app.get("fixed_chrome_proven"))
                          or bev_ev.get("basis_band") in (M.NEW_BANDS_V29|M.NEW_BANDS_V30))
                if not proven:
                    border_inf[(cls, app.get("parse_ok"), _bs, _bc,
                                tuple((f,app.get(f),app.get(f+"_default"),_ac.get(f)) for f in _bev),
                                bev_ev.get("basis_band"))]+=1
            if geom:
                _pt,_pb,_rt,_rb=M.color_tiers(app,cls)
                cev=ctl.get("color_evidence") or {}
                if _rt!="proven" and cev.get("basis_band") not in M.NEW_BANDS_V29:
                    color_inf[(cls,_rb,app.get("color_classification"),
                               app.get("parse_ok"))]+=1
                if cls in ("HScrollBar","VScrollBar"):
                    scroll[(cls,app.get("parse_ok"),app.get("color_classification"),
                            tuple(sorted((app.get("props") or {}).keys())))]+=1
            if geom:
                zev=ctl.get("zorder_evidence") or {}
                if zev.get("confidence")!="證實":
                    z_inf_total+=1
                    g=ctl.get("geometry_abs") or geom
                    others=[]
                    for o in clean_ctls:
                        if o is ctl: continue
                        og=o.get("geometry_abs") or o["geometry"]
                        ix0,iy0=max(g[0],og[0]),max(g[1],og[1])
                        ix1,iy1=min(g[0]+g[2],og[0]+og[2]),min(g[1]+g[3],og[1]+og[3])
                        if ix1>ix0 and iy1>iy0:
                            others.append((o,(ix0,iy0,ix1-ix0,iy1-iy0)))
                    for o,inter in others:
                        z_other[o.get("class_name")]+=1
                        z_pair[tuple(sorted((cls,o.get("class_name") or "")))]+=1
print("BORDER_INF",sum(border_inf.values()))
for k,v in border_inf.most_common(30): print(" ",v,k)
print("COLOR_INF",sum(color_inf.values()))
for k,v in color_inf.most_common(30): print(" ",v,k)
print("SCROLL",scroll.most_common(10))
print("COMBO (textNone,textEmpty,conf,p13,p14,parse_ok)")
for k,v in combo.most_common(30): print(" ",v,k)
print("SSRIBBON_NO_AUTOSIZE",len(ssrib))
for s in ssrib: print(" ",s)
print("MENUS_INF")
for m in menus: print(" ",m)
print("Z_INF",z_inf_total,"other classes",z_other.most_common(25))
print("Z_PAIRS",z_pair.most_common(25))
