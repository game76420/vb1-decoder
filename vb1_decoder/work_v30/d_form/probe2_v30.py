#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v30 D probe2: color/border approx 池 + TextBox等 props + z重疊夥伴 + menu/icon。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
# replicate measure color/border approx classification roughly via evidence fields
color_pool = collections.Counter(); border_pool = collections.Counter()
textbox_props = collections.Counter(); list_props = collections.Counter()
z_partner = collections.Counter(); z_self = collections.Counter()
overlap_pairs = collections.Counter()
def clean(c):
    a = c.get("appearance") or {}
    return bool(c.get("geometry") and a.get("visible") is not False
                and not c.get("outside_form_full")
                and c.get("class_name") not in ("Menu","Timer","VBX:CommonDialog"))
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        ctls = f["controls"]
        # ancestors
        anc = []
        for c in ctls:
            s=set(); p=c.get("parent_pos"); seen=0
            while p is not None and 0<=p<len(ctls) and seen<64:
                s.add(p); p=ctls[p].get("parent_pos"); seen+=1
            anc.append(s)
        for i,c in enumerate(ctls):
            cls=c.get("class_name") or ""; app=c.get("appearance") or {}
            conf=app.get("confidence") or {}; geom=c.get("geometry")
            if cls in ("TextBox","ComboBox","ListBox","DriveListBox","DirListBox","FileListBox") and geom and not app.get("font"):
                props=app.get("props") or {}
                strprops=tuple(sorted((k,repr(v)[:30]) for k,v in props.items() if isinstance(v,str)))
                textbox_props[(cls, app.get("parse_ok"), c.get("caption"), c.get("caption_source"), strprops)] += 1
            if geom and cls not in ("Menu","Timer","VBX:CommonDialog"):
                # color: stored proven used? approximate: any color field stored/default
                fields=("back_color","fore_color","border_color","fill_color")
                stored=[fld for fld in fields if app.get(fld) is not None]
                defaults=[fld for fld in fields if app.get(fld+"_default") is not None]
                cev=(c.get("color_evidence") or {}).get("basis_band")
                color_pool[(cls, tuple(stored), tuple(defaults), app.get("color_classification"), cev)] += 1
                bev=(c.get("border_evidence") or {}).get("basis_band")
                border_pool[(cls, app.get("border_style"), app.get("border_style_default"),
                             conf.get("border_style"), app.get("fixed_chrome_proven"), bev)] += 1
        # z partners for inferred
        drawn=[(i,c) for i,c in enumerate(ctls) if clean(c)]
        for i,c in drawn:
            ze=c.get("zorder_evidence") or {}
            if ze.get("confidence")=="證實": continue
            g=c.get("geometry_abs") or c["geometry"]
            partners=[]
            for j,o in drawn:
                if i==j: continue
                og=o.get("geometry_abs") or o["geometry"]
                if min(g[0]+g[2],og[0]+og[2])>max(g[0],og[0]) and min(g[1]+g[3],og[1]+og[3])>max(g[1],og[1]):
                    if j in anc[i] or i in anc[j]: continue
                    partners.append(o)
            z_self[(c.get("class_name"), len(partners))]+=1
            for o in partners:
                oa=o.get("appearance") or {}
                z_partner[(o.get("class_name"), oa.get("back_style"),
                           (oa.get("confidence") or {}).get("back_style"),
                           oa.get("border_style"), oa.get("border_style_default"),
                           oa.get("fill_style"), bool(o.get("caption")),
                           o.get("class_name")=="Frame")] += 1
print("== textbox/list font-missing props (top 40)")
for k,v in textbox_props.most_common(40): print(v,k)
print("\n== color pool: classes with no stored color (top 40)")
cc=collections.Counter()
for (cls,stored,defaults,classif,cev),v in color_pool.items():
    if not stored: cc[(cls,defaults,classif,cev)]+=v
for k,v in cc.most_common(40): print(v,k)
print("\n== border pool no border_style/default/fixed (top 40)")
bb=collections.Counter()
for (cls,bs,bsd,conf,fixed,bev),v in border_pool.items():
    if bs is None and bsd is None and not fixed: bb[(cls,conf,bev)]+=v
for k,v in bb.most_common(40): print(v,k)
print("\n== z inferred partner classes/attrs top 40")
for k,v in z_partner.most_common(40): print(v,k)
print("\n== z inferred self partner-count dist", collections.Counter({n:sum(v for (c,n2),v in z_self.items() if n2==n) for n in range(0,10)}))
