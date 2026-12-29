#!/usr/bin/env python3
"""ON_ERROR_GUESS 語境探針（靜態）。"""
import importlib.util, os, sys, collections
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v24")); sys.path.insert(0,HERE)
import collect as C
from quant_v27 import plan227
s=importlib.util.spec_from_file_location("dec",os.path.join(HERE,"pkg_before","vb1_decoder.py"))
DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
want={"GradeBook","GradeBook302","WinBond31a","HebrewCalendar"}
for name,rel,ver,grp in plan227():
    if name not in want: continue
    r=DEC.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
    print("##",name,ver)
    pos=collections.Counter(); neigh=collections.Counter(); shown=0
    for mod in r.get("modules",[]):
        for pr in mod.get("procs",[]):
            ins=pr.get("instructions",[])
            has_goto=any((i["mnemonic"] or "").startswith("ON_ERROR_GOTO") for i in ins)
            for idx,i in enumerate(ins):
                if i["mnemonic"]=="ON_ERROR_GUESS":
                    pos[(idx==len(ins)-1, idx>=len(ins)-4, has_goto)]+=1
                    neigh[(ins[idx-1]["mnemonic"] if idx else None,
                           ins[idx+1]["mnemonic"] if idx+1<len(ins) else None)]+=1
                    if shown<4:
                        shown+=1
                        print(pr.get("name"),idx,"/",len(ins),
                              [(x["mnemonic"],x["operands"]) for x in ins[max(0,idx-4):idx+5]])
    print(" pos(last,near_end,has_on_error_goto)",pos)
    print(" neigh",neigh.most_common(10))
