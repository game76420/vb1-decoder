#!/usr/bin/env python3
"""v23 B 量化：原版 vs 新版同語料（147 計畫，VB23 99 支 + 主31 VB1 回歸）。
事件：舊 events_total/named(event_ff) vs 新 bindings/named；
簽名：kind/nparam/types/full 證實率；restored 不退步。"""
import collections,importlib.util,json,os,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b"));sys.path.insert(0,os.path.join(ROOT,"work_v21"));sys.path.insert(0,os.path.join(ROOT,"work_v22"))
import collect as C
from collect147 import plan147
def load(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
OLD=None;NEW=None
def init():
 global NEW
 NEW=load("new",os.path.join(os.path.dirname(__file__),"vb1_decoder.py"))
def summarize(r):
 t=r["totals"]
 ev=[e for f in r.get("forms",[]) for e in f.get("events",[])]
 return dict(statements=t.get("pseudo_statements"),restored=t.get("pseudo_restored"),
  desyncs=t.get("desyncs"),procs=t.get("procs"),
  events_total=t.get("events_total"),events_named=t.get("events_named"),
  ev_unnamed=sum(1 for e in ev if e["event"].startswith(("event_ff","event_idx"))),
  ev_by_name=dict(collections.Counter(e["event"] for e in ev)),
  ev_class_unnamed=dict(collections.Counter(e["class_guess"]+"|"+e["event"] for e in ev if e["event"].startswith(("event_ff","event_idx")))),
  sig={k:t.get(k) for k in t if k.startswith("sig_")},
  nargs_consistent=sum(1 for m in r.get("modules",[]) for p in m.get("procs",[]) if (p.get("signature") or {}).get("nargs_consistent")),
  nargs_checked=sum(1 for m in r.get("modules",[]) for p in m.get("procs",[]) if (p.get("signature") or {}).get("call_nargs")))
def one(item):
 name,rel,ver,grp=item
 exe=os.path.join(ROOT,rel);rt=os.path.join(ROOT,C.RT[ver])
 out=dict(name=name,ver=ver,grp=grp)
 for tag,D in (("new",NEW),):
  try:out[tag]=summarize(D.analyze(exe,rt))
  except Exception as e:out[tag]=dict(error=repr(e))
 return out
if __name__=="__main__":
 from multiprocessing import Pool
 plan=[x for x in plan147() if x[3] in ('main31','v22blind21')]
 with Pool(3,initializer=init) as pool:res=pool.map(one,plan)
 json.dump(res,open(os.path.join(os.path.dirname(__file__),"quant_b.json"),"w"),ensure_ascii=False,indent=1)
 def agg(ss,tag,key):return sum((s[tag].get(key) or 0) for s in ss if "error" not in s[tag])
 for label,ss in [("all147",res),("VB23",[s for s in res if s["ver"] in (2,3)]),
   ("main31",[s for s in res if s["grp"]=="main31"]),
   ("main31_VB23",[s for s in res if s["grp"]=="main31" and s["ver"] in (2,3)]),
   ("blind21",[s for s in res if s["grp"]=="v22blind21"]),
   ("all126",[s for s in res if s["grp"]!="v22blind21"]),
   ("all126_VB23",[s for s in res if s["grp"]!="v22blind21" and s["ver"] in (2,3)])]:
  print(label,len(ss),"restored new",agg(ss,"new","restored"),"/",agg(ss,"new","statements"),
   "desync",agg(ss,"new","desyncs"),
   "events new",agg(ss,"new","events_total"),"named",agg(ss,"new","events_named"),"unnamed",agg(ss,"new","ev_unnamed"),flush=True)
 ss=[s for s in res if s["ver"] in (2,3)]
 sig=collections.Counter()
 for s in ss:sig.update(s["new"].get("sig") or {})
 print("SIG VB23",dict(sig))
 print("nargs consistent",agg(ss,"new","nargs_consistent"),"/",agg(ss,"new","nargs_checked"))
 names=collections.Counter()
 for s in ss:names.update(s["new"].get("ev_by_name") or {})
 print("event names new",names.most_common())
 un=collections.Counter()
 for s in ss:
  for k,v in (s["new"].get("ev_class_unnamed") or {}).items():un[k]+=v
 print("unnamed new",un.most_common(30))
 print("errors",[(s["name"],s["new"].get("error")) for s in res if "error" in s["new"]])
 # restored regressions per sample

