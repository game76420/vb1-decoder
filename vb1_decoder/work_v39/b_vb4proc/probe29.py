import sys, json, struct, re, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
samples=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
for s in samples:
    data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name'])
    out=[]
    for res in D._vb4_named_resources(ne):
        if res['type_name'].upper()!='TYPELIB': continue
        blob=data[res['file_off']:res['file_off']+res['length']]
        for m in re.finditer(rb'\xff\xff\xff\xff(..)([A-Za-z_][A-Za-z0-9_]{2,40})\x00',blob,re.S):
            kind=struct.unpack('<H',m.group(1))[0]
            out.append((res['id_name'],m.group(2).decode(),hex(kind)))
    print(s['name'],out)
