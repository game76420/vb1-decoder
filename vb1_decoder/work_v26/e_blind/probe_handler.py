import os,subprocess,sys
sys.path.insert(0,'.'); import backup_v25_decoder as D
ROOT=os.path.abspath('../..')
for ver,path in [(3,"work_v6/runtime/VBRUN300.DLL"),(2,"work_v6/runtime/VBRUN200.DLL")]:
 data=open(os.path.join(ROOT,path),"rb").read(); h=D.Vb23Handler(data,ver)
 print(f"VB{ver} handler bytes",len(h.code))
 open(f"/tmp/vbrun{ver}00_handler.bin","wb").write(h.code)
 for tok in [0x0D39,0x0D43,0x0D57,0x0D2F]:
  print(f"\n=== VB{ver} token {tok:#06x} operand_len(sim)={h.operand_len(tok)} sem={D.vb23_token_semantics(ver,tok)} override={(D.VB3_OVERRIDE if ver==3 else D.VB2_OVERRIDE).get(tok)}")
  out=subprocess.run(["objdump","-D","-b","binary","-m","i8086","--adjust-vma=0",f"--start-address={tok}",f"--stop-address={tok+40}",f"/tmp/vbrun{ver}00_handler.bin"],capture_output=True,text=True).stdout
  for line in out.splitlines():
   if ":\t" in line: print(line.split("\t",1)[0].strip(),"\t","\t".join(line.split("\t")[2:]))

for tok in [0x3654,0x4000,0x2A69,0x74EE,0x39FE,0x0D4D]:
 data=open(os.path.join(ROOT,"work_v6/runtime/VBRUN300.DLL"),"rb").read(); h=D.Vb23Handler(data,3)
 print(f"\n=== VB3 token {tok:#06x} operand_len(sim)={h.operand_len(tok)} sem={D.vb23_token_semantics(3,tok)}")
 out=subprocess.run(["objdump","-D","-b","binary","-m","i8086","--adjust-vma=0",f"--start-address={tok}",f"--stop-address={tok+56}","/tmp/vbrun300_handler.bin"],capture_output=True,text=True).stdout
 for line in out.splitlines():
  if ":\t" in line: print(line.split("\t",1)[0].strip(),"\t","\t".join(line.split("\t")[2:]))
