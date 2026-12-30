import importlib.util, os, sys, collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v22")); sys.path.insert(0,os.path.join(ROOT,"work_v25","e_blind"))
import collect as C
from collect147 import plan147
s=importlib.util.spec_from_file_location("dec",os.path.join(os.path.dirname(__file__),"backup_v34_decoder.py"))
DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
orig=DEC._vb23_declare_solve_call
LOG=[]
def wrap(call):
    st,solved=orig(call)
    LOG.append((dict(call),st,solved))
    return st,solved
DEC._vb23_declare_solve_call=wrap
targets={"HelpColr","MultiLabel","MegaJatsy"}
for name,rel,ver,grp in plan147():
    if name not in targets: continue
    LOG.clear()
    exe=os.path.join(ROOT,rel)
    r=DEC.analyze(exe,os.path.join(ROOT,C.RT[ver]))
    print("\n==",name)
    want={}
    for d in r.get("declares",[]):
        if not d.get("signature_typed_complete") and d.get("call_sites") and not d.get("arg_types"):
            for o in d.get("desc_offs") or []: want[o]=(d["dll"],d["name"])
    print("want",want)
    cnt=collections.Counter()
    for call,st,solved in LOG:
        if call["desc"] in want:
            key=(want[call["desc"]],st,call["nargs"],call["frame"],tuple(call["fixups"]),tuple(str(x) for x in call["popped"]))
            cnt[key]+=1
    for k,v in cnt.most_common(): print(v,k)
    # all non-unique stats
    print("all status",collections.Counter(st for _,st,_ in LOG))
