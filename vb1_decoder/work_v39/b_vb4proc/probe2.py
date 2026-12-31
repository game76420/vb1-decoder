import sys, json, struct, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
samples=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
def relocs(ne,seg):
    if not seg['flags']&0x1000: return []
    p=seg['file_off']+seg['length']
    if p+2>len(ne.data): return []
    n=struct.unpack_from('<H',ne.data,p)[0]; out=[]
    for i in range(n):
        if p+2+i*8+8>len(ne.data): break
        t,f,off,a,b=struct.unpack_from('<BBHHH',ne.data,p+2+i*8)
        out.append((t,f,off,a,b))
    return out
for s in samples:
    data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name'])
    print('\n==',s['name'])
    for seg in ne.segments:
        r=relocs(ne,seg)
        if not r: continue
        kinds=collections.Counter((t,f) for t,f,_,_,_ in r)
        targets=collections.Counter((a,b) for t,f,_,a,b in r if f&3==0)
        imports=collections.Counter((a,b) for t,f,_,a,b in r if f&3==1)
        print(f" seg{seg['index']} flags={seg['flags']:#x} reloc={len(r)} kinds={dict(kinds)} internal_targets={dict(list(targets.items())[:12])} imports={dict(list(imports.items())[:8])}")
