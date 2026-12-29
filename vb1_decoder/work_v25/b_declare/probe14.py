import importlib.util, os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
exe=os.path.join(ROOT,'work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE')
ne=D.NEFile(open(exe,'rb').read())
handler,_,_=D._load_runtime(os.path.join(ROOT,'work_v6/runtime/VBRUN300.DLL'),3)
seg=[s for s in ne.segments if s['index']==11][0]
insns,_=D._vb23_decode_segment(ne.segment_bytes(seg),handler,3)
for i,x in enumerate(insns):
    if x['mnemonic'] and 'VARIANT' in x['mnemonic'] and x['operands']==[22]:
        print(i,x['off'],x['mnemonic'],x['operands'],'prev',[(y['mnemonic'],y['operands'],y.get('string')) for y in insns[max(0,i-4):i]])
    if x.get('string') and ('.ini' in x['string'].lower() or 'spades' in x['string'].lower()):
        print('STR',x['off'],x['string'],[(y['mnemonic'],y['operands']) for y in insns[i:i+4]])
print('--- window 1000-1180')
for x in insns:
    if 1000<=x['off']<=1180: print(x['off'],hex(x['token']),x['mnemonic'],x['operands'],x.get('string'))
print('--- ini strings seg11')
for x in insns:
    if x.get('string') and 'ini' in x['string'].lower(): print(x)
