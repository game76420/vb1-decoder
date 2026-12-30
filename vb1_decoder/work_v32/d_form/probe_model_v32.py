#!/usr/bin/env python3
# v32 D: 目標 VBX MODEL pprops 全表靜態解析 (不執行 VBX)
import os, re, struct, sys
ROOT=os.path.abspath('../..')
sys.path.insert(0,'pkg_before'); import vb1_decoder as D
COMMON={-1:"Name",-2:"Index",-3:"hWnd",-4:"BackColor",-5:"ForeColor",-6:"Left",-7:"Top",-8:"Width",-9:"Height",-10:"Enabled",-11:"Visible",-12:"MousePointer",-13:"Caption",-14:"FontName",-15:"FontBold",-16:"FontItalic",-17:"FontStrikethru",-18:"FontUnderline",-19:"FontSize",-20:"TabIndex",-21:"Parent",-22:"DragMode",-23:"DragIcon",-25:"TabStop",-26:"Tag",-29:"BorderStyle?"}
FILES=sys.argv[1:]
def strings_in(d): return {m.start():m.group().decode('latin1') for m in re.finditer(rb"[\x20-\x7e]{2,}",d)}
def parse_pprops(d,pp,strings):
 if not (0<pp<len(d)-4): return None
 out=[]
 for k in range(220):
  if pp+2*k+2>len(d): return None
  v=struct.unpack_from("<H",d,pp+2*k)[0]
  if v==0: return out if len(out)>=4 else None
  if v>=0xFF00:
   code=v-0x10000
   if code<-80: return None
   out.append((k,COMMON.get(code,"common%d"%code),code,None))
  elif v+16<=len(d):
   np=struct.unpack_from("<H",d,v)[0]; name=strings.get(np)
   if not name or not re.fullmatch(r"\(?[A-Za-z][\w ]*\)?",name): return None
   out.append((k,name,None,v))
  else: return None
 return None
for rel in FILES:
 path=os.path.join(ROOT,rel)
 if not os.path.isfile(path): print('missing',rel); continue
 data=open(path,'rb').read()
 try:
  ne=D.NEFile(data); d=ne.segment_bytes(ne.segments[ne.autodata-1])
 except Exception as e: print(rel,'NE fail',e); continue
 strings=strings_in(d); best={}
 for off in range(0,len(d)-10,2):
  defname_ptr,class_ptr,parent_ptr,pp,pe=struct.unpack_from("<5H",d,off)
  cls=strings.get(class_ptr)
  if not cls or not re.fullmatch(r"[A-Za-z][\w]*",cls): continue
  if defname_ptr and defname_ptr not in strings: continue
  if parent_ptr and parent_ptr not in strings: continue
  props=parse_pprops(d,pp,strings)
  if not props: continue
  if cls not in best or len(props)>len(best[cls][1]): best[cls]=(strings.get(defname_ptr),props,off)
 print(f"\n== {rel} autodata_len={len(d)}")
 for cls in sorted(best):
  defname,props,off=best[cls]
  print(f"-- {cls} defname={defname!r} nprops={len(props)} model_off={off}")
  for pid,name,code,ptr in props:
   if code is not None: print(f"   {pid:3d} {name:24s} common {code}")
   else:
    typ,f2,off_,default=struct.unpack_from("<HHHi",d[ptr+2:ptr+12])
    print(f"   {pid:3d} {name:24s} custom type={typ} f2={f2} default={default} (0x{default&0xffffffff:08x})")
