import os,subprocess,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import backup_v30_decoder as D
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
ver=int(sys.argv[1]); toks=[int(x,16) for x in sys.argv[2:]]
path={3:"work_v6/runtime/VBRUN300.DLL",2:"work_v6/runtime/VBRUN200.DLL"}[ver]
data=open(os.path.join(ROOT,path),"rb").read(); h=D.Vb23Handler(data,ver)
open(f"/tmp/vbrun{ver}00_handler.bin","wb").write(h.code)
for tok in toks:
 print(f"\n=== VB{ver} {tok:#06x} sim_operand={h.operand_len(tok)} sem={D.vb23_token_semantics(ver,tok)} raw_before={h.code[tok-8:tok].hex()} raw={h.code[tok:tok+16].hex()}")
 out=subprocess.run(["objdump","-D","-b","binary","-m","i8086","--adjust-vma=0",f"--start-address={max(0,tok-24)}",f"--stop-address={tok+56}",f"/tmp/vbrun{ver}00_handler.bin"],capture_output=True,text=True).stdout
 for line in out.splitlines():
  if ":\t" in line: print(line.split("\t",1)[0].strip(),"\t","\t".join(line.split("\t")[1:]))
