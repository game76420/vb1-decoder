import sys, json, struct, re, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
samples={s['name']:s for s in json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']}
pat=re.compile(rb'\xb9..\x3d\x33\xc9\xb8..\xba..\xea....\x00\x00\x00\x00\x00',re.S)
for name in ['QUOTEDAY','fishoot','T1VB416','APHVB423']:
    s=samples[name]; data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,name)
    print('\n==',name)
    for seg in ne.segments:
        if seg['flags']!=0x1d10: continue
        b=ne.segment_bytes(seg)
        for h in pat.finditer(b):
            o=h.start(); A,B,C,D1,D2=struct.unpack_from('<HHHHH',b,o+1) if False else (struct.unpack_from('<H',b,o+1)[0],struct.unpack_from('<H',b,o+7)[0],struct.unpack_from('<H',b,o+10)[0],struct.unpack_from('<H',b,o+13)[0],struct.unpack_from('<H',b,o+15)[0])
            print(f" seg{seg['index']} @{o:#x} A={A:#x} B={B:#x} C={C:#x} D={D1:#x}/{D2:#x} D-o={D1-o} C-o={C-o if C<0x8000 else 'neg'}")
