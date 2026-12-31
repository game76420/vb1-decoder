import sys, json, struct, re, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
samples=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
for s in samples:
    data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name'])
    print('\n==',s['name'],'forms',s['totals']['forms'],'controls',s['totals']['controls_total'])
    for seg in ne.segments:
        b=ne.segment_bytes(seg)
        blobs=[m.start() for m in re.finditer(rb'\xff\xcc\x2d',b)]
        guids=[m.start() for m in re.finditer(rb'..\x89\xe9\xda\x45\x1b\x10\xb1\x76\x08\x00\x2b\x33\x6f\x60',b,re.S)]
        guids2=[m.start() for m in re.finditer(rb'.\x58\xcb\xe6\x5d\x28\xd0\x11\xa7\xfc\xa5\xb6\x9c\x59\x01\x15',b,re.S)]
        if blobs or guids or guids2:
            print(f" seg{seg['index']} flags={seg['flags']:#x} len={len(b)} blobs={[hex(x) for x in blobs]} guidA={len(guids)} guidB={len(guids2)}")
            if guids and seg['index']==2:
                offs=guids
                diffs=collections.Counter(offs[i+1]-offs[i] for i in range(len(offs)-1))
                print('   guidA offs',[hex(x) for x in offs[:30]],'diffs',dict(diffs))
                for o in offs[:12]:
                    pre=b[o-4:o]; post=struct.unpack_from('<6H',b,o+16)
                    print(f"    @{o:#x} pre={pre.hex()} first2={b[o]:#x} {b[o+1]:#x} post u16={[hex(x) for x in post]}")
