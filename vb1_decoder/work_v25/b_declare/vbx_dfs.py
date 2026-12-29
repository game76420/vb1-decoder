import importlib.util, os, json, collections, re, sys
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(os.path.abspath(__file__)),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
streams=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'vbx_streams.json')))
CANDS=['u8','u16','i32','str','font','pic','geom8','color']
def plausible(typ,val,stream=None):
    if typ=='bool': return val in (0,1,255)
    if typ=='str': return isinstance(val,str) and all(32<=ord(c)<127 or c in '\t\r\n' for c in val)
    if typ=='font': return isinstance(val,tuple) and val[0] and all(32<=ord(c)<127 for c in val[0]) and 1<=val[1]<=72
    if typ=='pic': return isinstance(val,tuple) and (val[1] in (-1,0) or 0<val[1]<=200000)
    if typ=='geom8': return isinstance(val,list) and all(-3000<=x<=40000 for x in val) and val[2]>=0 and val[3]>=0
    return True
def search(stream,cls,override,depth=0):
    props,ok,err=D._fp_parse_props_once(stream,cls,False,override)
    if ok:
        for pid,typ in override.items():
            if pid in props and not plausible(typ,props[pid]): return []
        return [dict(override)]
    if depth>=4: return []
    m=re.match(r'unknown .* prop (\d+) @',err or '')
    if not m: return []
    pid=int(m.group(1))
    if pid in override: return []
    out=[]
    for typ in CANDS:
        ov=dict(override); ov[pid]=typ
        out+=search(stream,cls,ov,depth+1)
        if len(out)>8: break
    return out
results=[]
for s in streams:
    if s['parse_ok']: continue
    sols=search(bytes.fromhex(s['stream']),s['cls'],{})
    results.append(dict(sample=s['sample'],cls=s['cls'],err=s['err'],nsol=len(sols),
                        sols=[{str(k):v for k,v in sol.items()} for sol in sols[:10]]))
    print(s['sample'],s['cls'],s['err'],'nsol',len(sols),sols[:2],flush=True)
json.dump(results,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'vbx_search.json'),'w'),ensure_ascii=False,indent=1)
print('unresolved',len(results),'with sol',sum(1 for r in results if r['nsol']),
      'unique',sum(1 for r in results if r['nsol']==1))
votes=collections.defaultdict(collections.Counter)
for r in results:
    if r['nsol']==1:
        for pid,typ in r['sols'][0].items(): votes[(r['cls'],int(pid))][typ]+=1
for k in sorted(votes): print(k,dict(votes[k]))
