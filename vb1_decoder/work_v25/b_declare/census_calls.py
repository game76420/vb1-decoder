import importlib.util, os, collections, sys, json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from argtype2 import track_proc, solve_widths
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
sys.path.insert(0,os.path.join(ROOT,'work_v22')); sys.path.insert(0,os.path.join(ROOT,'work_v19','b')); sys.path.insert(0,os.path.join(ROOT,'work_v21'))
from collect147 import plan147
import collect as C
DEC=None
def load(p):
    s=importlib.util.spec_from_file_location('dec',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(p):
    global DEC; DEC=load(p)
def one(item):
    name,rel,ver,grp=item
    if ver not in (2,3): return None
    exe=os.path.join(ROOT,rel); D=DEC
    try:
        ne=D.NEFile(open(exe,'rb').read())
        handler,_,_=D._load_runtime(os.path.join(ROOT,C.RT[ver]),ver)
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
        sym={}; dllsym={}
        if pool:
            for r in pool['records']:
                s=90+r['off']-pool['pool_start']; sym[s]=r['name']
                if r['is_dll']: dllsym[s]=r['name']
        ext=info['ext_records']
        names={o:sym.get(w[23]) for o,w in ext.items()}
        dlls={o:dllsym.get(w[20]) for o,w in ext.items()}
        calls=[]
        for d in sd:
            for p in d['procs']:
                for c in track_proc(p['insns'],set(ext),D.VB23_DIRECT_CALL_TOKENS[ver],
                                    D.VB23_INDIRECT_CALL_TOKEN[ver],imap,d['seg']['index']):
                    c['name']=names.get(c['desc']); c['dll']=dlls.get(c['desc'])
                    c['sample']=name; c['ver']=ver
                    calls.append(c)
        # ext 清單（含 w12/w10/w20/w23）供 Alias/w12 分析
        extlist=[dict(desc=o,name=names.get(o),dll=dlls.get(o),w10=w[10],w12=w[12],
                      w20=w[20],w23=w[23],w6=w[6],w2=w[2]) for o,w in ext.items()]
        return dict(name=name,ver=ver,calls=calls,ext=extlist,
                    pool=[dict(name=r['name'],is_dll=r['is_dll'],off=r['off']) for r in pool['records']] if pool else [],
                    pool_start=pool['pool_start'] if pool else None)
    except Exception as e:
        import traceback; return dict(name=name,ver=ver,error=repr(e),tb=traceback.format_exc()[-500:])
if __name__=='__main__':
    from multiprocessing import Pool
    items=[x for x in plan147() if x[2] in (2,3)]
    print('items',len(items),flush=True)
    with Pool(4,initializer=init,initargs=(os.path.join(os.path.dirname(os.path.abspath(__file__)),'vb1_decoder.py'),)) as p:
        rows=[r for r in p.imap_unordered(one,items) if r]
    json.dump(rows,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'calls_census.json'),'w'),ensure_ascii=False)
    print('rows',len(rows),'errors',[r['name'] for r in rows if 'error' in r])
    print('calls',sum(len(r.get('calls') or []) for r in rows))
