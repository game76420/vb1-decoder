import sys, json, struct, re
sys.path.insert(0,'../..')
import vb1_decoder as D
samples=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
def cstr(b,o):
    if o>=len(b): return None
    e=b.find(b'\x00',o)
    if e<0 or e-o>64: return None
    try: s=b[o:e].decode('ascii')
    except: return None
    return s if re.fullmatch(r'[A-Za-z_][A-Za-z0-9_.]*',s or 'x') else None
for s in samples:
    data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name'])
    found=[]
    for seg in ne.segments:
        if seg['flags']!=0x1d10: continue
        b=ne.segment_bytes(seg)
        for o in range(0,len(b)-10,2):
            name_off,f2,sig,dll_off,f5=struct.unpack_from('<5H',b,o)
            if f2!=o+8 or f5!=o+12: continue
            nm=cstr(b,name_off); dll=cstr(b,dll_off)
            if nm and dll and len(nm)>=3:
                found.append((seg['index'],o,nm,dll,sig))
    print(s['name'],'declare entries',len(found),found)
