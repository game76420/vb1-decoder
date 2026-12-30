#!/usr/bin/env python3
# v32 D 放寬 MODEL finder: 允許空白/含空白 prop 名、奇數偏移
import os,re,struct,sys
ROOT=os.path.abspath('../..'); sys.path.insert(0,'pkg_before'); import vb1_decoder as D
COMMON={-1:"Name",-2:"Index",-3:"hWnd",-4:"BackColor",-5:"ForeColor",-6:"Left",-7:"Top",-8:"Width",-9:"Height",-10:"Enabled",-11:"Visible",-12:"MousePointer",-13:"Caption",-14:"FontName",-15:"FontBold",-16:"FontItalic",-17:"FontStrikethru",-18:"FontUnderline",-19:"FontSize",-20:"TabIndex",-21:"Parent",-22:"DragMode",-23:"DragIcon",-25:"TabStop",-26:"Tag",-29:"BorderStyle?"}
def strings_in(d): return {m.start():m.group().decode('latin1') for m in re.finditer(rb"[\x20-\x7e]{2,}",d)}
def parse_pprops(d,pp,strings):
 if not (0<pp<len(d)-4): return None
 out=[]
 for k in range(220):
  if pp+2*k+2>len(d): return None
  v=struct.unpack_from("<H",d,pp+2*k)[0]
  if v==0: return out if len(out)>=8 else None
  if v>=0xFF00:
   code=v-0x10000
   if code<-80: return None
   out.append((k,COMMON.get(code,"common%d"%code),code,None))
  elif v+16<=len(d):
   np=struct.unpack_from("<H",d,v)[0]
   if np==0: out.append((k,'',None,v)); continue
   name=strings.get(np)
   if name is None or len(name)>40: return None
   out.append((k,name,None,v))
  else: return None
 return None
for rel in sys.argv[1:]:
 path=os.path.join(ROOT,rel); data=open(path,'rb').read(); ne=D.NEFile(data)
 d=ne.segment_bytes(ne.segments[ne.autodata-1]); strings=strings_in(d); best={}
 for off in range(0,len(d)-10):
  defname_ptr,class_ptr,parent_ptr,pp,pe=struct.unpack_from("<5H",d,off)
  cls=strings.get(class_ptr)
  if not cls or not re.fullmatch(r"[A-Za-z][\w]*",cls): continue
  props=parse_pprops(d,pp,strings)
  if not props: continue
  # 合理性: 至少含 Name/Left 等 common 或長表
  commons=sum(1 for _,_,c,_ in props if c is not None)
  score=(len(props),commons)
  if cls not in best or score>best[cls][0]: best[cls]=(score,strings.get(defname_ptr),props,off)
 print(f"\n== {rel}")
 for cls in sorted(best):
  score,defname,props,off=best[cls]
  print(f"-- {cls} defname={defname!r} nprops={len(props)} model_off={off}")
  for pid,name,code,ptr in props:
   if code is not None: print(f"   {pid:3d} {name:24s} common {code}")
   else:
    typ,f2,off_,default=struct.unpack_from("<HHHi",d[ptr+2:ptr+12])
    print(f"   {pid:3d} {name:24s} custom type={typ} default={default} (0x{default&0xffffffff:08x})")
