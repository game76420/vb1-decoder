#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import collections, pickle, sys
rows=pickle.load(open(sys.argv[1],"rb"))
stored=collections.Counter(); stored_cls=collections.Counter()
missing_h=collections.Counter(); stored_h=collections.defaultdict(collections.Counter)
for r in rows:
    if r.get("error"): continue
    for form in r["forms"]:
        for ctl in form.get("controls") or []:
            app=ctl.get("appearance") or {}; f=app.get("font")
            cls=ctl.get("class_name") or ""
            if f:
                stored[(f["name"],f["size"],f["flag"]&15)]+=1
                stored_cls[(cls,f["name"],f["size"],f["flag"]&15)]+=1
                if ctl.get("geometry"): stored_h[(f["name"],f["size"])][ctl["geometry"][3]]+=1
            elif ctl.get("geometry") and cls in ("Label","CheckBox","OptionButton"):
                missing_h[(cls,ctl["geometry"][3])]+=1
print("STORED FONT total",sum(stored.values()))
for k,v in stored.most_common(25): print(" ",v,k)
print("MISSING heights Label/Check/Option")
for cls in ("Label","CheckBox","OptionButton"):
    print(" ",cls,[(h,c) for (cl,h),c in missing_h.most_common() if cl==cls][:8])
print("STORED heights by font (Label-ish all)")
for k in list(stored_h)[:0]: pass
for (name,size),h in sorted(stored_h.items(),key=lambda x:-sum(x[1].values()))[:10]:
    print(" ",name,size,h.most_common(5))
