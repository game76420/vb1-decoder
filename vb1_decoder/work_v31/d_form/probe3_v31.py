#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import collections, pickle, sys
rows=pickle.load(open(sys.argv[1],"rb"))
want={"VBX:Mh3dButn","VBX:MhFileList","VBX:csPicture","VBX:MhThreed",
"VBX:TxtWnd","VBX:MhInvisible","VBX:SSDir","VBX:PictureClip","VBX:GRAPH",
"VBX:MhState","VBX:StatusBar","VBX:MhCommand","VBX:SSRibbon","CommandButton"}
cnt=collections.Counter(); propvals=collections.defaultdict(collections.Counter)
cmd_sample=collections.Counter()
for r in rows:
    if r.get("error"): continue
    for form in r["forms"]:
        for ctl in form.get("controls") or []:
            cls=ctl.get("class_name") or ""
            if cls not in want: continue
            app=ctl.get("appearance") or {}; props=app.get("props") or {}
            cnt[(cls,app.get("parse_ok"),bool(ctl.get("geometry")))]+=1
            for k,v in props.items():
                if isinstance(v,(int,str)) and k!="TAIL":
                    propvals[(cls,k)][v]+=1
            if cls=="CommandButton" and app.get("back_color"):
                cmd_sample[(r["sample"],app.get("back_color"))]+=1
            if cls=="VBX:SSRibbon":
                pm=ctl.get("picture_mode") or {}
                if pm.get("autosize") not in (0,1,2):
                    pics=ctl.get("pictures") or []
                    print("SSRIB",r["sample"],form.get("name"),ctl.get("name"),
                          "geom",ctl.get("geometry"),"p20",props.get("20"),
                          "parse_ok",app.get("parse_ok"),"props",props,
                          "pics",[(p.get("prop"),p.get("width"),p.get("height"),
                                   p.get("decode_ok")) for p in pics])
for cls in sorted(want):
    print("\n==",cls,[ (k,v) for k,v in cnt.items() if k[0]==cls])
    for (c,k),vals in sorted(propvals.items(),key=lambda x:(x[0][0],int(x[0][1]) if x[0][1].isdigit() else 999)):
        if c==cls:
            print("  prop",k,vals.most_common(6),"distinct",len(vals))
print("\nCMD stored back by sample",cmd_sample.most_common(20))
