#!/usr/bin/env python3
"""v21 表單統計 126 支 + 字型名/VBX 類別普查（記憶體內，不經 pickle）。"""
import collections, json, os, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,'..'))
sys.path.insert(0,ROOT); sys.path.insert(0,os.path.join(ROOT,'work_v17/audit'))
sys.path.insert(0,os.path.join(ROOT,'work_v19')); sys.path.insert(0,os.path.join(ROOT,'work_v20/b_form'))
sys.path.insert(0,HERE)
import vb1_gui as gui
from collect126 import plan126
from stats_v20 import analyze
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
def one(item):
    name,rel,ver,grp=item; exe=os.path.join(ROOT,rel)
    try:
        rep=gui.decode_file(exe,os.path.join(ROOT,RT[ver])); forms=gui.form_preview_data(rep,exe)
    except Exception as exc:
        return {"sample":name,"ver":ver,"group":grp,"error":str(exc),"forms":[]}
    for f in forms:
        for c in f["controls"]:
            for p in c.get("pictures") or []: p.pop("payload",None)
        for p in f.get("pictures") or []: p.pop("payload",None)
    return {"sample":name,"ver":ver,"group":grp,"forms":forms}
if __name__=='__main__':
    plan=plan126()
    with Pool(4) as pool: rows=pool.map(one,plan)
    for label,subset in (("all126",rows),("all92",[r for r in rows if r["group"]!="v20blind34"]),
                         ("blind34",[r for r in rows if r["group"]=="v20blind34"]),
                         ("main31",[r for r in rows if r["group"]=="main31"])):
        c,cat,ev=analyze(subset)
        print(label,'samples',len(subset),'errors',sum(1 for r in subset if r.get('error')),
              'forms',sum(len(r['forms']) for r in subset),
              'controls',sum(len(f['controls']) for r in subset for f in r['forms']))
        print(label,'counter',json.dumps(c,ensure_ascii=False))
        print(label,'overlap_cat_new',cat,'sum',sum(cat.values()))
        json.dump({'counter':c,'overlap_cat_new':cat},open(os.path.join(HERE,f'stats126_{label}.json'),'w'),ensure_ascii=False,indent=1)
    fonts=collections.Counter(); vbx=collections.Counter(); vbxcap=collections.Counter(); sizes=collections.Counter()
    for r in rows:
        for f in r['forms']:
            for ctl in f['controls']:
                app=ctl.get('appearance') or {}; fd=app.get('font')
                if fd: fonts[fd.get('name')]+=1; sizes[fd.get('size')]+=1
                cls=ctl.get('class_name') or ''
                if cls.startswith('VBX:'):
                    vbx[cls]+=1
                    if ctl.get('caption'): vbxcap[cls]+=1
    print('fonts',fonts.most_common(40))
    print('font sizes',sorted(sizes.items(),key=lambda x:-x[1])[:20])
    print('vbx classes',len(vbx),vbx.most_common(60))
    print('vbx with caption',vbxcap.most_common(60))
    json.dump({'fonts':fonts.most_common(),'sizes':[(str(k),v) for k,v in sizes.most_common()],
               'vbx':vbx.most_common(),'vbx_caption':vbxcap.most_common()},
              open(os.path.join(HERE,'census126.json'),'w'),ensure_ascii=False,indent=1)
