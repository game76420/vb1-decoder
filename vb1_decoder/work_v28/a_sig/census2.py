#!/usr/bin/env python3
"""v28A 普查: heap 模板參數描述子 frame offset (operand-4) 全語料。
樣本只靜態分析不執行。"""
import collections, importlib.util, json, os, struct, sys
from multiprocessing import Pool
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v24")); sys.path.insert(0,os.path.join(ROOT,"work_v25","e_blind"))
import collect as C
from quant_v25 import plan206
DEC=None
def init():
 global DEC
 s=importlib.util.spec_from_file_location("dec",os.path.join(ROOT,"vb1_decoder.py")); DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
def templates(blob):
 out=collections.defaultdict(list)
 if not blob: return out
 for o in range(len(blob)-8):
  md,size,c,d=struct.unpack_from('<4H',blob,o)
  if size and size%2==0 and 20<=size<=16384 and c==0 and d==30 and o+8+size<=len(blob):
   out[md].append(blob[o+8:o+8+size])
 return out
def one(item):
 name,rel,ver,grp=item
 exe=os.path.join(ROOT,rel)
 try:
  ne=DEC.NEFile(open(exe,'rb').read())
  forms,project,blob,skipped=DEC._vb23_parse_forms(ne,ver)
  tpls=templates(blob)
  r=DEC.analyze(exe,os.path.join(ROOT,C.RT[ver]))
 except Exception as e:
  return dict(name=name,error=repr(e))
 procs=[]
 for mod in r.get("modules",[]):
  md=(mod.get("module_descriptor") or {}).get("module_desc_off")
  # shared operand count in module
  shared=collections.Counter()
  for pr in mod["procs"]:
   ops={i["operands"][0] for i in pr["instructions"] if i["mnemonic"] and "LOCAL" in i["mnemonic"] and i["operands"] and i["operands"][0]<0x8000}
   shared.update(ops)
  for pr in mod["procs"]:
   sg=pr.get("signature") or {}; words=(pr.get("descriptor") or {}).get("words") or []
   imgs=tpls.get(words[10],[]) if len(words)>10 else []
   acc=collections.defaultdict(set)
   for i in pr["instructions"]:
    m=i["mnemonic"] or ""; ops=i["operands"] or []
    if "LOCAL" in m and ops and ops[0]<0x8000 and m not in ("LOCAL_CLEANUP","LOAD_LOCAL_VARIANT_ADDR","STORE_LOCAL_VARIANT"):
     acc[ops[0]].add(m)
   entries=[]
   for op in sorted(acc):
    frames=[]
    for img in imgs:
     if 4<=op<=len(img): frames.append(struct.unpack_from('<h',img,op-4)[0])
     else: frames.append(None)
    entries.append(dict(op=op,shared=shared[op],mn=sorted(acc[op]),frames=frames))
   procs.append(dict(mod=mod["name"],seg=mod["segment"],md=md,ntpl=len(imgs),
    tpl_sizes=[len(x) for x in imgs],name=pr["name"],
    event=(pr.get("event") or {}).get("event"),is_array=(pr.get("event") or {}).get("is_array"),
    kind=sg.get("kind"),ret=sg.get("return_type"),nparam=sg.get("nparam"),
    types=[p.get("type") for p in sg.get("params",[])],
    kp=bool(sg.get("kind_proven")),np=bool(sg.get("nparam_proven")),tp=bool(sg.get("types_proven")),
    call_nargs=sg.get("call_nargs"),w6=words[6] if len(words)>6 else None,w10=words[10] if len(words)>10 else None,
    w7hi=(words[7]>>8) if len(words)>7 else None,acc=entries))
 return dict(name=name,ver=ver,group=grp,procs=procs)
def main():
 plan=[p for p in plan206() if p[3] in ("main31","v22blind21") and p[2] in (2,3)]
 with Pool(4,initializer=init) as pool: samples=pool.map(one,plan)
 out=os.path.join(os.path.dirname(__file__),"census_param_desc.json")
 json.dump(samples,open(out,"w",encoding="utf-8"),ensure_ascii=False)
 ok=[s for s in samples if "error" not in s]
 print("samples",len(ok),"errors",[s["name"] for s in samples if "error" in s])
 print("procs",sum(len(s["procs"]) for s in ok))
if __name__=="__main__": main()
