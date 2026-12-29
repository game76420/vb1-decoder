#!/usr/bin/env python3
"""匯出未真名屬性分類探針（8 支 v22 口徑 + 主31）。"""
import collections, importlib.util, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); import collect as C
def load(p):
    s=importlib.util.spec_from_file_location("d",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
D=load(os.path.join(HERE,sys.argv[1] if len(sys.argv)>1 else "vb1_decoder_v22_baseline.py"))
plan=[(n,r,v) for n,r,v,g in C.plan() if g=="main31"]
cnt=collections.Counter(); examples={}
for name,rel,ver in plan:
    exe=os.path.join(ROOT,rel); r=D.analyze(exe,os.path.join(ROOT,C.RT[ver]))
    forms=D._exp_collect_forms(exe,r)
    for form in forms:
        items=[("Form",form)]+[(c.get("class_name") or "?",c) for c in form.get("controls") or []]
        for cls,ctl in items:
            props=(ctl.get("appearance") or {}).get("props") or {}
            for k,val in props.items():
                if k=="TAIL": continue
                try: pid=int(k)
                except: cnt[("nonint",cls,k)]+=1; continue
                nm=D._exp_prop_name(ver,cls,pid); vbx=False
                if nm is None and cls.startswith("VBX:"):
                    nm,_=D._exp_vbx_prop_name(cls,pid); vbx=nm is not None
                typ=D._FP_PROP_TYPES.get((cls,pid))
                if typ=="pic" or (isinstance(val,(list,tuple)) and val and val[0]=="pic"):
                    cat="pic_sentinel" if len(val)>1 and val[1] in (-1,0) else "pic"
                elif nm is None: cat="unnamed"
                elif nm in D._EXP_RUNTIME_ONLY: cat="runtime_only"
                elif vbx: cat="vbx_inferred_named"
                else: cat="named"
                cnt[(cat,cls,pid,nm,typ)]+=1
                examples.setdefault((cat,cls,pid),repr(val)[:60])
tot=sum(cnt.values()); print("total props",tot,"samples",len(plan))
bycat=collections.Counter()
for (cat,*_),n in cnt.items(): bycat[cat]+=n
print(bycat)
for (cat,cls,pid,nm,typ),n in cnt.most_common(80):
    if cat in ("unnamed","runtime_only","pic_sentinel"):
        print(n,cat,cls,pid,nm,typ,"ex",examples[(cat,cls,pid)])
json.dump({str(k):v for k,v in cnt.items()},open(os.path.join(HERE,"unresolved_main31.json"),"w"),ensure_ascii=False,indent=1)
