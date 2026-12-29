#!/usr/bin/env python3
"""VBRUN300 handler 靜態反組譯(objdump i8086):盲測 unknown/desync token。只靜態分析不執行。"""
import importlib.util, os, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
s=importlib.util.spec_from_file_location("dec",os.path.join(HERE,"vb1_decoder.py")); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
data=open(os.path.join(ROOT,"work_v6/runtime/VBRUN300.DLL"),"rb").read()
h=D.Vb23Handler(data,3); print("handler seg bytes",len(h.code),"next",h.next_count)
open("/tmp/vbrun300_handler.bin","wb").write(h.code)
for tok in [0x1D63,0x3967,0x3DBD,0x3C11,0x73FE,0x73EF,0x72C3,0x4DEA,0x2A69,0x53E9,0x6D7F,0x7281,0x7317]:
    print(f"\n=== token {tok:#06x} operand_len(sim)={h.operand_len(tok)} semantics={D.vb23_token_semantics(3,tok)}")
    out=subprocess.run(["objdump","-D","-b","binary","-m","i8086","--adjust-vma=0",
        f"--start-address={tok}",f"--stop-address={tok+48}","/tmp/vbrun300_handler.bin"],
        capture_output=True,text=True).stdout
    for line in out.splitlines():
        if ":\t" in line: print(line.split("\t",1)[0].strip(),"\t","\t".join(line.split("\t")[2:]))
