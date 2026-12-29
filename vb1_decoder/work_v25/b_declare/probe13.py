import importlib.util, os, collections, sys
sys.path.insert(0,os.path.dirname(__file__))
from probe12 import analyze_calls
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
exe=os.path.join(ROOT,'work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE')
ne=D.NEFile(open(exe,'rb').read()); ver=3
handler,_,_=D._load_runtime(os.path.join(ROOT,'work_v6/runtime/VBRUN300.DLL'),ver)
sd=[]
for seg in ne.segments:
    if seg['index']<4 or (seg['flags']&0x100): continue
    code=ne.segment_bytes(seg); insns,_=D._vb23_decode_segment(code,handler,ver)
    sd.append({'seg':seg,'code':code,'insns':insns,'procs':D._vb23_split_procs(insns,len(code))})
counts={d['seg']['index']:len(d['procs']) for d in sd}
info=D._vb23_parse_seg3(ne,ver,counts)
imap=D._vb23_id2_indirect_map(ne,info,sd,D.VB23_INDIRECT_CALL_TOKEN[ver])
forms,proj,blob,skip=D._vb23_parse_forms(ne,ver)
pool=D._vb23_parse_declare_pool(blob)
sym={90+r['off']-pool['pool_start']:r['name'] for r in pool['records']}
ext=info['ext_records']; names={o:sym.get(w[23]) for o,w in ext.items()}
shown=0
for d in sd:
    insns=d['insns']
    for i,ins in enumerate(insns):
        if ins['token']==D.VB23_INDIRECT_CALL_TOKEN[ver] and len(ins['operands'])>=2:
            nm=names.get(imap.get((d['seg']['index'],ins['operands'][1])))
            if nm=='GetPrivateProfileString' and shown<3:
                # only if inline strings >=2 in window
                win=insns[max(0,i-35):i]
                if sum(1 for x in win if x.get('string'))<2: continue
                shown+=1
                print(f"\n=== GPPS seg{d['seg']['index']} @{ins['off']}")
                for j in range(max(0,i-35),min(len(insns),i+3)):
                    x=insns[j]; print(j-i,x['off'],hex(x['token']),x['mnemonic'],x['operands'],x.get('string'))
