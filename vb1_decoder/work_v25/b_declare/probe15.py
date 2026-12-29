import importlib.util, os, sys
sys.path.insert(0,os.path.dirname(__file__))
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
for rel,ver in [('work_v6/samples/vb3/swatm/SWATM.EXE',3)]:
    exe=os.path.join(ROOT,rel); ne=D.NEFile(open(exe,'rb').read())
    handler,_,_=D._load_runtime(os.path.join(ROOT,'work_v6/runtime/VBRUN300.DLL'),ver)
    for seg in ne.segments:
        if seg['index']<4 or (seg['flags']&0x100): continue
        insns,_=D._vb23_decode_segment(ne.segment_bytes(seg),handler,ver)
        for i,x in enumerate(insns):
            if x.get('string') and '.INI' in x['string'].upper():
                print(f"seg{seg['index']} @{x['off']} {x['string']!r}")
                for y in insns[max(0,i-25):i+25]:
                    print(y['off'],hex(y['token']),y['mnemonic'],y['operands'],y.get('string'))
                raise SystemExit
