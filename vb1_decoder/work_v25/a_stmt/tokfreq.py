import importlib.util,os,sys,collections
ROOT=os.path.abspath("../.."); sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v21")); sys.path.insert(0,os.path.join(ROOT,"work_v24"))
import collect as C
from collect185 import plan166
s=importlib.util.spec_from_file_location("d","vb1_decoder.py"); d=importlib.util.module_from_spec(s); s.loader.exec_module(d)
scope=sys.argv[1] if len(sys.argv)>1 else "main31"
plan=[p for p in plan166() if p[3]==scope and p[2] in (2,3)]
fam=collections.Counter(); unk=collections.Counter(); guess=collections.Counter(); allm=collections.Counter()
for name,rel,ver,grp in plan:
 r=d.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
 for mod in r.get("modules",[]):
  for pr in mod.get("procs",[]):
   for i in pr.get("instructions",[]):
    m=i["mnemonic"] or ""
    allm[(ver,m)]+=1
    if i.get("family"): fam[(ver,i["token"],m)]+=1
    elif not m: unk[(ver,i["token"])]+=1
    elif "GUESS" in m: guess[(ver,i["token"],m)]+=1
 print(name,ver,"done",flush=True)
for title,c in [("FAMILY",fam),("UNKNOWN",unk),("GUESS",guess)]:
 print(title,sum(c.values()))
 for k,v in c.most_common(80): print(v,k if title!="UNKNOWN" else (k[0],hex(k[1])))
