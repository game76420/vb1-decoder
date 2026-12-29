import importlib.util, os, struct, collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
def load(exe,ver):
    ne=D.NEFile(open(exe,'rb').read())
    rt=os.path.join(ROOT,'work_v6/runtime/VBRUN300.DLL' if ver==3 else 'work_v6/runtime/VBRUN200.DLL')
    handlers,info,warn=D._load_runtime(rt,ver)
    forms,proj,blob,skip=D._vb23_parse_forms(ne,ver)
    pool=D._vb23_parse_declare_pool(blob)
    seg3=ne.segment_bytes(ne.segments[2])
    proc,ext=D._vb23_scan_seg3_records(seg3,ver)
    sym={90+r['off']-pool['pool_start']:r['name'] for r in pool['records']} if pool else {}
    name_by_desc={off:sym.get(w[23]) for off,w in ext.items()}
    return ne,handlers,ext,name_by_desc
exe=os.path.join(ROOT,'work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE')
ne,handler,ext,names=load(exe,3)
print('ext names',names)
targets={'BitBlt','GetPrivateProfileString','sndPlaySound','MoveTo','CreatePen','GetVersion','WritePrivateProfileString'}
shown=collections.Counter()
for seg in ne.segments:
    if seg['index']<4 or (seg['flags']&0x100): continue
    code=ne.segment_bytes(seg)
    insns,desync=D._vb23_decode_segment(code,handler,3)
    for i,ins in enumerate(insns):
        if ins['token'] in D.VB23_DIRECT_CALL_TOKENS[3] and len(ins['operands'])>=2:
            nm=names.get(ins['operands'][1])
            if nm in targets and shown[nm]<2:
                shown[nm]+=1
                print(f"\n=== {nm} seg{seg['index']} @{ins['off']} nargs={ins['operands'][0]} desc={ins['operands'][1]}")
                for j in range(max(0,i-40),min(len(insns),i+4)):
                    x=insns[j]
                    print(j-i,x['off'],hex(x['token']),x['mnemonic'],x['operands'])
print(shown)
print('direct toks',D.VB23_DIRECT_CALL_TOKENS)
c=collections.Counter()
for seg in ne.segments:
    if seg['index']<4 or (seg['flags']&0x100): continue
    insns,_=D._vb23_decode_segment(ne.segment_bytes(seg),handler,3)
    for ins in insns:
        if ins['mnemonic'] and ('CALL' in ins['mnemonic'] or 'DECL' in ins['mnemonic']):
            c[(hex(ins['token']),ins['mnemonic'],tuple(ins['operands'][:2]))]+=1
for k,v in c.most_common(40): print(k,v)
