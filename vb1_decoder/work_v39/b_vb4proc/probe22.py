import sys, json, struct, re
sys.path.insert(0,'../..')
import vb1_decoder as D
samples={s['name']:s for s in json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']}
for name in ['QUOTEDAY','APHVB423','ctltk16','fishoot']:
    s=samples[name]; data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,name)
    print('\n==',name)
    for seg in ne.segments:
        if seg['flags'] not in (0x1d50,): continue
        b=ne.segment_bytes(seg)
        strs=[(hex(m.start()),m.group().decode()) for m in re.finditer(rb'[ -~]{3,}',b)]
        print(f"seg{seg['index']} len={len(b)} strings={strs}")
