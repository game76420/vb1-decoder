import collections, json, os, sys
ROOT=os.path.abspath('.')
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v24")); sys.path.insert(0,os.path.join(ROOT,"work_v25","e_blind"))
import collect as C
from quant_v25 import plan206
import importlib.util
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
plan=[p for p in plan206() if p[3] in ("main31","v22blind21") and p[2] in (2,3)]
print(len(plan),plan[:3])
out=[]
for name,rel,ver,grp in plan:
    r=D.analyze(os.path.join(ROOT,rel), os.path.join(ROOT,C.RT[ver]))
    for mod in r["modules"]:
        for pr in mod["procs"]:
            sg=pr.get("signature") or {}
            out.append(dict(sample=name,ver=ver,mod=mod["name"],name=pr["name"],desc=pr.get("desc"),
                event=(pr.get("event") or {}).get("event"), evclass=(pr.get("event") or {}).get("class_guess"),
                evctrl=(pr.get("event") or {}).get("control"), evidx=(pr.get("event") or {}).get("event_index"),
                kind=sg.get("kind"),ret=sg.get("return_type"),nparam=sg.get("nparam"),
                types=[p.get("type") for p in sg.get("params",[])],
                kp=sg.get("kind_proven"),np=sg.get("nparam_proven"),tp=sg.get("types_proven"),
                call_nargs=sg.get("call_nargs"),bindings=sg.get("event_bindings"),
                words=(pr.get("descriptor") or {}).get("words"),
                insns=[[i["mnemonic"],i["operands"]] for i in pr["instructions"]]))
    print(name,ver,'done',flush=True)
json.dump(out,open('work_v27/a_sig/procs_mainblind.json','w'),ensure_ascii=False)
print('procs',len(out),'complete',sum(1 for p in out if p['kp'] and p['np'] and p['tp']))
