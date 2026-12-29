import importlib.util, os, sys, json, collections, struct, re
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
sys.path.insert(0,os.path.join(ROOT,'work_v21')); sys.path.insert(0,os.path.join(ROOT,'work_v19','b'))
from collect126 import plan126
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(os.path.abspath(__file__)),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
bad=json.load(open(os.path.join(ROOT,'work_v24/b_declare/ev_bad_samples.json')))
plan={n:(rel,ver) for n,rel,ver,g in plan126()}
streams=[]
for name in bad:
    print('sample',name,flush=True)
    if name not in plan: print('no plan',name); continue
    rel,ver=plan[name]; exe=os.path.join(ROOT,rel)
    ne=D.NEFile(open(exe,'rb').read())
    for res in ne.resources:
        if res['type']!='RCDATA' or res['length']==0: continue
        blob=ne.resource_bytes(res)
        if ver in (2,3):
            magic=b'\xff\xcc\x2b\x00' if ver==2 else b'\xff\xcc\x2c\x00'
            if blob[:4]!=magic: continue
            recs,anoms, *_ = D._fp_parse_vb23_record_list(blob)
            for rec in recs:
                if not rec['stream']: continue
                info=D._fp_parse_control_stream(rec['stream'])
                cls=info.get('class_name') or ''
                if cls.startswith('VBX:'):
                    streams.append(dict(sample=name,ver=ver,cls=cls,stream=rec['stream'].hex(),
                                        parse_ok=(info.get('appearance') or {}).get('parse_ok'),
                                        err=(info.get('appearance') or {}).get('parse_error')))
        else:
            if blob[:2]!=b'\x23\xcc': continue
            ln=blob[14] if len(blob)>14 else 0
            area_end=struct.unpack_from('<I',blob,5)[0]+9 if len(blob)>9 else len(blob)
            if not (0<area_end<=len(blob)): area_end=len(blob)
            caption,geometry=D._fp_parse_form_head(blob[15+ln:])
            records,end,complete=D._fp_vb1_seq_records(blob,area_end,geometry,15+ln)
            for rec in records:
                ctl=rec['ctl']; cls=ctl.get('class_name') or ''
                if not cls.startswith('VBX:'): continue
                # 重建 stream: payload 在 blob[off+...]，用 ctl appearance err 對照；
                # 直接從 record total 切 payload 再去 name
                i=rec['off']; j=i+1
                while blob[j] in (1,2,3,5): j+=1
                payload=blob[j+4:i+rec['total']]
                stream=None
                for cand in (1,3):
                    if cand<len(payload):
                        nl=payload[cand]
                        if 1<=nl<=40 and cand+1+nl<=len(payload):
                            nb=payload[cand+1:cand+1+nl]
                            if D._fp_printable(nb):
                                stream=payload[cand+1+nl:]; break
                if stream:
                    streams.append(dict(sample=name,ver=ver,cls=cls,stream=stream.hex(),
                                        parse_ok=(ctl.get('appearance') or {}).get('parse_ok'),
                                        err=(ctl.get('appearance') or {}).get('parse_error'),
                                        ctlname=ctl.get('name')))
print('vbx streams',len(streams),'unresolved',sum(1 for s in streams if not s['parse_ok']))
json.dump(streams,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'vbx_streams.json'),'w'))
# DFS type search
CANDS=['u8','bool','u16','i16','i32','color','str','font','pic','geom8']
def plausible(cls,pid,typ,val):
    if typ=='bool': return val in (0,1,255)
    if typ=='str': return isinstance(val,str) and all(32<=ord(c)<127 or c in '\t\r\n' for c in val)
    if typ=='font':
        return isinstance(val,tuple) and val[0] and all(32<=ord(c)<127 for c in val[0]) and 1<=val[1]<=72
    if typ=='pic':
        return isinstance(val,tuple) and val[1] in (-1,0) or (isinstance(val,tuple) and 0<val[1]<=200000)
    if typ=='geom8':
        return isinstance(val,list) and all(-3000<=x<=40000 for x in val) and val[2]>=0 and val[3]>=0
    return True
def search(stream,cls,override,depth=0):
    props,ok,err=D._fp_parse_props_once(stream,cls,False,override)
    if ok:
        # 檢查 override 值合理性
        for pid,typ in override.items():
            if pid in props and not plausible(cls,pid,typ,props[pid]):
                return []
        return [dict(override)]
    if depth>=6: return []
    m=re.match(r'unknown .* prop (\d+) @',err or '')
    if not m: return []
    pid=int(m.group(1))
    if pid in override: return []
    out=[]
    for typ in CANDS:
        ov=dict(override); ov[pid]=typ
        out+=search(stream,cls,ov,depth+1)
        if len(out)>20: break
    return out
results=[]
for s in streams:
    if s['parse_ok']: continue
    stream=bytes.fromhex(s['stream'])
    sols=search(stream,s['cls'],{})
    results.append(dict(sample=s['sample'],cls=s['cls'],err=s['err'],nsol=len(sols),
                        sols=[{str(k):v for k,v in sol.items()} for sol in sols[:10]]))
    print(s['sample'],s['cls'],s['err'],'nsol',len(sols),sols[:3])
json.dump(results,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'vbx_search.json'),'w'),ensure_ascii=False,indent=1)
print('unresolved total',len(results),'with sol',sum(1 for r in results if r['nsol']))
# per class+pid type votes from unique-solution instances
votes=collections.defaultdict(collections.Counter)
for r in results:
    if r['nsol']==1:
        for pid,typ in r['sols'][0].items():
            votes[(r['cls'],int(pid))][typ]+=1
for k in sorted(votes): print(k,dict(votes[k]))
