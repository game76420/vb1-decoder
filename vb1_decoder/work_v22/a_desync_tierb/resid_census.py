#!/usr/bin/env python3
"""resid=1 形狀 census：scratch 副本加 hook，只靜態分析。"""
import collections, importlib.util, json, os, re, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v21")); sys.path.insert(0,os.path.join(ROOT,"work_v19/b"))
from collect126 import plan126
import collect as C
src=open(os.path.join(ROOT,"work_v22/a_desync_tierb/vb1_decoder_v22a.py"),encoding="utf-8").read()
hook='''            _resid = stack[prev_depth:]
            if len(_resid) == 1 and sum(reasons.values()) == before:
                RESID1_LOG.append(dict(proc=proc_name, seg=seg_idx,
                    off=stmt[0]["off"], parts=list(parts), resid=_resid[0],
                    mns=[i["mnemonic"] or "UNKNOWN" for i in stmt]))
'''
assert "            _resid = stack[prev_depth:]\n" in src
src=src.replace("            _resid = stack[prev_depth:]\n",hook,1)
src="RESID1_LOG=[]\n"+src
scratch=os.path.join(ROOT,"work_v22/a_desync_tierb/_scratch_resid.py")
open(scratch,"w",encoding="utf-8").write(src)
spec=importlib.util.spec_from_file_location("dec",scratch); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
rows=[]
for name,rel,ver,grp in plan126():
    if ver==1: continue
    D.RESID1_LOG.clear()
    try: D.analyze(os.path.join(ROOT,rel), os.path.join(ROOT,C.RT[ver]))
    except Exception as e: print("ERR",name,e); continue
    for r in D.RESID1_LOG: r.update(sample=name,ver=ver,group=grp); rows.append(r)
    print(grp,ver,name,len(D.RESID1_LOG),flush=True)
json.dump(rows,open(os.path.join(ROOT,"work_v22/a_desync_tierb/resid1.json"),"w"),ensure_ascii=False)
def shape(r):
    t=r["resid"]
    if t in ("0","select_expr") or t.startswith("call:"): return "artifact:"+t.split(":")[0]
    if re.fullmatch(r"-?\d+#?",t): return "literal"
    if t.startswith('"'): return "string_literal"
    return "expr"
print("total",len(rows),collections.Counter(shape(r) for r in rows))
expr=[r for r in rows if shape(r)=="expr"]
print("expr resid samples",collections.Counter(r["sample"] for r in expr).most_common(15))
for r in expr[:40]: print(r["sample"],r["proc"],hex(r["off"]),"parts=",r["parts"],"resid=",r["resid"],"mns=",r["mns"][-6:])
