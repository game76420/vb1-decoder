import sys, json, struct, re, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
samples=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
pat=re.compile(rb'\xb9..\x3d\x33\xc9\xb8..\xba..\xea(....)\x00\x00\x00\x00\x00',re.S)
for s in samples:
    data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name'])
    total=0
    for seg in ne.segments:
        if seg['flags']!=0x1d10: continue
        b=ne.segment_bytes(seg); hits=list(pat.finditer(b)); total+=len(hits)
        if hits:
            ds=[struct.unpack_from('<HH',b,h.start()+12) for h in hits]
            eq=sum(1 for d1,d2 in ds if d1==d2)
            print(s['name'],'seg',seg['index'],'stubs',len(hits),'first',hex(hits[0].start()),'last',hex(hits[-1].start()),'D1==D2',eq)
    print(s['name'],'total stubs',total)
