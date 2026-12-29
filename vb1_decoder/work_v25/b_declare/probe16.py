import importlib.util, os, collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
# FS.EXE VB2
import json
rows=json.load(open(os.path.join(os.path.dirname(__file__),'calls_census.json')))
print([r['name'] for r in rows if r['ver']==2][:10])
exe=os.path.join(ROOT,'work_v6/samples/vb2/four-seasons/FS.EXE')
ne=D.NEFile(open(exe,'rb').read()); ver=2
handler,_,_=D._load_runtime(os.path.join(ROOT,'work_v6/runtime/VBRUN200.DLL'),ver)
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
sym={90+r['off']-pool['pool_start']:r['name'] for r in pool['records']} if pool else {}
ext=info['ext_records']; names={o:sym.get(w[23]) for o,w in ext.items()}
print(names)
shown=0
for d in sd:
    insns=d['insns']
    for i,ins in enumerate(insns):
        tgt=None
        if ins['token'] in D.VB23_DIRECT_CALL_TOKENS[ver] and len(ins['operands'])>=2: tgt=ins['operands'][1]
        elif ins['token']==D.VB23_INDIRECT_CALL_TOKEN[ver] and len(ins['operands'])>=2: tgt=imap.get((d['seg']['index'],ins['operands'][1]))
        nm=names.get(tgt)
        if nm in ('GetPrivateProfileString','BitBlt') and shown<3:
            shown+=1; print(f"\n=== {nm} seg{d['seg']['index']} @{ins['off']} nargs={ins['operands'][0]}")
            for j in range(max(0,i-30),min(len(insns),i+4)):
                x=insns[j]; print(j-i,x['off'],hex(x['token']),x['mnemonic'],x['operands'],x.get('string'))
