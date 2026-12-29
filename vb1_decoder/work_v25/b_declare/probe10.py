import importlib.util, os, collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
def seg_data(ne,handler,ver):
    out=[]
    for seg in ne.segments:
        if seg['index']<4 or (seg['flags']&0x100): continue
        code=ne.segment_bytes(seg); insns,_=D._vb23_decode_segment(code,handler,ver)
        out.append({'seg':seg,'code':code,'insns':insns,'procs':D._vb23_split_procs(insns,len(code))})
    return out
exe=os.path.join(ROOT,'work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE')
ne=D.NEFile(open(exe,'rb').read()); ver=3
handler,_,_=D._load_runtime(os.path.join(ROOT,'work_v6/runtime/VBRUN300.DLL'),ver)
sd=seg_data(ne,handler,ver)
counts={d['seg']['index']:len(d['procs']) for d in sd}
info=D._vb23_parse_seg3(ne,ver,counts)
imap=D._vb23_id2_indirect_map(ne,info,sd,D.VB23_INDIRECT_CALL_TOKEN[ver])
forms,proj,blob,skip=D._vb23_parse_forms(ne,ver)
pool=D._vb23_parse_declare_pool(blob)
sym={90+r['off']-pool['pool_start']:r['name'] for r in pool['records']}
ext=info['ext_records']; names={o:sym.get(w[23]) for o,w in ext.items()}
print('imap',len(imap),[(k,names.get(v)) for k,v in list(imap.items())[:20]])
targets={'GetPrivateProfileString','WritePrivateProfileString','sndPlaySound','CreatePen','MoveTo','mciSendString','GetOpenFileName','GlobalAlloc','Lstrcpy','WinHelp'}
shown=collections.Counter()
for d in sd:
    insns=d['insns']; seg=d['seg']['index']
    for i,ins in enumerate(insns):
        tgt=None
        if ins['token'] in D.VB23_DIRECT_CALL_TOKENS[ver] and len(ins['operands'])>=2: tgt=ins['operands'][1]
        elif ins['token']==D.VB23_INDIRECT_CALL_TOKEN[ver] and len(ins['operands'])>=2: tgt=imap.get((seg,ins['operands'][1]))
        nm=names.get(tgt)
        if nm in targets and shown[nm]<1:
            shown[nm]+=1
            print(f"\n=== {nm} seg{seg} @{ins['off']} nargs={ins['operands'][0]}")
            for j in range(max(0,i-30),min(len(insns),i+3)):
                x=insns[j]; print(j-i,x['off'],hex(x['token']),x['mnemonic'],x['operands'],x.get('string'))
print(shown)
