import os,sys
ROOT=os.path.abspath('../..'); sys.path.insert(0,'pkg_before')
import vb1_decoder as dec
files=["work_v15/blind/samples/QDLR207_ZIP/extracted/GSV.VBX",
"work_v15/blind/samples/QDLR207_ZIP/extracted/GS.VBX",
"work_v15/blind/samples/QDLR207_ZIP/extracted/CSFORM.VBX",
"work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/CSPICT.VBX",
"work_v16/blind_vb2/samples/TYPEFAC2_ZIP/extracted/MHAD200.VBX",
"work_v16/blind_vb2/samples/VES10_ZIP/extracted/VBASCROL.VBX",
"work_v16/blind_vb2/samples/VES10_ZIP/extracted/MHGCAL.VBX",
"work_v16/blind_vb3/samples/PSW30_ZIP/extracted/VBMSG.VBX",
"work_v16/blind_vb3/samples/FMONS342_ZIP/extracted/MSGBLAST.VBX",
"work_v6/samples/vb3/wintriv/GRAPH.VBX"]
for rel in files:
    path=os.path.join(ROOT,rel)
    if not os.path.exists(path):
        print(rel,'MISSING'); continue
    res=dec.analyze_vbx_bytes(open(path,'rb').read(),os.path.basename(path))
    print('\n==',rel,'models',len(res['models']))
    for m in res['models']:
        print('--',m.get('control_name'),m.get('class_name'),'nprops',len(m['props']))
        for p in m['props']:
            print('   ',p)
