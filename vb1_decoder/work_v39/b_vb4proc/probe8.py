import sys, json, struct, re, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
samples={s['name']:s for s in json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']}
def records(ne):
    out=[]
    for seg in ne.segments:
        if seg['flags']!=0x1d50: continue
        b=ne.segment_bytes(seg)
        for m in re.finditer(rb'(.)\x16\x89\xe9\xda\x45\x1b\x10\xb1\x76\x08\x00\x2b\x33\x6f\x60',b,re.S):
            o=m.start()
            if b[o-2:o]!=b'\x03\x00': continue
            a,three,size,bb,c,z=struct.unpack_from('<6H',b,o+16)
            if three!=3: continue
            out.append(dict(seg=seg['index'],off=o-2,guid=b[o],a=a,size=size,b=bb,c=c,tail=b[o+28:o+28+size-2]))
    return out
for name in samples:
    s=samples[name]; data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,name)
    recs=records(ne)
    byoff={(r['seg'],r['off']):r for r in recs}
    pointed={(r['seg'],r['b']) for r in recs if r['b']}
    heads=[r for r in recs if (r['seg'],r['off']) not in pointed]
    chains=[]
    seen=set()
    for h in heads:
        chain=[]; r=h
        while r and (r['seg'],r['off']) not in seen:
            seen.add((r['seg'],r['off'])); chain.append(r)
            r=byoff.get((r['seg'],r['b'])) if r['b'] else None
        chains.append(chain)
    rpt=D.analyze('../../'+s['path'])
    uniq=sum(f['count_byte'] for f in rpt['forms'])
    print(f"\n== {name} records={len(recs)} uniq_idx_sum={uniq} forms={len(rpt['forms'])} chains={len(chains)} chain_lens={[len(c) for c in chains]} unvisited={len(recs)-len(seen)}")
    print('  form count_bytes',[(f['name'],f['count_byte']) for f in rpt['forms']])
    for ch in chains:
        print('  chain seg',ch[0]['seg'],[(r['a'],hex(r['guid'])) for r in ch])
