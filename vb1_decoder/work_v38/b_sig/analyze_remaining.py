#!/usr/bin/env python3
"""v38 B: 未完整64支逐支 dump (insns/sig/desc) 供分類。靜態分析不執行樣本。"""
import importlib.util, json, os, collections
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
RT={2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
SAMPLES=[("CardsMore25","work_v22/c_blind/samples/CardsMore25/extracted/CARDS.EXE",3),
("FootBall10","work_v22/c_blind/samples/FootSteps10/extracted/FOOTBALL.EXE",2),
("GradeBook302","work_v22/c_blind/samples/GradeBook302/extracted/GRADEBK.EXE",3),
("GroceryManager202","work_v22/c_blind/samples/GroceryManager202/extracted/GMW.EXE",2),
("Measures11","work_v22/c_blind/samples/Measures11/extracted/measures.exe",3),
("Spades27","work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE",3),
("HANGEM.EXE","work_v6/samples/vb2/hangem/HANGEM.EXE",2),
("3DXWD.EXE","work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE",3),
("AMAZONS.EXE","work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE",3)]
spec=importlib.util.spec_from_file_location("dec",os.path.join(HERE,"vb1_decoder.py"))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
out=[]
for name,rel,ver in SAMPLES:
    r=D.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,RT[ver]))
    print(name,"modules",len(r.get("modules",[])),"declares",len(r.get("declares") or []))
    if out==[]:
        m0=r["modules"][0]; print("mod keys",sorted(m0.keys()))
        p0=m0["procs"][0]; print("proc keys",sorted(p0.keys()))
        print("insn0",p0.get("instructions",[{}])[:3])
    for mod in r.get("modules",[]):
        for pr in mod.get("procs",[]):
            sg=pr.get("signature") or {}
            full=bool(sg.get("kind_proven") and sg.get("nparam_proven") and sg.get("types_proven") and (sg.get("kind")=="Sub" or sg.get("return_type")))
            if full: continue
            insns=pr.get("instructions") or []
            out.append(dict(sample=name,mod=mod.get("name"),seg=mod.get("segment"),name=pr.get("name"),
                desc_off=pr.get("desc"),event=pr.get("event"),sig=sg,
                words=(pr.get("descriptor") or {}).get("words"),
                ninsn=len(insns),
                insns=[(i.get("mnemonic"),i.get("operands")) for i in insns],
                pseudo=pr.get("pseudo") or pr.get("statements")))
    allp=[]
    for mod in r.get("modules",[]):
        for pr in mod.get("procs",[]):
            allp.append(dict(mod=mod.get("name"),seg=mod.get("segment"),name=pr.get("name"),desc_off=pr.get("desc"),event=pr.get("event"),sig=pr.get("signature"),words=(pr.get("descriptor") or {}).get("words"),insns=[(i.get("mnemonic"),i.get("operands"),i.get("token")) for i in (pr.get("instructions") or [])]))
    json.dump(allp,open(os.path.join(HERE,f"allprocs_{name}.json"),"w"),ensure_ascii=False,default=str)
    # declares dump for alias study
    json.dump(r.get("declares") or [],open(os.path.join(HERE,f"declares_{name}.json"),"w"),ensure_ascii=False,default=str)
print("incomplete",len(out))
json.dump(out,open(os.path.join(HERE,"remaining64.json"),"w"),ensure_ascii=False,default=str)
for p in out:
    sg=p["sig"]
    print(p["sample"],p["name"],"ninsn",p["ninsn"],"np",sg.get("nparam"),"np_proven",sg.get("nparam_proven"),
          "tile",sg.get("param_desc_tile"),"scan",sg.get("param_desc_scan"),
          "params",[(x.get("type"),x.get("byref"),x.get("proven"),x.get("frame_offset"),x.get("desc_tag"),x.get("slot")) for x in sg.get("params",[])],
          "src",sg.get("source"))
