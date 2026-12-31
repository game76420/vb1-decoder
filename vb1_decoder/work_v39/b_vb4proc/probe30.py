import sys, json, struct, re, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
samples=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
for s in samples:
    data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name'])
    bmp=[m.start() for m in re.finditer(rb'BM',data)]
    ico=[m.start() for m in re.finditer(rb'\x00\x00\x01\x00',data)]
    print(s['name'],'BM hits',len(bmp),'ICO hits',len(ico))
    # validate BMP header
    valid=[]
    for o in bmp:
        if o+54<=len(data):
            sz,rsv1,rsv2,off=struct.unpack_from('<IHHI',data,o+2); rsv=rsv1|rsv2
            hs=struct.unpack_from('<I',data,o+14)[0]
            if rsv==0 and hs in (12,40,108,124) and 54<=sz<=len(data)-o+100000 and off<10000:
                valid.append((hex(o),sz,off,hs))
    print('  valid BMP',valid[:20])
