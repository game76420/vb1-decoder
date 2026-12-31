import sys, json, struct, re, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
samples=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
for s in samples:
    data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name'])
    found=[]
    for seg in ne.segments:
        b=ne.segment_bytes(seg)
        for m in re.finditer(rb'lt\x00\x00',b):
            o=m.start()
            if o<6: continue
            total=struct.unpack_from('<i',b,o-4)[0]
            ln=struct.unpack_from('<i',b,o+4)[0] if o+8<=len(b) else -1
            payload=b[o+8:o+8+ln] if 0<ln<=len(b)-o-8 else b''
            fmt=D._fp_picture_format(payload) if payload else None
            if total==ln+8 and fmt:
                found.append((seg['index'],hex(o-6),b[o-6:o-4].hex(),fmt,ln))
    print(s['name'],'lt pictures',len(found),found)
