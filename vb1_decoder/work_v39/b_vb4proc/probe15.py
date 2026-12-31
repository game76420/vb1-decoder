import sys, json, struct, re, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
samples=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
def records(ne):
    out=[]
    for seg in ne.segments:
        if seg['flags']!=0x1d50: continue
        b=ne.segment_bytes(seg)
        for m in re.finditer(rb'(.)\x16\x89\xe9\xda\x45\x1b\x10\xb1\x76\x08\x00\x2b\x33\x6f\x60',b,re.S):
            o=m.start()
            if b[o-2:o]!=b'\x03\x00': continue
            a,three,size,bb,c,z=struct.unpack_from('<6H',b,o+16)
            if three==3: out.append(dict(seg=seg['index'],off=o-2,guid=b[o],a=a,size=size,b=bb,c=c,tail=b[o+28:o+28+size-2]))
    return out
for s in samples:
    data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name']); recs=records(ne)
    offs={(r['seg'],r['off']) for r in recs}
    b_ok=sum(1 for r in recs if r['b']==0 or (r['seg'],r['b']) in offs)
    b_zero=sum(1 for r in recs if r['b']==0)
    c_zero=sum(1 for r in recs if r['c']==0)
    # tail nonzero u16 slots
    slots=collections.Counter()
    for r in recs:
        for i in range(0,len(r['tail'])-1,2):
            v=struct.unpack_from('<H',r['tail'],i)[0]
            if v: slots[(r['guid'],r['size'],i)]+=1
    print(s['name'],'recs',len(recs),'b_ok',b_ok,'b0',b_zero,'c0',c_zero)
    print('  nonzero tail slots (guid,size,off):count',{(hex(g),hex(sz),i):n for (g,sz,i),n in sorted(slots.items())})
