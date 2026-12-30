import importlib.util, os, sys, collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v22")); sys.path.insert(0,os.path.join(ROOT,"work_v25","e_blind"))
import collect as C
from collect147 import plan147
s=importlib.util.spec_from_file_location("dec",os.path.join(os.path.dirname(__file__),"backup_v34_decoder.py"))
DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
targets={"HelpColr":"GetNearestColor","MultiLabel":None,"MegaJatsy":"BitBlt"}
for name,rel,ver,grp in plan147():
    if name not in targets: continue
    exe=os.path.join(ROOT,rel)
    r=DEC.analyze(exe,os.path.join(ROOT,C.RT[ver]))
    print("\n==",name,ver,rel)
    for d in r.get("declares",[]):
        if not d.get("signature_typed_complete") and d.get("call_sites"):
            print(" declare",d["dll"],d["name"],"nargs",d["nargs"],"calls",d["call_sites"],"desc_offs",d.get("desc_offs"),"arg_types",d.get("arg_types"))
    # find call insns to ext desc
    ext={e["desc_off"] for e in r.get("ext_descriptors",[])}
    for mod in r.get("modules",[]):
        for pr in mod.get("procs",[]):
            ins=pr.get("instructions",[])
            for i,insn in enumerate(ins):
                ops=insn.get("operands") or []
                if len(ops)>=2 and ops[1] in ext and "CALL" in (insn.get("mnemonic") or ""):
                    print(" call",mod.get("name"),pr.get("name"),insn.get("mnemonic"),ops)
                    for j in range(max(0,i-25),min(len(ins),i+3)):
                        print("   ",j-i,ins[j].get("mnemonic"),ins[j].get("operands"))
                    print()
