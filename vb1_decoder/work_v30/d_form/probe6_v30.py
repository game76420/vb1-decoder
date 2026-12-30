#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v30 D probe6: z 推定者重疊夥伴幾何子集 (form外/Frame內/Shape橢圓角/Line段不交)。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
def clean(c):
    a=c.get("appearance") or {}
    return bool(c.get("geometry") and a.get("visible") is not False
                and not c.get("outside_form_full")
                and c.get("class_name") not in ("Menu","Timer","VBX:CommonDialog"))
def seg_rect(p,q,r):
    # segment vs rect intersection (Liang-Barsky)
    x1,y1=p; x2,y2=q; dx,dy=x2-x1,y2-y1; t0,t1=0.0,1.0
    for pp,qq in ((-dx,x1-r[0]),(dx,r[0]+r[2]-x1),(-dy,y1-r[1]),(dy,r[1]+r[3]-y1)):
        if pp==0:
            if qq<0: return False
        else:
            t=qq/pp
            if pp<0:
                if t>t1: return False
                t0=max(t0,t)
            else:
                if t<t0: return False
                t1=min(t1,t)
    return True
cnt=collections.Counter(); examples=collections.defaultdict(list)
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        ctls=f["controls"]; fg=f.get("geometry")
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
            partners=[]
            for j,o in drawn:
                if i==j: continue
                og=o.get("geometry_abs") or o["geometry"]
                ix0,iy0=max(g[0],og[0]),max(g[1],og[1])
                ix1,iy1=min(g[0]+g[2],og[0]+og[2]),min(g[1]+g[3],og[1]+og[3])
                if ix1>ix0 and iy1>iy0:
                    partners.append((j,o,(ix0,iy0,ix1-ix0,iy1-iy0)))
            if not partners: continue
            # all partners ancestor/descendant or draws-nothing already proven would be proven; here at least one general
            def kind(j,o,inter):
                if j in anc[i] or i in anc[j]: return "anc"
                oa=o.get("appearance") or {}
                # intersection entirely outside form client (form geom w/h, origin 0,0 in abs coords?)
                if fg and (inter[0]+inter[2]<=0 or inter[1]+inter[3]<=0 or inter[0]>=fg[2] or inter[1]>=fg[3]):
                    return "outside_form_inter"
                oc=o.get("class_name")
                og=o.get("geometry_abs") or o["geometry"]
                if oc in ("Frame","VBX:SSFrame","VBX:CGroupBox"):
                    # strictly inside interior, below caption strip (approx 180 twips top), not touching border
                    if inter[0]>og[0]+30 and inter[1]>og[1]+180 and inter[0]+inter[2]<og[0]+og[2]-30 and inter[1]+inter[3]<og[1]+og[3]-30:
                        return "frame_interior"
                if oc=="Shape" and oa.get("shape") in (2,3):
                    # intersection rect corners all outside ellipse and rect doesn't contain center cross?
                    cx,cy=og[0]+og[2]/2,og[1]+og[3]/2; rx,ry=og[2]/2,og[3]/2
                    # closest point in rect to center normalized
                    qx=max(inter[0],min(cx,inter[0]+inter[2])); qy=max(inter[1],min(cy,inter[1]+inter[3]))
                    if ((qx-cx)/rx)**2+((qy-cy)/ry)**2>1:
                        return "shape_ellipse_miss"
                if oc=="Line" and o.get("line_points"):
                    lp=o["line_points"]
                    # line_points relative? geometry_abs offset approx: use bbox offset
                    off=(og[0]-o["geometry"][0], og[1]-o["geometry"][1])
                    p=(lp[0]+off[0],lp[1]+off[1]); q=(lp[2]+off[0],lp[3]+off[1])
                    if not seg_rect(p,q,g): return "line_segment_miss"
                if c.get("class_name")=="Line" and c.get("line_points"):
                    lp=c["line_points"]; off=(g[0]-c["geometry"][0],g[1]-c["geometry"][1])
                    p=(lp[0]+off[0],lp[1]+off[1]); q=(lp[2]+off[0],lp[3]+off[1])
                    if not seg_rect(p,q,og): return "self_line_segment_miss"
                if inter[2]<15 or inter[3]<15: return "thin_inter_lt1px"
                return "general"
            kinds=[kind(j,o,inter) for j,o,inter in partners]
            cnt[("partner_kinds",tuple(sorted(set(kinds))))]+=0
            for k in kinds: cnt[("partner",k)]+=1
            if all(k!="general" for k in kinds):
                cnt[("self_all_nongeneral",tuple(sorted(set(kinds))))]+=1
                if len(examples[tuple(sorted(set(kinds)))])<3:
                    examples[tuple(sorted(set(kinds)))].append((r["sample"],f.get("name"),c.get("class_name"),c.get("name"),g,[(o.get("class_name"),o.get("name")) for j,o,_ in partners]))
            else:
                cnt[("self_has_general",)]+=1
for k,v in cnt.most_common(40): print(v,k)
for k,v in examples.items(): print(k,v)
