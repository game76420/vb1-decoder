import importlib.util, os, collections
ROOT=os.path.abspath("../..")
s=importlib.util.spec_from_file_location("d","../backup_v23_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
cap=[]
orig=D._fp_appearance
def wrap(stream,cls):
    r=orig(stream,cls)
    if r.get("parse_error"): cap.append((cls,bytes(stream),r["parse_error"]))
    return r
D._fp_appearance=wrap
D.analyze(os.path.join(ROOT,"work_v24/e_blind/samples/G630_INVMAZ10/extracted/INVMAZE.EXE"),os.path.join(ROOT,"work_v3/orig/vbrun100.dll"))
for cls,st,err in cap:
    print(cls,err,"len",len(st),st[:80].hex(" "))
print(collections.Counter((c,e.split("@")[0]) for c,_,e in cap))
