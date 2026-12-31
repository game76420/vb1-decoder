import sys, json, struct, re
sys.path.insert(0,'../..')
import vb1_decoder as D
samples={s['name']:s for s in json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']}
def relocs(ne,seg):
    if not seg['flags']&0x0100: return []
    p=seg['file_off']+seg['length']; n=struct.unpack_from('<H',ne.data,p)[0]
    return [struct.unpack_from('<BBHHH',ne.data,p+2+i*8) for i in range(n)]
def dump(name,segidx,limit=1024):
    s=samples[name]; data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,name)
    seg=ne.segments[segidx-1]; b=ne.segment_bytes(seg)
    print(f"\n== {name} seg{segidx} len={len(b)} flags={seg['flags']:#x} relocs={relocs(ne,seg)}")
    for i in range(0,min(len(b),limit),16):
        chunk=b[i:i+16]
        print(f"{i:05x} {chunk.hex(' '):47s} {''.join(chr(c) if 32<=c<127 else '.' for c in chunk)}")
    print('strings:',[(hex(m.start()),m.group().decode()) for m in re.finditer(rb'[ -~]{3,}',b)][:60])
for name,segs in [('T1VB416',[2,4,5]),('fishoot',[2,3]),('QUOTEDAY',[2,3]),('APHVB423',[2,3,5])]:
    for sg in segs: dump(name,sg, 768 if sg!=2 else 1024)
