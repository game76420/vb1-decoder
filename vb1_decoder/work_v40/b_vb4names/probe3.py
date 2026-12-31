#!/usr/bin/env python3
import collections, os, struct, sys, json
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
SAMPLES=[
 ("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
 ("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
 ("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
 ("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
 ("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
 ("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]
RT=os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL")
runtime=D._Vb4RuntimeInfo(open(RT,"rb").read())

def reloc_chains(ne,seg):
    blob=ne.segment_bytes(seg); out={}
    for r in D._vb23_relocations(ne,seg):
        pos=r["off"]; seen=set()
        while pos!=0xFFFF and pos+2<=len(blob) and pos not in seen:
            seen.add(pos); nxt=struct.unpack_from("<H",blob,pos)[0]
            out[pos]=(r["type"],r["flags"],r["target_seg"],r["ord"]); pos=nxt
    return out

def all_procs(ne):
    segblob={s["index"]:ne.segment_bytes(s) for s in ne.segments}
    chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    out=[]
    for s in ne.segments:
        blob=segblob[s["index"]]
        for m in D._VB4_THUNK_RE.finditer(blob):
            cx,ax,dx=[struct.unpack("<H",m.group(i))[0] for i in (1,2,3)]
            dxr=chains[s["index"]].get(m.start()+10)
            if not dxr: continue
            tgt=dxr[2]; bb=segblob[tgt]
            dw=[struct.unpack_from("<H",bb,ax+2*i)[0] for i in range(12)] if ax+24<=len(bb) else []
            plen=dw[2] if len(dw)>2 else 0
            out.append(dict(thunk_segment=s["index"],thunk_offset=m.start(),cx=cx,segment=tgt,desc=ax,start=ax-plen,end=ax,dw=dw,
                            endtok=struct.unpack_from("<H",bb,ax-2)[0] if ax>=2 else None))
    return out,segblob

tokfreq=collections.Counter(); semfreq=collections.Counter(); oplen_by_tok=collections.defaultdict(collections.Counter)
ops_by_tok=collections.defaultdict(list)
proc_rows=[]
for name,rel in SAMPLES:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne)
    ndec=ndesync=0
    for p in procs:
        toks=D._vb4_decode_proc(segblob[p["segment"]],p["start"],p["end"],runtime)
        p["sample"]=name; p["toks"]=toks
        if toks is None: ndesync+=1; continue
        ndec+=1
        for t in toks:
            tokfreq[t["token"]]+=1; oplen_by_tok[t["token"]][t["oplen"]]+=1
            sem=D._vb4_semantic(t["token"])
            semfreq[(t["token"],sem[2] if sem else "未知",sem[0] if sem else "",sem[1] if sem else "")]+=1
            if len(ops_by_tok[t["token"]])<6: ops_by_tok[t["token"]].append(t["operands"])
    proc_rows.extend(procs)
    print(name,"procs",len(procs),"decoded",ndec,"desync",ndesync,"endtok",collections.Counter(hex(p["endtok"]) for p in procs))
print("total procs",len(proc_rows),"tokens",sum(tokfreq.values()),"distinct",len(tokfreq))
print("\nINFERRED/UNKNOWN by freq:")
for (tok,conf,kind,label),n in semfreq.most_common():
    if conf!="證實":
        print(f" 0x{tok:04x} {n:5d} {conf} {kind} {label} oplens={dict(oplen_by_tok[tok])} ops_ex={ops_by_tok[tok][:4]}")
print("\nPROVEN top:")
for (tok,conf,kind,label),n in semfreq.most_common(40):
    if conf=="證實": print(f" 0x{tok:04x} {n:5d} {kind} {label} oplens={dict(oplen_by_tok[tok])} ops_ex={ops_by_tok[tok][:3]}")
# desc vs locals/params
print("\ndesc/local relations:")
relc=collections.Counter()
for p in proc_rows:
    if not p["toks"]: continue
    dw=p["dw"]; locals_off=[]
    for t in p["toks"]:
        sem=D._vb4_semantic(t["token"])
        if sem and sem[0] in ("load_local","store_local","push_local_addr","load_local_float","store_local_float","release_obj","release_variant","release_string","load_obj_local","store_obj_local") and t["operands"]:
            locals_off.append(D._vb4_signed(t["operands"][0]))
    neg=[-x for x in locals_off if x<0]; pos=[x for x in locals_off if x>0]
    relc[("maxneg<=d1", (max(neg) if neg else 0)<=dw[1])]+=1
    relc[("maxpos", max(pos) if pos else 0)]+=0
    relc[("d9",dw[9],"posdistinct",len(set(pos)))]+=0
    p["maxneg"]=max(neg) if neg else 0; p["poslocals"]=sorted(set(pos)); p["neglocals"]=sorted(set(neg))
print({k:v for k,v in relc.items() if v})
for d9 in sorted(set(p["dw"][9] for p in proc_rows if p["toks"])):
    rows=[p for p in proc_rows if p["toks"] and p["dw"][9]==d9]
    print(f" d9={d9} n={len(rows)} d0={collections.Counter(p['dw'][0] for p in rows).most_common(4)} cx4000={sum(p['cx']==16384 for p in rows)} poslocal_sets={collections.Counter(tuple(p['poslocals']) for p in rows).most_common(5)}")
# first tokens / prologue
print("\nfirst token",collections.Counter(hex(p["toks"][0]["token"]) for p in proc_rows if p["toks"]).most_common(15))
print("last token",collections.Counter(hex(p["toks"][-1]["token"]) for p in proc_rows if p["toks"]).most_common(15))
json.dump({hex(k):v for k,v in tokfreq.items()},open(os.path.join(HERE,"tokfreq_v40.json"),"w"),indent=0)
