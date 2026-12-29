import importlib.util, struct, collections
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
def templates(blob):
    out=[]
    for o in range(len(blob)-8):
        md,size,c,d=struct.unpack_from('<4H',blob,o)
        if size and size%2==0 and 20<=size<=16384 and c==0 and d==30 and o+8+size<=len(blob):
            out.append((o,md,size,blob[o+8:o+8+size]))
    return out
for exe,ver,mds in [("work_v6/samples/vb2/ball-climber/BALLCLIM.EXE",2,[200]),
                    ("work_v6/samples/vb2/four-seasons/FS.EXE",2,[136,2568,4608,5064])]:
    ne=D.NEFile(open(exe,'rb').read())
    forms,project,blob,skipped=D._vb23_parse_forms(ne,ver)
    print('\n====',exe,'blob',len(blob))
    for o,md,size,img in templates(blob):
        print('template at',o,'md',md,'size',size)
        if md in mds:
            words=[struct.unpack_from('<H',img,i)[0] for i in range(0,min(size,320),2)]
            for i in range(0,len(words),16):
                print(' ',i*2,words[i:i+16])
