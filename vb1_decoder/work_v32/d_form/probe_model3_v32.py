import sys,re,struct
sys.path.insert(0,'pkg_before'); import vb1_decoder as D
COMMON={-1:"Name",-2:"Index",-3:"hWnd",-4:"BackColor",-5:"ForeColor",-6:"Left",-7:"Top",-8:"Width",-9:"Height",-10:"Enabled",-11:"Visible",-12:"MousePointer",-13:"Caption",-14:"FontName",-15:"FontBold",-16:"FontItalic",-17:"FontStrikethru",-18:"FontUnderline",-19:"FontSize",-20:"TabIndex",-21:"Parent",-22:"DragMode",-23:"DragIcon",-25:"TabStop",-26:"Tag",-29:"BorderStyle?"}
def dump(rel,pp,label):
 data=open(rel,'rb').read(); ne=D.NEFile(data); d=ne.segment_bytes(ne.segments[ne.autodata-1])
 strings={m.start():m.group().decode('latin1') for m in re.finditer(rb"[\x20-\x7e]{2,}",d)}
 print(f"\n== {label} {rel} pprops@{pp}")
 for k in range(120):
  v=struct.unpack_from('<H',d,pp+2*k)[0]
  if v==0: print('  END nprops',k); break
  if v>=0xFF00:
   code=v-0x10000; print(f"  {k:3d} {COMMON.get(code,'common%d'%code):24s} common {code}")
  else:
   np=struct.unpack_from('<H',d,v)[0]; name=strings.get(np,'') if np else ''
   typ,f2,off_,default=struct.unpack_from('<HHHi',d[v+2:v+12])
   print(f"  {k:3d} {name:24s} custom type={typ} default={default} (0x{default&0xffffffff:08x}) ptr={v}")
dump('../../work_v16/blind_vb2/samples/ZIPIT21_ZIP/extracted/MHEN200.VBX',0x1f2a,'MhFileList')
for pp in (0x5f2,0x666,0x6e0):
 dump('../../work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/CSPICTUR.VBX',pp,'csPicture')
