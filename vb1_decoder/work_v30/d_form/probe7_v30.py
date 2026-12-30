#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v30 D probe7: z partner Shape/Image painted-subset disjoint counts."""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
def clean(c):
    a=c.get("appearance") or {}
    return bool(c.get("geometry") and a.get("visible") is not False
                and not c.get("outside_form_full")
                and c.get("class_name") not in ("Menu","Timer","VBX:CommonDialog"))
cnt=collections.Counter(); ex=collections.defaultdict(list)
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        ctls=f["controls"]
        anc=[]
        for c in ctls:
            s=set(); p=c.get("parent_pos"); seen=0
            while p is not None and 0<=p<len(ctls) and seen<64:
                s.add(p); p=ctls[p].get("parent_pos"); seen+=1
            anc.append(s)
        drawn=[(i,c) for i,c in enumerate(ctls) if clean(c)]
        for i,c in drawn:
            ze=c.get("zorder_evidence") or {}
            if ze.get("confidence")=="證實": continue
            g=c.get("geometry_abs") or c["geometry"]
            kinds=[]
            for j,o in drawn:
                if i==j: continue
                og=o.get("geometry_abs") or o["geometry"]
                ix0,iy0=max(g[0],og[0]),max(g[1],og[1])
                ix1,iy1=min(g[0]+g[2],og[0]+og[2]),min(g[1]+g[3],og[1]+og[3])
                if ix1<=ix0 or iy1<=iy0: continue
                if j in anc[i] or i in anc[j]:
                    kinds.append("anc"); continue
                oa=o.get("appearance") or {}; oc=o.get("class_name")
                conf=oa.get("confidence") or {}
                kind="general"
                if oc=="Shape":
                    back=oa.get("back_style"); 
                    if back is None: back=oa.get("back_style_default")
                    bs=oa.get("border_style")
                    if bs is None: bs=oa.get("border_style_default")
                    # transparent fill: back_style 0 and fill_style !=0 (solid)
                    if back==0 and conf.get("back_style") in ("證實","預設證實") and oa.get("fill_style")!=0:
                        bw=(oa.get("border_width") or 1)*15
                        # intersection strictly inside outline band
                        if ix0>og[0]+bw and iy0>og[1]+bw and ix1<og[0]+og[2]-bw and iy1<og[1]+og[3]-bw:
                            kind="shape_interior_disjoint"
                        elif bs==0 and conf.get("border_style") in ("證實","預設證實"):
                            kind="shape_nothing"
                elif oc=="Image":
                    bs=oa.get("border_style")
                    if bs is None: bs=oa.get("border_style_default")
                    pm=o.get("picture_mode") or {}
                    pics=[p for p in o.get("pictures") or [] if p.get("payload_present") and not p.get("sentinel")]
                    if bs==0 and conf.get("border_style") in ("證實","預設證實") and oa.get("transparent_proven"):
                        if not pics:
                            kind="image_nothing"
                        elif not pm.get("stretch") and pics[0].get("width"):
                            pw,ph=pics[0]["width"]*15,pics[0]["height"]*15
                            # painted subrect top-left natural size (crop)
                            if ix0>=og[0]+pw or iy0>=og[1]+ph:
                                kind="image_picture_disjoint"
                elif oc=="Label":
                    bs=oa.get("border_style")
                    if bs is None: bs=oa.get("border_style_default")
                    if oa.get("back_style")==0 and conf.get("back_style")=="證實" and bs==0:
                        kind="label_transparent_text"
                kinds.append(kind)
                cnt[("partner",kind)]+=1
            if kinds and all(k!="general" and k!="label_transparent_text" for k in kinds):
                cnt[("self_all",tuple(sorted(set(kinds))))]+=1
                if len(ex[tuple(sorted(set(kinds)))])<3:
                    ex[tuple(sorted(set(kinds)))].append((r["sample"],c.get("class_name"),c.get("name")))
for k,v in cnt.most_common(30): print(v,k)
for k,v in ex.items(): print(k,v)
