import importlib.util, os, collections, sys
sys.path.insert(0,os.path.dirname(__file__))
from argtype import track_proc, WIDTH
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
def analyze_calls(exe,ver):
    ne=D.NEFile(open(exe,'rb').read())
    rt=os.path.join(ROOT,'work_v6/runtime/VBRUN300.DLL' if ver==3 else 'work_v6/runtime/VBRUN200.DLL')
    handler,_,_=D._load_runtime(rt,ver)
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
    calls=[]
    for d in sd:
        for p in d['procs']:
            for c in track_proc(p['insns'],set(ext),D.VB23_DIRECT_CALL_TOKENS[ver],
                                D.VB23_INDIRECT_CALL_TOKEN[ver],imap,d['seg']['index']):
                c['name']=names.get(c['desc']); calls.append(c)
    return calls,names,ext
if __name__=='__main__':
    exe=os.path.join(ROOT,'work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE')
    calls,names,ext=analyze_calls(exe,3)
    by=collections.defaultdict(list)
    for c in calls: by[c['name']].append(c)
    for nm in sorted(by):
        sigs=collections.Counter(tuple(c['args']) for c in by[nm])
        frames=collections.Counter(c['frame'] for c in by[nm])
        print(nm,len(by[nm]),'frames',dict(frames),'sigs',sigs.most_common(3),
              'fixups',collections.Counter(tuple(c['fixups']) for c in by[nm]).most_common(2))
