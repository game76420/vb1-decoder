#!/usr/bin/env python3
import collections, os, struct, sys, re, uuid
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])
# internal call_far
cc=collections.Counter(); ex=[]
for name,rel in SAMPLES:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne); chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    thunk_at={(p["thunk_segment"],p["thunk_offset"]):p for p in procs}
    for p in procs:
        toks=D._vb4_decode_proc(segblob[p["segment"]],p["start"],p["end"],runtime)
        if not toks: continue
        for t in toks:
            if t["token"] in (0x158b,0x15a3,0x15a8):
                r0=chains[p["segment"]].get(t["pos"]+2); r1=chains[p["segment"]].get(t["pos"]+4)
                if r1 and r1[0]==2:
                    tp=thunk_at.get((r1[2],t["operands"][0]))
                    cc[(hex(t["token"]),"internal_thunk",bool(tp))]+=1
                    if not tp and len(ex)<12: ex.append((name,hex(t["token"]),p["segment"],hex(t["pos"]),[hex(o) for o in t["operands"]],r1,segblob[r1[2]][t["operands"][0]:t["operands"][0]+24].hex()))
                elif r0 and r0[0]==3: cc[(hex(t["token"]),"import")]+=1
                else: cc[(hex(t["token"]),"other",r0,r1)]+=1
print(cc); print(ex)
# IID collection from 1675/161e operand2 far ptr
iids=collections.Counter(); vt_by_iid=collections.defaultdict(collections.Counter)
for name,rel in SAMPLES:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne); chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    for p in procs:
        toks=D._vb4_decode_proc(segblob[p["segment"]],p["start"],p["end"],runtime)
        if not toks: continue
        for t in toks:
            if t["token"] in (0x1675,0x161e) and len(t["operands"])>=4:
                r=chains[p["segment"]].get(t["pos"]+8)
                if r and r[0]==2:
                    bb=segblob[r[2]]; off=t["operands"][2]; guid=bb[off:off+16]
                    if len(guid)==16:
                        g=str(uuid.UUID(bytes_le=guid)); iids[g]+=1; vt_by_iid[g][t["operands"][1]]+=1
print("\nIIDs",len(iids))
for g,n in iids.most_common(30): print(g,n,"vt",sorted(vt_by_iid[g].items())[:20])
# search runtime for these GUIDs + strings
rt=open(RT,"rb").read(); rtne=D.NEFile(rt,"VB40016")
print("runtime named res",D._vb4_named_resources(rtne))
for g,n in iids.most_common(30):
    raw=uuid.UUID(g).bytes_le; idx=[m.start() for m in re.finditer(re.escape(raw),rt)]
    print(g,"in runtime at",[hex(i) for i in idx[:6]])
# descriptor GUIDs (control class) vs IID
descs_all=collections.Counter()
for name,rel in SAMPLES:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    segblob={s["index"]:ne.segment_bytes(s) for s in ne.segments}
    for d in D._vb4_parse_descriptors(ne):
        bb=segblob[d["segment"]]; guid=bb[d["off"]+2:d["off"]+18]
        descs_all[str(uuid.UUID(bytes_le=guid))]+=1
print("\ndescriptor GUIDs",len(descs_all))
for g,n in descs_all.most_common(30):
    raw=uuid.UUID(g).bytes_le; idx=[m.start() for m in re.finditer(re.escape(raw),rt)]
    print(g,n,"runtime",[hex(i) for i in idx[:4]])
