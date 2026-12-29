import importlib.util,re,collections,struct
s=importlib.util.spec_from_file_location("d","vb1_decoder.py"); d=importlib.util.module_from_spec(s); s.loader.exec_module(d)
ROOT="../../"
RT={2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
for ver in (2,3):
 h=d.Vb23Handler(open(ROOT+RT[ver],"rb").read(),ver); code=h.code
 tab=d.VB2_LABELS if ver==2 else {t:re.split(r"[（\s]",v[1],1)[0] for t,v in d.VB3_SEMANTICS.items()}
 mp=collections.defaultdict(set)
 for tok,name in tab.items():
  # scan first 24 bytes for e8 rel16 where target is dispatch helper region (>=0x6b00 vb2 / >=0x7900 vb3 approx) and next byte id
  for i in range(0,20):
   if tok+i+3<len(code) and code[tok+i]==0xe8:
    rel=struct.unpack_from("<h",code,tok+i+1)[0]; tgt=tok+i+3+rel
    if tgt>= (0x6b00 if ver==2 else 0x7900):
     idb=code[tok+i+3]
     if idb<170: mp[idb+1].add((name,hex(tok),hex(tgt)))
     break
 print(f"=== VB{ver}")
 for i in sorted(mp): print(i,sorted(mp[i]))
