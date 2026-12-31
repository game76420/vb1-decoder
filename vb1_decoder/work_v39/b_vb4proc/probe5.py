import sys, json, struct, re
sys.path.insert(0,'../..')
import vb1_decoder as D
samples={s['name']:s for s in json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']}
for name in ['fishoot','T1VB416','QUOTEDAY']:
    s=samples[name]; data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,name)
    seg=ne.segments[1]; b=ne.segment_bytes(seg)
    print('\n==',name,'seg2 head',b[:0x60].hex(' '))
    offs=[m.start() for m in re.finditer(rb'..\x89\xe9\xda\x45\x1b\x10\xb1\x76\x08\x00\x2b\x33\x6f\x60',b,re.S)]
    for i,o in enumerate(offs[:14]):
        end=offs[i+1]-2 if i+1<len(offs) else o+120
        a,three,size,bb,c,z=struct.unpack_from('<6H',b,o+16)
        print(f"rec{i} @{o-2:#x} guid1={b[o]:#x} a={a} size={size:#x} b={bb:#x} c={c:#x} payload[{end-(o+28)}]={b[o+28:end].hex(' ')}")
