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
    pairs=[]
    for r in recs:
        for i in range(0,len(r['tail'])-3,4):
            x,y=struct.unpack_from('<HH',r['tail'],i)
            # slots aligned? check i%4
            if x or y: pairs.append((i,r['guid'],r['a'],x,y))
    # redo slot pairs at even offsets where both nonzero and previous pair logic: use offsets from probe15 (10,14,...) i.e. 2 mod4
    pairs=[]
    for r in recs:
        for i in range(2,len(r['tail'])-3,4):
            x,y=struct.unpack_from('<HH',r['tail'],i)
            if x and y: pairs.append((r['seg'],r['off'],i,r['guid'],r['a'],x,y))
    xs=[p[5] for p in pairs]; ys=[p[6] for p in pairs]
    pcode=[(seg['index'],seg['length']) for seg in ne.segments if seg['flags']==0x1d10]
    print(f"\n{s['name']} handlers={len(pairs)} x uniq={len(set(xs))} range={min(xs) if xs else 0:#x}-{max(xs) if xs else 0:#x} y uniq={len(set(ys))} range={min(ys) if ys else 0:#x}-{max(ys) if ys else 0:#x} pcode={pcode}")
    print(' pairs sorted by x:',[(hex(p[5]),hex(p[6]),hex(p[3]),p[4],p[2]) for p in sorted(pairs,key=lambda p:p[5])[:25]])
    print(' pairs sorted by y:',[(hex(p[5]),hex(p[6]),hex(p[3]),p[4],p[2]) for p in sorted(pairs,key=lambda p:p[6])[:25]])
