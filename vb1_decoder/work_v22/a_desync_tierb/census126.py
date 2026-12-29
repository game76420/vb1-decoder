#!/usr/bin/env python3
"""全126 census: GUESS token occ + unknown/family + 指定 token 上下文。只靜態。"""
import collections, importlib.util, json, os, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v21")); sys.path.insert(0,os.path.join(ROOT,"work_v19/b"))
from collect126 import plan126
import collect as C
def load(p):
 s=importlib.util.spec_from_file_location("dec",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
D=load(sys.argv[1] if len(sys.argv)>1 else os.path.join(ROOT,"vb1_decoder.py"))
WATCH={(3,0x1F6D),(2,0x6231),(3,0x2416),(3,0x1A8F),(2,0x1F6D)}
toks=collections.Counter(); guess=collections.Counter(); unk=collections.Counter(); fam=collections.Counter()
watch=[]; samples=[]
for name,rel,ver,grp in plan126():
 exe=os.path.join(ROOT,rel); rt=os.path.join(ROOT,C.RT[ver])
 try: r=D.analyze(exe,rt)
 except Exception as e: print("ERR",name,e); continue
 t=r["totals"]; samples.append(dict(name=name,ver=ver,group=grp,restored=t.get("pseudo_restored"),statements=t.get("pseudo_statements"),desyncs=t.get("desyncs")))
 for mod in r.get("modules",[]):
  for proc in mod.get("procs",[]):
   ins=proc.get("instructions") or []
   for i,x in enumerate(ins):
    m=x.get("mnemonic") or "UNKNOWN"; key=(ver,x["token"],m)
    toks[key]+=1
    if "GUESS" in m: guess[key]+=1
    if not x.get("mnemonic"): unk[(ver,x["token"])]+=1
    if x.get("family"): fam[(ver,x["token"],m)]+=1
    if (ver,x["token"]) in WATCH and len([w for w in watch if w['ver']==ver and w['token']==x['token']])<12:
        ctx=[]
        for j in range(max(0,i-4),min(len(ins),i+5)):
            y=ins[j]; ctx.append(f"@{y['off']:04x} {y['token']:04X}:{y.get('mnemonic')}{y.get('operands')}")
        watch.append(dict(sample=name,ver=ver,group=grp,proc=proc.get("name"),token=x["token"],off=x["off"],ops=x.get("operands"),oplen=x.get("oplen"),ctx=ctx))
 print(grp,ver,name,samples[-1]["restored"],"/",samples[-1]["statements"],"desync",samples[-1]["desyncs"],flush=True)
out=dict(samples=samples,
 guess=[dict(ver=k[0],token=f"{k[1]:04X}",mnemonic=k[2],occ=v) for k,v in guess.most_common()],
 unknown=[dict(ver=k[0],token=f"{k[1]:04X}",occ=v) for k,v in unk.most_common()],
 family=[dict(ver=k[0],token=f"{k[1]:04X}",mnemonic=k[2],occ=v) for k,v in fam.most_common()],
 watch=watch,
 totals=dict(guess_occ=sum(guess.values()),guess_distinct=len(guess),unknown_occ=sum(unk.values()),unknown_distinct=len(unk),family_occ=sum(fam.values()),family_distinct=len(fam),
   restored=sum(s["restored"] or 0 for s in samples),statements=sum(s["statements"] or 0 for s in samples),desyncs=sum(s["desyncs"] or 0 for s in samples)))
json.dump(out,open(os.path.join(os.path.dirname(__file__),"census126_v21.json"),"w"),ensure_ascii=False,indent=1)
print(json.dumps(out["totals"],ensure_ascii=False))
print("GUESS by mnemonic:")
bymn=collections.Counter()
for g in out["guess"]: bymn[g["mnemonic"]]+=g["occ"]
for k,v in bymn.most_common(80): print(v,k)
print("WATCH")
for w in watch: print(w["sample"],w["ver"],w["proc"],f"{w['token']:04X}",w["ops"],w["oplen"]," | ".join(w["ctx"]))
