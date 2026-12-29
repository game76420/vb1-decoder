#!/usr/bin/env python3
"""v27D 表單推定分帶組成普查（讀 v26 rows_after.pkl，92支同鏡像）。只靜態讀快取。"""
import pickle, collections, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
rows=pickle.load(open(os.path.join(HERE,"..","..","work_v26","c_form","rows_after.pkl"),"rb"))
out={}
def bump(k,cls,ver,extra=""):
    d=out.setdefault(k,collections.Counter()); d[f"{cls}|VB{ver}{extra}"]+=1
menus=[]; 
for r in rows:
    ver=r.get("ver")
    for f in r.get("forms") or []:
        for c in f.get("controls") or []:
            cls=c.get("class_name") or "?"; app=c.get("appearance") or {}
            conf=app.get("confidence") or {}
            if cls=="Menu" or c.get("menu"):
                m=c.get("menu") or {}
                menus.append((r.get("sample"),ver,f.get("name"),c.get("name"),m))
                bump("menu_level",cls,ver,f"|level={m.get('level')}")
                bump("menu_keys",cls,ver,"|"+",".join(sorted(m.keys())))
            # color default paint inferred candidate: CommandButton?
            if app.get("color_classification"):
                bump("color_classification",cls,ver,"|"+str(app.get("color_classification")))
            for field in ("back_color","fore_color"):
                bump(f"color_{field}_conf",cls,ver,"|"+str(conf.get(field))+"|src="+str(app.get(field+"_source")))
            bump("font_conf",cls,ver,"|"+str(conf.get("font"))+"|hasfont="+str(bool(app.get("font") or c.get("font")))+"|formfont="+str(bool((f.get("appearance") or {}).get("font"))))
            bump("border_conf",cls,ver,"|"+str(conf.get("border_style"))+"|fixed="+str(app.get("fixed_chrome_proven")))
            pm=c.get("picture_mode") or {}
            if pm: bump("picture_mode",cls,ver,"|"+str(pm.get("kind"))+"/"+str(pm.get("mode"))+"|"+str(pm.get("confidence"))[:40])
            ze=c.get("zorder_evidence") or {}
            bump("zorder",cls,ver,"|"+str(ze.get("confidence"))+"|ovl="+str(ze.get("overlap_clean_count"))+"|vis="+str(app.get("visible"))+"|backstyle="+str(app.get("back_style")))
            if c.get("geometry_evidence",{}).get("confidence")!="證實":
                bump("geom_nonproven",cls,ver,"|"+str(c.get("geometry_evidence",{}).get("confidence")))
res={k:dict(v.most_common()) for k,v in out.items()}
json.dump(res,open(os.path.join(HERE,"form_census.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
for k in ("menu_level","color_classification","font_conf","border_conf","picture_mode","geom_nonproven"):
    print("##",k)
    for kk,v in list(res.get(k,{}).items())[:25]: print(v,kk)
print("## menu sample",menus[:3])
print("## zorder top")
for kk,v in list(res.get("zorder",{}).items())[:20]: print(v,kk)
