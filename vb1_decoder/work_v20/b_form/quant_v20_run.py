#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v20 副本全語料量化（記憶體內收集+分析，不經 pickle 快取）。"""
import json,os,sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(os.path.join(HERE,'../..'))
sys.path.insert(0,os.path.join(HERE,'pkg_v20'))
sys.path.insert(0,os.path.join(ROOT,'work_v17/audit'))
sys.path.insert(0,os.path.join(ROOT,'work_v19'))
sys.path.insert(0,HERE)
import vb1_gui as gui
from audit_visual import build_plan
from stats_v19 import stats as stats_v19
from stats_v20 import analyze
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
def one(item):
    name,rel,ver,grp=item;exe=os.path.join(ROOT,rel)
    try:
        rep=gui.decode_file(exe,os.path.join(ROOT,RT[ver]))
        forms=gui.form_preview_data(rep,exe)
    except Exception as exc:
        return {"sample":name,"ver":ver,"error":str(exc),"forms":[]}
    for f in forms:
        for c in f["controls"]:
            for p in c.get("pictures") or []: p.pop("payload",None)
        for p in f.get("pictures") or []: p.pop("payload",None)
    return {"sample":name,"ver":ver,"forms":forms}
TARGET={'VBX:CommonDialog','VBX:MhFileList','VBX:csPicture','VBX:ClfFld100','VBX:vsPrinter','VBX:MhState','VBX:StatusBar','VBX:MhTool','VBX:MhCommand','VBX:MsgBlaster','VBX:TxtWnd','VBX:MhSpread','VBX:MHChart','VBX:VideoSoftAwk','VBX:CurTimeCtl','VBX:SSMenu','VBX:SSDir','VBX:SSDrive','VBX:SSFile','VBX:VBAScroll','VBX:Mh3dCalendar','VBX:ImageMan','VBX:VBMailslots','VBX:VBMsg','VBX:Init','VBX:CSPict'}
if __name__=='__main__':
    plan=build_plan()
    with Pool(4) as pool: rows=pool.map(one,plan)
    print('samples',len(rows),'errors',sum(1 for r in rows if r.get('error')),'forms',sum(len(r['forms']) for r in rows),'controls',sum(len(f['controls']) for r in rows for f in r['forms']))
    print('stats_v19口徑',stats_v19(rows))
    c,cat,ev=analyze(rows)
    print('counter',json.dumps(c,ensure_ascii=False,indent=1))
    print('overlap_cat_new',cat,'sum',sum(cat.values()))
    for cls in sorted(TARGET):
        line=[]
        for fld in ('enabled','visible'):
            d={str(k[2])+'/'+str(k[3]):v for k,v in ev.items() if k[0]==cls and k[1]==fld}
            line.append(f"{fld}={d}")
        print('EV',cls,' '.join(line))
    json.dump({'counter':c,'overlap_cat_new':cat},open(os.path.join(HERE,'stats_v20.json'),'w'),ensure_ascii=False,indent=1)
