import importlib.util, struct
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
for exe,ver in [("work_v6/samples/vb2/ball-climber/BALLCLIM.EXE",2),("work_v6/samples/vb2/four-seasons/FS.EXE",2)]:
    ne=D.NEFile(open(exe,'rb').read()); seg3=ne.segment_bytes(ne.segments[2])
    forms,project,blob,skipped=D._vb23_parse_forms(ne,ver)
    print('\n====',exe,'seg3',len(seg3),'blob',len(blob))
    for base_name,base in [('seg3',seg3),('blob',blob)]:
        for off in ([120,200,250,280] if 'BALL' in exe else [20,60,200,250]):
            if off+64<=len(base):
                print(base_name,off,[struct.unpack_from('<h',base,off+i*2)[0] for i in range(16)])
