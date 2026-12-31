import sys, json, struct
sys.path.insert(0,'../..')
import vb1_decoder as D
samples={s['name']:s for s in json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']}
for name,segidx,offs in [('QUOTEDAY',6,[0x48,0x11c,0x420,0x436,0x4ba]),('T1VB416',5,[0x3c,0x52]),('fishoot',4,[0x56,0x6c]),('TDEMO40',4,[0xd9c,0xdb2])]:
    s=samples[name]; data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,name)
    b=ne.segment_bytes(ne.segments[segidx-1])
    print('\n',name,'pcode seg',segidx,'head',b[:0x80].hex(' '))
    for o in offs:
        print(f" @{o:#x}: {b[o:o+44].hex(' ')}")
    # descriptor seg2 at y
    b2=ne.segment_bytes(ne.segments[1])
    for y in [0x46,0x86,0x23e,0x456]:
        if y < len(b2): print(f" desc2 @{y:#x}: {b2[y:y+48].hex(' ')}")
