import sys, json, struct, re
sys.path.insert(0,'../..')
import vb1_decoder as D
samples={s['name']:s for s in json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']}
for name in ['TDEMO40','ctltk16','T1VB416']:
    s=samples[name]; data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,name)
    print('\n==',name)
    for seg in ne.segments:
        b=ne.segment_bytes(seg)
        strs=[(hex(m.start()),m.group().decode()) for m in re.finditer(rb'[ -~]{4,}',b)]
        print(f"seg{seg['index']} flags={seg['flags']:#x} len={len(b)} strs={strs[:80]}")
