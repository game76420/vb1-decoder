#!/usr/bin/env python3
import os,struct,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,ROOT); sys.path.insert(0,os.path.join(ROOT,"work_v11/longtail")); sys.path.insert(0,os.path.join(ROOT,"work_v20/a_longtail"))
import vb1_decoder as D
from signature import path
CASES=[("Infothek",3,"work_v13/blind/samples/INFOTK15_ZIP/extracted/INFOTHEK.EXE",7,40146,40158),
("WMM",2,"work_v16/blind_vb2/samples/WMM131_ZIP/extracted/WMM.EXE",4,20218,22641),
("FontMonster seg4",3,"work_v16/blind_vb3/samples/FMONS342_ZIP/extracted/FMONSTER.EXE",4,0,28),
("FontMonster ATM",3,"work_v16/blind_vb3/samples/FMONS342_ZIP/extracted/FMONSTER.EXE",None,8112,9201)]
# ATM seg unknown: find by searching modules in analyze? print all segs desync via decode
for name,ver,rel,segidx,start,desync in CASES:
 data=open(os.path.join(ROOT,rel),'rb').read(); ne=D.NEFile(data,os.path.basename(rel))
 rt=open(os.path.join(ROOT,f"work_v6/runtime/VBRUN{ver}00.DLL"),'rb').read(); h=D.Vb23Handler(rt,ver)
 print(f"\n=== {name} VB{ver} handler_code_len={len(h.code)} ({len(h.code):#x}) seg={segidx}")
 for seg in ne.segments:
  if seg['index']>=4:
   code=ne.segment_bytes(seg); ins,ds=D._vb23_decode_segment(code,h,ver)
   print(f" seg{seg['index']} len={len(code)} insns={len(ins)} desync={ds} procs={len(D._vb23_split_procs(ins,len(code)))} endproc_ok={sum(p['endproc_ok'] for p in D._vb23_split_procs(ins,len(code)))} head={code[:32].hex(' ')}")
 if segidx:
  seg=[s for s in ne.segments if s['index']==segidx][0]; code=ne.segment_bytes(seg)
  print(f" raw@{start:#x}..: {code[start:start+96].hex(' ')}")
  print(f" raw@desync-32 {desync-32:#x}: {code[max(0,desync-32):desync+64].hex(' ')}")
  for off in range(max(0,desync-16),min(len(code)-1,desync+32),2):
   tok=struct.unpack_from('<H',code,off)[0]
   print(f"  word@{off:04x}={tok:04X} mn={D.vb23_token_semantics(ver,tok)} oplen={h.operand_len(tok) if tok<len(h.code) else '>=handler'}")
# handler paths suspect
for ver,toks in [(3,[0x1F6D,0x2416,0x1A8F,0x0034]),(2,[0x6231,0x5E58,0x5B0E])]:
 rt=open(os.path.join(ROOT,f"work_v6/runtime/VBRUN{ver}00.DLL"),'rb').read(); h=D.Vb23Handler(rt,ver)
 for tok in toks:
  print(f"\nVB{ver} handler {tok:04X} mn={D.vb23_token_semantics(ver,tok)} oplen_sim={h.operand_len(tok)} head={h.code[tok:tok+48].hex(' ')}")
  print(" path:",path(h.code,tok,60))
