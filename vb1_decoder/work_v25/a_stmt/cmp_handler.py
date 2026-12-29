import importlib.util,sys
s=importlib.util.spec_from_file_location("d","vb1_decoder.py"); d=importlib.util.module_from_spec(s); s.loader.exec_module(d)
codes={}
for ver,rt in [(2,"../../work_v6/runtime/VBRUN200.DLL"),(3,"../../work_v6/runtime/VBRUN300.DLL")]:
 codes[ver]=d.Vb23Handler(open(rt,"rb").read(),ver).code
for a in sys.argv[1:]:
 tok=int(a,0); b2=codes[2][tok:tok+32]; b3=codes[3][tok:tok+32]
 # compare ignoring call rel16 targets: mask e8 xx xx
 def mask(b):
  b=bytearray(b); i=0
  while i<len(b)-2:
   if b[i]==0xe8: b[i+1]=b[i+2]=0; i+=3
   else: i+=1
  return bytes(b)
 print(hex(tok),"same32",b2==b3,"masked",mask(b2)==mask(b3))
 print(" vb2",b2.hex(' ')); print(" vb3",b3.hex(' '))
