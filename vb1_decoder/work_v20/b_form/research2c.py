#!/usr/bin/env python3
import os,sys,struct,re
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));sys.path.insert(0,ROOT);sys.path.insert(0,os.path.join(ROOT,'work_v19'));sys.path.insert(0,os.path.dirname(__file__))
import vb1_decoder as D
from research_vbx_model import find_models,strings_in
from research2b import find_models_relaxed,cstr,parse_pprops_relaxed
FILES=['work_v3/orig/field100.dll','work_v16/blind_vb1/samples/win3_lotowin/extracted/QPRO.DLL','work_v16/blind_vb1/samples/WNRG11_ZIP/extracted/STATUS.DLL','work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT1.VBX','work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT2.VBX','work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT3.VBX','work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/CSPICTUR.VBX','work_v16/blind_vb2/samples/TYPEFAC2_ZIP/extracted/MHAD200.VBX','work_v16/blind_vb2/samples/ZIPIT21_ZIP/extracted/MHEN200.VBX','work_v16/blind_vb2/samples/VES10_ZIP/extracted/SS3D3.VBX','work_v16/blind_vb2/samples/VES10_ZIP/extracted/VBASCROL.VBX','work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/CSPICT.VBX','work_v16/blind_vb3/samples/STICKY13_ZIP/extracted/MSLOT1.VBX']
for rel in FILES:
    p=os.path.join(ROOT,rel);data=open(p,'rb').read()
    print('='*70,rel,len(data))
    try: ne=D.NEFile(data,os.path.basename(p))
    except Exception as e: print(' NE fail',e);continue
    print(' autodata',ne.autodata,'segs',[(s['index'],s['length']) for s in ne.segments])
    print(' old models',[(m['class'],len(m['props'])) for m in find_models(p)])
    print(' relaxed models',[(m['class'],len(m['props'])) for m in find_models_relaxed(p)])
    for m in find_models_relaxed(p):
        ev={n:i for i,n in m['props'] if n in ('Enabled','Visible','Caption','FontName','TabIndex')}
        print('  ',m['class'],ev,[n for _,n in m['props']])
    # manual: find class string ptrs in autodata, dump context words
    if 1<=ne.autodata<=len(ne.segments):
        d=ne.segment_bytes(ne.segments[ne.autodata-1]);strings=strings_in(d)
        for cls in ('ClfFld100','CurTimeCtl','StatusBar','MhSpread','MHChart','MhFileList','csPicture','SSMenu','VBAScroll','CSPict','VBMailslots','TxtWnd'):
            offs=[o for o,s in strings.items() if s==cls]
            for o in offs:
                ptrs=[i for i in range(0,len(d)-1,2) if struct.unpack_from('<H',d,i)[0]==o]
                print(f'  string {cls}@{o} ptrs={ptrs}')
                for i in ptrs:
                    words=[struct.unpack_from('<H',d,j)[0] for j in range(max(0,i-12),min(len(d)-1,i+24),2)]
                    print('   ctx words',[hex(w) for w in words])
                    print('   ctx strs',[strings.get(w) or cstr(d,w) for w in words])
                    # try pprops at i+6 (parent at i+2, pprops i+4?) MODEL: defname(i-2) class(i) parent(i+2) pprops(i+4) pevents(i+6)
                    for delta in (4,6,8):
                        if i+delta+2<=len(d):
                            pp=struct.unpack_from('<H',d,i+delta)[0]
                            props=parse_pprops_relaxed(d,pp)
                            print(f'    pprops@{i+delta}={hex(pp)} ->',props[:8] if props else None,'len',len(props) if props else None)
                            if props:
                                print('     EV',{n:k for k,n in props if n in ('Enabled','Visible','Caption','FontName','TabIndex')},[n for _,n in props])
