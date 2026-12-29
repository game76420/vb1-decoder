import importlib.util, struct, os, re
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../..")
path=os.path.join(ROOT,"work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE")
ne=D.NEFile(open(path,'rb').read())
for r in ne.resources:
    if r['type']=='RCDATA' and r['id'] in (1,2):
        b=ne.resource_bytes(r)
        print('RCDATA',r['id'],'len',len(b))
        for m in re.finditer(rb'[ -~]{4,}',b):
            print(' ',m.start(),m.group()[:60])
