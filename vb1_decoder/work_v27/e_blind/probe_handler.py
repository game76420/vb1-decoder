import os,subprocess,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import backup_v26_decoder as D
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
toks=[int(x,16) for x in sys.argv[1:]] or [0x6C10,0x6D3B,0x773A,0x763F,0x36BC,0x2F1E,0x369E,0x6039,0x74E1]
for ver,path in [(3,"work_v6/runtime/VBRUN300.DLL"),(2,"work_v6/runtime/VBRUN200.DLL")]:
 data=open(os.path.join(ROOT,path),"rb").read(); h=D.Vb23Handler(data,ver)
 open(f"/tmp/vbrun{ver}00_handler.bin","wb").write(h.code)
 print(f"VB{ver} handler bytes",len(h.code))
 for tok in toks:
  print(f"\n=== VB{ver} token {tok:#06x} operand_len(sim)={h.operand_len(tok)} sem={D.vb23_token_semantics(ver,tok)} override={(D.VB3_OVERRIDE if ver==3 else D.VB2_OVERRIDE).get(tok)}")
  out=subprocess.run(["objdump","-D","-b","binary","-m","i8086","--adjust-vma=0",f"--start-address={tok}",f"--stop-address={tok+48}",f"/tmp/vbrun{ver}00_handler.bin"],capture_output=True,text=True).stdout
  for line in out.splitlines():
   if ":\t" in line: print(line.split("\t",1)[0].strip(),"\t","\t".join(line.split("\t")[2:]))
