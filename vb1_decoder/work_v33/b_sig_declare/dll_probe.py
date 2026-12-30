import struct, subprocess, os, sys, json
def parse_ne(path):
 data=open(path,'rb').read(); ne=struct.unpack_from('<H',data,0x3C)[0]
 assert data[ne:ne+2]==b'NE'
 cseg,=struct.unpack_from('<H',data,ne+0x1C)
 seg_off,res_off,resname_off,modref_off,impname_off=struct.unpack_from('<HHHHH',data,ne+0x22)
 align=data[ne+0x32]
 segs=[]
 for i in range(cseg):
  sector,length,flags,minalloc=struct.unpack_from('<HHHH',data,ne+seg_off+i*8)
  segs.append(dict(index=i+1,file_off=sector<<align,length=length,flags=flags))
 entry_off,entry_len=struct.unpack_from('<HH',data,ne+4)
 # entry table
 entries={}; ordinal=1; p=ne+entry_off; end=p+entry_len
 while p<end:
  count=data[p]; ind=data[p+1]; p+=2
  if count==0: break
  if ind==0:
   ordinal+=count
  elif ind==0xFF:
   for _ in range(count):
    flag=data[p]; seg=data[p+3]; off,=struct.unpack_from('<H',data,p+4); p+=6
    entries[ordinal]=(seg,off,flag); ordinal+=1
  else:
   for _ in range(count):
    flag=data[p]; off,=struct.unpack_from('<H',data,p+1); p+=3
    entries[ordinal]=(ind,off,flag); ordinal+=1
 def names_at(off):
  out={}; p=off
  while p<len(data) and data[p]:
   ln=data[p]; name=data[p+1:p+1+ln].decode('latin1'); ord_,=struct.unpack_from('<H',data,p+1+ln)
   out[name]=ord_; p+=1+ln+2
  return out
 resident=names_at(ne+resname_off)
 nonres_off,=struct.unpack_from('<I',data,ne+0x2C)
 nonres=names_at(nonres_off) if nonres_off else {}
 imports=[]
 cmod,=struct.unpack_from('<H',data,ne+0x1E)
 for i in range(cmod):
  no,=struct.unpack_from('<H',data,ne+modref_off+i*2)
  p=ne+impname_off+no; ln=data[p]; imports.append(data[p+1:p+1+ln].decode('latin1'))
 return data,segs,entries,resident,nonres,imports

def disasm(path,func,nbytes=400):
 data,segs,entries,res,nonres,imports=parse_ne(path)
 names={**res,**nonres}
 # case-insensitive
 hit=[k for k in names if k.lower()==func.lower()]
 print(f"\n== {path} imports={imports} exports={len(names)}")
 if not hit: print(' not found; sample',list(names)[:20]); return
 name=hit[0]; ord_=names[name]; seg,off,flag=entries.get(ord_,(None,None,None))
 print(f" {name} ord={ord_} seg={seg} off={off:#x} flag={flag:#x}" if seg else f" {name} ord={ord_} no entry")
 if not seg: return
 s=segs[seg-1]; blob=data[s['file_off']:s['file_off']+s['length']]
 tmp='/tmp/dllseg.bin'; open(tmp,'wb').write(blob)
 out=subprocess.run(['objdump','-D','-b','binary','-m','i8086',f'--start-address={off}',f'--stop-address={off+nbytes}',tmp],capture_output=True,text=True).stdout
 print('\n'.join(out.splitlines()[7:]))
 return names,entries,segs

if __name__=='__main__':
 targets=[
  ('work_v13/blind/samples/BENV232_ZIP/extracted/PRINTENV.DLL','PrinterDialog'),
  ('work_v13/blind/samples/BENV232_ZIP/extracted/PRINTENV.DLL','GetSetPrinter'),
  ('work_v15/blind/samples/QDLR207_ZIP/extracted/QPRO200.DLL','EnumWins'),
  ('work_v15/blind/samples/QDLR207_ZIP/extracted/QPRO200.DLL','SortT'),
  ('work_v15/blind/samples/QDLR207_ZIP/extracted/QPRO200.DLL','SortT2'),
  ('work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/QPRO200.DLL','Find'),
  ('work_v16/blind_vb2/samples/WMM131_ZIP/extracted/JQWK.DLL','Jlongtoqwk'),
  ('work_v16/blind_vb2/samples/WMM131_ZIP/extracted/JQWK.DLL','JQWKToLong'),
  ('work_v16/blind_vb3/samples/NETCHESS_ZIP/extracted/CHESS.DLL','Test'),
  ('work_v16/blind_vb3/samples/NETCHESS_ZIP/extracted/CHESS.DLL','TestString'),
  ('work_v6/samples/vb2/neural-ned/NEDCALC.DLL','Stab_NED'),
  ('work_v6/samples/vb2/neural-ned/NEDCALC.DLL','Train_NED'),
 ]
 for p,f in targets: disasm(p,f,320)
