import importlib.util, os, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v22")); sys.path.insert(0,os.path.join(ROOT,"work_v25","e_blind"))
import collect as C
from collect147 import plan147
s=importlib.util.spec_from_file_location("dec",os.path.join(os.path.dirname(__file__),"backup_v34_decoder.py"))
DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
want={"HelpColr":(2,6),"MultiLabel":None,"MegaJatsy":(9,20)}
for name,rel,ver,grp in plan147():
    if name not in want: continue
    r=DEC.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
    print("\n==",name)
    shown=0
    for mod in r.get("modules",[]):
        for pr in mod.get("procs",[]):
            ins=pr.get("instructions",[])
            for i,insn in enumerate(ins):
                m=insn.get("mnemonic") or ""; ops=insn.get("operands") or []
                if not m.startswith("CALL") or not ops: continue
                frame=None
                for j in range(i-1,max(i-8,-1),-1):
                    if ins[j].get("mnemonic")=="CALL_FRAME_PUSH":
                        frame=(ins[j].get("operands") or [None])[0]; break
                key=(ops[0],frame)
                if name=="MultiLabel" and key not in ((5,14),(3,12)): continue
                if name!="MultiLabel" and key!=want[name]: continue
                if shown>=4: continue
                shown+=1
                print("call",mod.get("name"),pr.get("name"),m,ops,"frame",frame)
                for j in range(max(0,i-30),min(len(ins),i+2)):
                    print("  ",j-i,ins[j].get("mnemonic"),ins[j].get("operands"))
                print()
