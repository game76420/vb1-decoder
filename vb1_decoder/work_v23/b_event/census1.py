#!/usr/bin/env python3
import collections, importlib.util, json, os, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v21")); sys.path.insert(0,os.path.join(ROOT,"work_v22"))
import collect as C
from collect147 import plan147
def load(p):
 s=importlib.util.spec_from_file_location("dec",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
D=load(os.path.join(os.path.dirname(__file__),"original.py"))
from multiprocessing import Pool
def init(): pass
def one(item):
 name,rel,ver,grp=item
 if ver==1: return None
 try: r=D.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
 except Exception as e: return dict(name=name,error=repr(e))
 evs=[]; procs=[]
 for mod in r.get("modules",[]):
  for e in mod.get("events",[]): evs.append(e)
  # forms events may duplicate? module events filtered by seg; also check totals
  for p in mod.get("procs",[]):
   ins=p.get("instructions") or []
   procs.append(dict(name=p["name"],desc=p.get("desc"),words=(p.get("descriptor") or {}).get("words"),
     event=p.get("event"),first=[(i["token"],i["mnemonic"],i["operands"]) for i in ins[:6]],
     mn=collections.Counter(i["mnemonic"] for i in ins)))
 return dict(name=name,ver=ver,grp=grp,totals={k:r["totals"].get(k) for k in ("procs","events_total","events_named_control")},evs=evs,procs=procs)
if __name__=="__main__":
 plan=[x for x in plan147() if x[2] in (2,3)]
 with Pool(4) as pool: res=pool.map(one,plan)
 res=[x for x in res if x]
 json.dump(res,open(os.path.join(os.path.dirname(__file__),"census1.json"),"w"),ensure_ascii=False,default=lambda o:dict(o) if isinstance(o,collections.Counter) else str(o))
 print("samples",len(res),"errors",[x for x in res if "error" in x])
 ev=[e for x in res for e in x["evs"]]
 print("module events",len(ev),"named(not event_ff)",sum(1 for e in ev if not e["event"].startswith("event_ff")),"unnamed",sum(1 for e in ev if e["event"].startswith("event_ff")))
 print("by class x ff unnamed:")
 c=collections.Counter((e["class_guess"],e["ff"]) for e in ev if e["event"].startswith("event_ff"))
 for k,v in c.most_common(80): print(k,v)
 print("by class all:")
 c2=collections.Counter(e["class_guess"] for e in ev)
 for k,v in c2.most_common(60): print(k,v)
 print("ff dist unnamed",collections.Counter(e["ff"] for e in ev if e["event"].startswith("event_ff")).most_common())
 print("ff dist named",collections.Counter((e["event"],e["ff"]) for e in ev if not e["event"].startswith("event_ff")).most_common())
 pr=[p for x in res for p in x["procs"]]
 print("procs",len(pr),"with event",sum(1 for p in pr if p["event"]),"with words",sum(1 for p in pr if p["words"]))
 # words field distinct counts
 for wi in range(28):
  vals=collections.Counter(p["words"][wi] for p in pr if p["words"])
  print(f"w{wi} distinct={len(vals)} top={vals.most_common(8)}")
 print("first token/mn",collections.Counter((p["first"][0][0],p["first"][0][1]) if p["first"] else None for p in pr).most_common(20))
 print("first6 patterns sample")
 for p in pr[:5]: print(p["name"],p["first"],p["words"])
