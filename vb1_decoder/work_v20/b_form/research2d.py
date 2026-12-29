#!/usr/bin/env python3
import os,sys,struct
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));sys.path.insert(0,ROOT)
import vb1_decoder as D
def cstr(d,off):
    if not (0<=off<len(d)): return None
    end=d.find(b'\x00',off); 
    if end<0: end=len(d)
    return d[off:end].decode('latin1')
COMMON={-1:'Name',-2:'Index',-10:'Enabled',-11:'Visible',-13:'Caption',-14:'FontName',-20:'TabIndex'}
CASES=[('work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT1.VBX',0xc88,'MhSpread'),('work_v16/blind_vb2/samples/TYPEFAC2_ZIP/extracted/MHAD200.VBX',0x1330,'MhSpread'),('work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT2.VBX',0x115a,'MhFileList'),('work_v16/blind_vb2/samples/ZIPIT21_ZIP/extracted/MHEN200.VBX',0x1f2a,'MhFileList'),('work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT3.VBX',0x858,'MHChart'),('work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/CSPICTUR.VBX',0x5f2,'csPicture'),('work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/CSPICT.VBX',None,'CSPict'),('work_v16/blind_vb3/samples/STICKY13_ZIP/extracted/MSLOT1.VBX',None,'VBMailslots')]
for rel,pp,cls in CASES:
    p=os.path.join(ROOT,rel);data=open(p,'rb').read();ne=D.NEFile(data);d=ne.segment_bytes(ne.segments[ne.autodata-1])
    print('='*60,rel,cls,'autodata len',len(d))
    if pp is None:
        # find MODEL via class ptr
        from research_vbx_model import strings_in
        sys.path.insert(0,os.path.join(ROOT,'work_v19'))
        strings=strings_in(d);offs=[o for o,s in strings.items() if s==cls]
        for o in offs:
            ptrs=[i for i in range(0,len(d)-1,2) if struct.unpack_from('<H',d,i)[0]==o]
            print(' class@',o,'ptrs',ptrs)
            for i in ptrs:
                print('  ctx',[hex(struct.unpack_from('<H',d,j)[0]) for j in range(max(0,i-8),min(len(d)-1,i+16),2)])
        continue
    for k in range(140):
        v=struct.unpack_from('<H',d,pp+2*k)[0]
        if v==0: print(k,'END');break
        if v>=0xFF00: print(k,hex(v),'common',v-0x10000,COMMON.get(v-0x10000,''))
        else:
            np=struct.unpack_from('<H',d,v)[0] if v+2<=len(d) else None
            print(k,hex(v),'nameptr',hex(np) if np is not None else None,repr(cstr(d,np)) if np is not None else None)
