import importlib.util, os, collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
exe=os.path.join(ROOT,'work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE')
ne=D.NEFile(open(exe,'rb').read())
handler,_,_=D._load_runtime(os.path.join(ROOT,'work_v6/runtime/VBRUN300.DLL'),3)
shown=0
for seg in ne.segments:
    if seg['index']<4 or (seg['flags']&0x100): continue
    insns,_=D._vb23_decode_segment(ne.segment_bytes(seg),handler,3)
    for i,ins in enumerate(insns):
        if ins['token']==0x62a7 and ins['operands'][:2]==[9,80] and shown<2:
            shown+=1
            print(f"\n=== BitBlt? seg{seg['index']} @{ins['off']}")
            for j in range(max(0,i-45),min(len(insns),i+5)):
                x=insns[j]; print(j-i,x['off'],hex(x['token']),x['mnemonic'],x['operands'],x.get('string'))
        if ins['token']==0x62a7 and ins['operands'][0]==6 and shown>=2 and shown<4:
            # GPPS 6 args maybe
            pass
print('shown',shown)
