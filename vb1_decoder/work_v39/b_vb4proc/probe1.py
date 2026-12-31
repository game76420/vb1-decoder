import sys, json, struct, re, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
samples=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
for s in samples:
    p='../../'+s['path']
    data=open(p,'rb').read(); ne=D.NEFile(data,s['name'])
    print('\n==',s['name'],len(data),'entry cs/ip',ne.cs,ne.ip,'autodata',ne.autodata,'imports',ne.imported_modules)
    for seg in ne.segments:
        b=ne.segment_bytes(seg)
        ff=b.count(b'\xff\xcc\x2d')
        strs=len(re.findall(rb'[ -~]{4,}',b))
        print(f" seg{seg['index']:2d} len={seg['length']:6d} flags={seg['flags']:#06x} minalloc={seg['minalloc']:6d} formblob={ff} strs={strs} head={b[:32].hex()}")
    print(' res:',[(r['type_name'],r['id_name'],r['length']) for r in D._vb4_named_resources(ne)])
