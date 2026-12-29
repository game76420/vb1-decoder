#!/usr/bin/env python3
import collections,importlib.util,json,os,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b"));sys.path.insert(0,os.path.join(ROOT,"work_v21"));sys.path.insert(0,os.path.join(ROOT,"work_v22"))
import collect as C
from collect147 import plan147
def load(p):
 s=importlib.util.spec_from_file_location("dec",p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
D=load(os.path.join(os.path.dirname(__file__),"original.py"))
from multiprocessing import Pool
def one(item):
 name,rel,ver,grp=item
 if ver==1:return None
 try:r=D.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
 except Exception as e:return dict(name=name,error=repr(e))
 procs=[];calls=[]
 for mod in r.get("modules",[]):
  for p in mod.get("procs",[]):
   ins=p.get("instructions") or []
   procs.append(dict(name=p["name"],desc=p.get("desc"),words=(p.get("descriptor") or {}).get("words"),
    seg=mod.get("segment"),event=p.get("event"),
    local_ops=[(i["mnemonic"],i["operands"]) for i in ins if i["mnemonic"] and ("LOCAL" in i["mnemonic"] or "ARG" in i["mnemonic"])][:200]))
   for i in ins:
    if i["token"] in D.VB23_DIRECT_CALL_TOKENS[ver] and len(i["operands"])>=2:
     calls.append((i["token"],i["operands"][0],i["operands"][1]))
 return dict(name=name,ver=ver,grp=grp,procs=procs,calls=calls,totals={k:r["totals"].get(k) for k in ("procs","pseudo_statements","pseudo_restored","events_total")})
if __name__=="__main__":
 plan=[x for x in plan147() if x[2] in (2,3)]
 with Pool(4) as pool:res=[x for x in pool.map(one,plan) if x]
 json.dump(res,open(os.path.join(os.path.dirname(__file__),"census2.json"),"w"),ensure_ascii=False)
 print(len(res),[x for x in res if "error" in x])
 # call token vs target w6, nargs vs w7hi
 ct=collections.Counter();na=collections.Counter()
 for x in res:
  by={p["desc"]:p for p in x["procs"] if p["desc"] is not None}
  for tok,nargs,desc in x["calls"]:
   p=by.get(desc)
   if p and p["words"]:
    ct[(x["ver"],hex(tok),hex(p["words"][6]))]+=1
    na[(nargs,p["words"][7]>>8)]+=1
   else: ct[(x["ver"],hex(tok),"ext/none")]+=1
 for k,v in sorted(ct.items()):print(k,v)
 print("nargs vs w7hi match",sum(v for (n,h),v in na.items() if h==2*n),"/",sum(na.values()))
 print("mismatch",[(k,v) for k,v in na.most_common() if k[1]!=2*k[0]][:20])
 # local op mnemonics
 print(collections.Counter(m for x in res for p in x["procs"] for m,_ in p["local_ops"]).most_common(60))
