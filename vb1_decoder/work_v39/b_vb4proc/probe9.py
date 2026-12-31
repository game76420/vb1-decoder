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
            if three==3: out.append((seg['index'],o-2,b[o],a,size,bb,c))
    return out
agg_guid=collections.Counter(); agg_cls=collections.Counter(); agg_clsarr=collections.Counter()
for s in samples:
    data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name'])
    for r in records(ne): agg_guid[r[2]]+=1
    rpt=D.analyze('../../'+s['path'])
    for f in rpt['forms']:
        seen={}
        for c in f['control_records']:
            if c['index'] not in seen: seen[c['index']]=c
            elif c['array_index'] is not None: seen[c['index']]=dict(seen[c['index']],array_index=c['array_index'])
        for c in seen.values():
            agg_cls[(c['class_code'],c['class_guess'])]+=1
            agg_clsarr[(c['class_code'],c['class_guess'],c['array_index'] is not None)]+=1
    print(s['name'],'recs',len(records(ne)),'uniq',sum(f['count_byte'] for f in rpt['forms']))
print('\nguid1 counts',{hex(k):v for k,v in sorted(agg_guid.items())},'total',sum(agg_guid.values()))
print('\nunique controls by class:')
for k,v in sorted(agg_cls.items(),key=lambda x:(x[0][0] is None,x[0][0])): print(k,v,'pred guid',hex(0x1a+8*k[0]) if k[0] is not None else None)
print('\nby class+array:')
for k,v in sorted(agg_clsarr.items(),key=lambda x:(x[0][0] is None,x[0][0],x[0][2])): print(k,v)
