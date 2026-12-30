#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v31 D z 子集普查: z 推定者重疊對象全為某子集者計數。"""
import collections, pickle, sys
rows=pickle.load(open(sys.argv[1],"rb"))
def clean(c):
    a=c.get("appearance") or {}
    return bool(c.get("geometry") and a.get("visible") is not False
                and not c.get("outside_form_full")
                and c.get("class_name") not in ("Menu","Timer","VBX:CommonDialog"))
cnt=collections.Counter(); examples=collections.defaultdict(list)
for r in rows:
    if r.get("error"): continue
    for form in r["forms"]:
        ctls=form.get("controls") or []
        fgeom=form.get("geometry")
        anc=[]
        for c in ctls:
            s=set(); p=c.get("parent_pos"); seen=0
            while p is not None and 0<=p<len(ctls) and seen<64:
                s.add(p); p=ctls[p].get("parent_pos"); seen+=1
            anc.append(s)
        clean_idx=[i for i,c in enumerate(ctls) if clean(c)]
        for pos,ctl in enumerate(ctls):
            if not ctl.get("geometry"): continue
            zev=ctl.get("zorder_evidence") or {}
            if zev.get("confidence")=="證實": continue
            if not clean(ctl): continue
            g=ctl.get("geometry_abs") or ctl["geometry"]
            others=[]
            for oi in clean_idx:
                if oi==pos: continue
                o=ctls[oi]; og=o.get("geometry_abs") or o["geometry"]
                ix0,iy0=max(g[0],og[0]),max(g[1],og[1])
                ix1,iy1=min(g[0]+g[2],og[0]+og[2]),min(g[1]+g[3],og[1]+og[3])
                if ix1>ix0 and iy1>iy0:
                    others.append((oi,o,(ix0,iy0,ix1-ix0,iy1-iy0)))
            def is_anc(oi): return oi in anc[pos] or pos in anc[oi]
            def frame_interior(o,inter):
                if o.get("class_name") not in ("Frame","VBX:SSFrame","VBX:CGroupBox"):
                    return False
                og=o.get("geometry_abs") or o["geometry"]
                # inter strictly inside, below caption band 255, inset 45
                return (inter[0]>og[0]+45 and inter[1]>og[1]+255
                        and inter[0]+inter[2]<og[0]+og[2]-45
                        and inter[1]+inter[3]<og[1]+og[3]-45)
            def image_subset(o,inter):
                # other Image crop: painted = picture natural rect at top-left
                for c_,o_ in ((ctl,o),(o,ctl)):
                    if o_.get("class_name")!="Image": continue
                    pm=o_.get("picture_mode") or {}
                    if pm.get("stretch"): continue
                    pics=[p for p in o_.get("pictures") or []
                          if p.get("payload_present") and not p.get("sentinel")]
                    og=o_.get("geometry_abs") or o_["geometry"]
                    if not pics:
                        # no picture, border?
                        app=o_.get("appearance") or {}
                        bs=app.get("border_style")
                        if bs is None: bs=app.get("border_style_default")
                        if bs==0: return True
                        continue
                    p=pics[0]
                    if not p.get("width"): continue
                    pw,ph=p["width"]*15,p["height"]*15
                    # inter disjoint from painted rect (og[0],og[1],pw,ph)
                    if (inter[0]>=og[0]+pw or inter[1]>=og[1]+ph
                            or inter[0]+inter[2]<=og[0]
                            or inter[1]+inter[3]<=og[1]):
                        return True
                return False
            def label_transp(o,inter):
                for c_,o_ in ((ctl,o),(o,ctl)):
                    if o_.get("class_name")!="Label": continue
                    app=o_.get("appearance") or {}
                    if app.get("back_style")!=0: continue
                    if (app.get("confidence") or {}).get("back_style")!="證實": continue
                    bs=app.get("border_style")
                    if bs is None: bs=app.get("border_style_default")
                    if bs!=0: continue
                    # caption empty already draws_nothing; here caption non-empty
                    # inter below first line: need font height; use 255 band
                    og=o_.get("geometry_abs") or o_["geometry"]
                    if inter[1]>=og[1]+255:
                        return True
                return False
            def inter_outside(o,inter):
                if not fgeom: return False
                # form client approx (0,0,w,h); inter disjoint
                return (inter[0]>=fgeom[2] or inter[1]>=fgeom[3]
                        or inter[0]+inter[2]<=0 or inter[1]+inter[3]<=0)
            def runtime_inv(o,inter):
                return o.get("class_name") in (
                    "VBX:PictureClip","VBX:MhInvisible","VBX:ctTIPS",
                    "VBX:vsInForm","VBX:CSFORM","VBX:SSMenu","VBX:Init",
                    "VBX:VBMsg","VBX:MsgBlaster","VBX:VBMailslots",
                    "VBX:VideoSoftAwk","VBX:Ctl3D","VBX:BLCtl3D",
                    "VBX:BLFormEx","VBX:DBTTip","VBX:MsgHook","VBX:VBIO")
            for name,fn in (("frame_interior",frame_interior),
                            ("image_subset",image_subset),
                            ("label_transp_below",label_transp),
                            ("inter_outside_form",inter_outside),
                            ("runtime_invisible_other",runtime_inv)):
                if others and all(is_anc(oi) or fn(o,inter)
                                  for oi,o,inter in others):
                    cnt[name]+=1
                    if len(examples[name])<5:
                        examples[name].append((r["sample"],form.get("name"),
                            ctl.get("name"),ctl.get("class_name"),
                            [(o.get("name"),o.get("class_name")) for oi,o,i in others if not is_anc(oi)]))
            # combined all subsets
            if others and all(is_anc(oi) or frame_interior(o,inter)
                              or image_subset(o,inter) or label_transp(o,inter)
                              or inter_outside(o,inter) or runtime_inv(o,inter)
                              for oi,o,inter in others):
                cnt["combined"]+=1
            cnt["z_inferred_clean"]+=1
print(cnt)
for k,v in examples.items(): print(k,v)
