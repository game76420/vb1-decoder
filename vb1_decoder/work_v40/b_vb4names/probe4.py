#!/usr/bin/env python3
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])

# runtime exports
rtdata=open(RT,"rb").read(); rtne=D.NEFile(rtdata,"VB40016")
print("runtime segs",[(s["index"],hex(s["flags"]),s["length"]) for s in rtne.segments])
print("imports",rtne.imported_modules,"resident",rtne.resident_name)
# entry table
ne=rtne.ne_off; p=ne+rtne.entry_off; end=p+rtne.entry_len; ordinal=1; entries={}
while p<end:
    cnt=rtdata[p]; typ=rtdata[p+1]; p+=2
    if cnt==0: break
    for i in range(cnt):
        if typ==0: ordinal+=1; continue
        if typ==0xFF:
            flg,seg,off=rtdata[p],rtdata[p+3],struct.unpack_from("<H",rtdata,p+4)[0]; p+=6
        else:
            flg,off=rtdata[p],struct.unpack_from("<H",rtdata,p+1)[0]; seg=typ; p+=3
        entries[ordinal]=(seg,off,flg); ordinal+=1
print("entries",len(entries),sorted(entries.items())[:5])
# resident + nonresident names
def names_at(off):
    out={}; p=off
    while p<len(rtdata):
        ln=rtdata[p]
        if ln==0: break
        nm=rtdata[p+1:p+1+ln].decode("latin1"); ordv=struct.unpack_from("<H",rtdata,p+1+ln)[0]
        out[ordv]=nm; p+=1+ln+2
    return out
res=names_at(ne+rtne.resname_off)
# nonresident: header 0x2c? NE: +0x28? fields: check bytes
print("ne hdr words",[hex(struct.unpack_from("<H",rtdata,ne+2*i)[0]) for i in range(32)])
nonres_off,nonres_len=struct.unpack_from("<IH",rtdata,ne+0x2C) if False else (0,0)
# NE header: 0x26 resname,0x28 modref,0x2a impname,0x2c nonres fileoff dword,0x30 nonres len word? actually +0x30? try
for o in (0x28,0x2A,0x2C,0x2E,0x30):
    print(hex(o),hex(struct.unpack_from("<I",rtdata,ne+o)[0]),hex(struct.unpack_from("<H",rtdata,ne+o)[0]))
nonres={}
try:
    fo=struct.unpack_from("<I",rtdata,ne+0x2C)[0]; nonres=names_at(fo)
except Exception as e: print(e)
allnames={**nonres,**res}
print("res names",len(res),"nonres",len(nonres))
for o in sorted(allnames)[:20]: print(o,allnames[o],entries.get(o))
import json; json.dump({str(k):[allnames.get(k),entries.get(k)] for k in sorted(set(allnames)|set(entries))},open(os.path.join(HERE,"runtime_exports.json"),"w"),indent=0)

# token operand relocs
rel_by_token=collections.defaultdict(collections.Counter)
examples=collections.defaultdict(list)
for name,rel in SAMPLES:
    ne2=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne2)
    chains={s["index"]:reloc_chains(ne2,s) for s in ne2.segments}
    thunk_at={(p["thunk_segment"],p["thunk_offset"]):p for p in procs}
    desc_at={(p["segment"],p["desc"]):p for p in procs}
    for p in procs:
        toks=D._vb4_decode_proc(segblob[p["segment"]],p["start"],p["end"],runtime)
        if not toks: continue
        ch=chains[p["segment"]]
        for t in toks:
            for wi in range(len(t["operands"])):
                r=ch.get(t["pos"]+2+2*wi)
                if r:
                    key=(wi,r[0],r[1],r[2] if r[0]==3 else "seg",r[3] if r[0]==3 else "")
                    rel_by_token[t["token"]][key]+=1
                    if len(examples[(t["token"],key)])<3:
                        examples[(t["token"],key)].append((name,p["segment"],hex(t["pos"]),[hex(o) for o in t["operands"]]))
for tok in sorted(rel_by_token,key=lambda x:-sum(rel_by_token[x].values())):
    sem=D._vb4_semantic(tok)
    print(f"\n0x{tok:04x} {sem} total_reloc_ops={sum(rel_by_token[tok].values())}")
    for k,n in rel_by_token[tok].most_common(12):
        extra=""
        if k[1]==3: extra=f" import_mod_idx={k[3]} ord={k[4]} name={allnames.get(k[4])}"
        print(f"  word{k[0]} type{k[1]} flags{k[2]} tgt={k[3]} ord={k[4]} n={n}{extra} ex={examples[(tok,k)]}")
