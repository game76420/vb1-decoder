#!/usr/bin/env python3
"""v41-D LASERLBL Form1 TabIndex=23 重複原版值證明 (靜態)。
匯出 FRM TabIndex 多重集 vs 二進位解析 (std propmap + VBX MODEL 序
+ _EXP_VBX_TAB_PID) 多重集對照。IDE 載入容忍度未測。"""
import collections, importlib.util, json, os, re
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
s=importlib.util.spec_from_file_location("dec",os.path.join(HERE,"vb1_decoder.py"))
D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
exe=os.path.join(ROOT,"work_v40/f_blind/samples/LSRLBL_ZIP/extracted/LASERLBL.EXE")
r=D.analyze(exe,os.path.join(ROOT,"work_v3/orig/vbrun100.dll"))
forms=D._exp_collect_forms(exe,r)
print("forms",[(f.get("name"),len(f.get("controls") or [])) for f in forms])
def tab_slots(cls,ver=1):
    out=[]
    names=(D._EXP_PROP_NAMES.get(ver) or {}).get(cls) or ()
    if "TabIndex" in names: out.append((names.index("TabIndex"),"std"))
    names=D._EXP_VBX_PROP_NAMES.get(cls) or ()
    if "TabIndex" in names: out.append((names.index("TabIndex"),"vbx_model"))
    if cls in D._EXP_VBX_TAB_PID: out.append((D._EXP_VBX_TAB_PID[cls],"vbx_tab_pid"))
    return out
res={}
for f in forms:
    tabs=collections.Counter(); ctrl=[]
    for c in f.get("controls") or []:
        props=(c.get("appearance") or {}).get("props") or {}
        for slot,src in tab_slots(c.get("class_name")):
            v=props.get(str(slot))
            if isinstance(v,int):
                tabs[v]+=1; ctrl.append((c.get("name"),c.get("class_name"),src,slot,v))
                break
    print(f.get("name"),"binary tabs",sorted(tabs.items()))
    print(" dup23 ctrls",[x for x in ctrl if x[4]==23])
    res[f.get("name")]=dict(binary={str(k):v for k,v in sorted(tabs.items())},
                            dup23=[list(x) for x in ctrl if x[4]==23])
for fname in ("Form1.frm","PrSetup.frm"):
    txt=open(os.path.join(HERE,"exports_v41_new15","v40blind15_LASERLBL",fname),
             "rb").read().decode("latin1")
    tabs=collections.Counter(int(x) for x in re.findall(r"TabIndex\s*=\s*(-?\d+)",txt))
    print(fname,"frm tabs",sorted(tabs.items()))
    res[fname]=dict(frm={str(k):v for k,v in sorted(tabs.items())})
json.dump(res,open(os.path.join(HERE,"tabindex_laserlbl_v41.json"),"w"),indent=1)
