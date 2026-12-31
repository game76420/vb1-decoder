import sys, json, struct, re, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
samples={s['name']:s for s in json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']}
for name in samples:
    s=samples[name]; data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,name)
    tot=0; byguid=collections.Counter(); bysize=collections.Counter()
    for seg in ne.segments:
        if seg['flags']!=0x1d50: continue
        b=ne.segment_bytes(seg)
        for m in re.finditer(rb'(.)\x16\x89\xe9\xda\x45\x1b\x10\xb1\x76\x08\x00\x2b\x33\x6f\x60',b,re.S):
            o=m.start(); a,three,size,bb,c,z=struct.unpack_from('<6H',b,o+16)
            if three==3 and b[o-2:o]==b'\x03\x00':
                tot+=1; byguid[b[o]]+=1; bysize[size]+=1
    print(name,'records',tot,'guid1',{hex(k):v for k,v in sorted(byguid.items())},'sizes',{hex(k):v for k,v in sorted(bysize.items())})
# QUOTEDAY detail
name='QUOTEDAY'; s=samples[name]; data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,name)
for seg in ne.segments:
    if seg['flags']!=0x1d50: continue
    b=ne.segment_bytes(seg); print('\nseg',seg['index'],'len',len(b))
    for m in re.finditer(rb'(.)\x16\x89\xe9\xda\x45\x1b\x10\xb1\x76\x08\x00\x2b\x33\x6f\x60',b,re.S):
        o=m.start(); a,three,size,bb,c,z=struct.unpack_from('<6H',b,o+16)
        print(f" @{o-2:#06x} guid={b[o]:#04x} a={a} size={size:#x} b={bb:#x} c={c:#x} tail={b[o+28:o+28+size-2].hex()}")
