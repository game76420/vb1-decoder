import importlib.util, os, struct
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
exe=os.path.join(ROOT,'work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE')
ne=D.NEFile(open(exe,'rb').read())
forms,proj,blob,skip=D._vb23_parse_forms(ne,3)
# templates
for o in range(len(blob)-8):
    md,size,c,d=struct.unpack_from('<4H',blob,o)
    if md in (72,6328,8776,9864) and c==0 and d==30:
        img=blob[o+8:o+8+size]
        print(f'md={md} @{o} size={size}')
        for p in range(0,size,16):
            print(p,img[p:p+16].hex(' '))
