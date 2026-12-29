#!/usr/bin/env python3
import collections, importlib.util, json, os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
RT={3:"work_v6/runtime/VBRUN300.DLL"}
s=importlib.util.spec_from_file_location("dec",os.path.join(HERE,"vb1_decoder.py")); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
sel={x["name"]:x for x in json.load(open("sources.json"))["selected"]}
for name,toks in [("Scat101",[0x73FE,0x73EF]),("Wingo130",[0x4DEA,0x73FE]),("Ultima21",[0x3967,0x3DBD])]:
    x=sel[name]; r=D.analyze(os.path.join(ROOT,x["exe_path"]),os.path.join(ROOT,RT[3]))
    for tok in toks:
        ops=collections.Counter(); shown=0
        for mod in r["modules"]:
            for p in mod.get("procs") or []:
                ins=p.get("instructions") or []
                for i,y in enumerate(ins):
                    if y["token"]==tok:
                        ops[tuple(y.get("operands") or [])]+=1
                        if shown<2:
                            print(name,hex(tok),"ctx",[(z.get("mnemonic") or hex(z["token"]),z.get("operands")) for z in ins[max(0,i-4):i+3]])
                            shown+=1
            pb=mod.get("pseudo_basic") or []
            lines=pb if isinstance(pb,list) else str(pb).splitlines()
            for ln in lines:
                if hex(tok) in str(ln).lower() or f"{tok:04x}" in str(ln).lower():
                    print(name,"pseudo",str(ln)[:220]); break
        print(name,hex(tok),"operands",ops.most_common(5))
