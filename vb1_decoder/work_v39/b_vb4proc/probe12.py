import sys, json, struct
sys.path.insert(0,'../..')
import vb1_decoder as D
samples=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
for s in samples:
    data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name'])
    rpt=D.analyze('../../'+s['path'])
    for f in rpt['forms']:
        if f['caption'] is None:
            seg=ne.segments[f['segment']-1]; b=ne.segment_bytes(seg)[f['segment_offset']:]
            print(s['name'],f['name'],'seg',f['segment'],'head',b[:140].hex(' '))
            print('  ascii',''.join(chr(c) if 32<=c<127 else '.' for c in b[:140]))
