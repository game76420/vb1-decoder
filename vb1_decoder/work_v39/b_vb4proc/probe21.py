import sys, json, struct, re
sys.path.insert(0,'../..')
import vb1_decoder as D
samples={s['name']:s for s in json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']}
pat=re.compile(rb'\xb9..\x3d\x33\xc9\xb8..\xba..\xea....\x00\x00\x00\x00\x00',re.S)
for name in ['QUOTEDAY','T1VB416','fishoot']:
    s=samples[name]; data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,name)
    print('\n==',name)
    for seg in ne.segments:
        if seg['flags']!=0x1d10: continue
        b=ne.segment_bytes(seg)
        for h in pat.finditer(b):
            o=h.start(); A=struct.unpack_from('<H',b,o+1)[0]; B=struct.unpack_from('<H',b,o+7)[0]; C=struct.unpack_from('<H',b,o+10)[0]
            print(f" stub@{o:#x} A={A:#x} B={B:#x} C={C:#x} atB={b[B:B+32].hex(' ') if B<len(b) else 'OOB'}")
