#!/usr/bin/env python3
# v41 B probe10: find far-ptr arrays pointing to seg18 dispatch stubs
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
rt=open(os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL"),"rb").read()
ne=D.NEFile(rt,"VB40016"); segs={s["index"]:ne.segment_bytes(s) for s in ne.segments}
chains=D._vb4_reloc_chains(ne)
# stub array seg18
b=segs[18]
stubs=[]
for i in range(0x1e79,0x1e79+8*600,8):
    if i+8>len(b): break
    print(f"stub @{i:#x} {b[i:i+8].hex()}") if len(stubs)<3 else None
    stubs.append(i)
print("stub range",hex(stubs[0]),hex(stubs[-1]))
# all far ptrs to seg18: reloc pos = segment word, offset word at pos-2
hits=[]
for segidx,ch in chains.items():
    blob=segs[segidx]
    for pos,(typ,flg,tgt,ordv) in ch.items():
        if typ==2 and tgt==18 and pos>=2:
            off=struct.unpack_from("<H",blob,pos-2)[0]
            hits.append((segidx,pos-2,off))
print("far ptrs to seg18",len(hits),collections.Counter(h[0] for h in hits))
for h in hits[:60]: print(h[0],hex(h[1]),"->seg18",hex(h[2]))
# runs of consecutive far ptrs (step4) in same segment
by=collections.defaultdict(list)
for segidx,pos,off in hits: by[segidx].append((pos,off))
for segidx,lst in by.items():
    lst.sort(); runs=[]; cur=[lst[0]]
    for x in lst[1:]:
        if x[0]==cur[-1][0]+4: cur.append(x)
        else: runs.append(cur); cur=[x]
    runs.append(cur)
    for r in runs:
        if len(r)>=4:
            print(f"run seg{segidx} @{r[0][0]:#x} len={len(r)} targets={[hex(o) for _,o in r[:20]]}")
