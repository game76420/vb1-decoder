import sys, json, struct, re
sys.path.insert(0,'../..')
import vb1_decoder as D
samples={s['name']:s for s in json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']}
for name,segidx in [('APHVB423',5),('ctltk16',6),('T1VB416',5),('SETUP1',7),('RUMMY516',10)]:
    s=samples[name]; data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,name)
    b=ne.segment_bytes(ne.segments[segidx-1])
    print('\n==',name,'seg',segidx,'len',len(b))
    for i in range(0,512,16):
        chunk=b[i:i+16]
        print(f"{i:04x} {chunk.hex(' '):47s} {''.join(chr(c) if 32<=c<127 else '.' for c in chunk)}")
