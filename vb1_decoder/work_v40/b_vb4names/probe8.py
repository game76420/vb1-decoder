#!/usr/bin/env python3
import collections, os, struct, sys, json, subprocess, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])
# runtime exports names
rtdata=open(RT,"rb").read(); rtne=D.NEFile(rtdata,"VB40016")
def names_at(off):
    out={}; p=off
    while p<len(rtdata):
        ln=rtdata[p]
        if ln==0: break
        out[struct.unpack_from("<H",rtdata,p+1+ln)[0]]=rtdata[p+1:p+1+ln].decode("latin1"); p+=1+ln+2
    return out
allnames={**names_at(struct.unpack_from("<I",rtdata,rtne.ne_off+0x2C)[0]),**names_at(rtne.ne_off+rtne.resname_off)}
print("runtime imports",rtne.imported_modules)
# runtime seg4 reloc chains
seg4=[s for s in rtne.segments if s["index"]==4][0]
ch4=reloc_chains(rtne,seg4)
print("seg4 reloc chain",len(ch4),collections.Counter((v[0],v[2]) for v in ch4.values()).most_common(20))
# for each inferred/unknown token freq>=10, disasm 48B, find call/lcall reloc sites within, NEXT
tokfreq=json.load(open(os.path.join(HERE,"tokfreq_v40.json")))
code=runtime.code
def dis(off,n=64):
    out=subprocess.run(['objdump','-D','-b','binary','-m','i8086',f'--start-address={off}',f'--stop-address={off+n}','runtime_seg4.bin'],capture_output=True,text=True,cwd=HERE)
    lines=[]
    for ln in out.stdout.splitlines():
        m=re.match(r'\s*([0-9a-f]+):\t([0-9a-f ]+)\t(.*)',ln)
        if m: lines.append((int(m.group(1),16),m.group(3)))
    return lines
for tokhex,n in sorted(tokfreq.items(),key=lambda kv:-kv[1]):
    tok=int(tokhex,16); sem=D._vb4_semantic(tok)
    if n<15 or (sem and sem[2]=="證實"): continue
    lines=dis(tok,56)
    rels=[(hex(o),ch4[o],allnames.get(ch4[o][3]) if ch4[o][0]==3 else "") for o in range(tok,tok+56) if o in ch4]
    print(f"\n0x{tok:04x} n={n} {sem} relocs={rels}")
    for o,txt in lines[:14]: print(f"  {o:04x}: {txt}")
# call_far type2 target thunk?
print("\ncall_far internal target check")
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
                r=chains[p["segment"]].get(t["pos"]+2)
                if r and r[0]==2:
                    tp=thunk_at.get((r[2],t["operands"][0]))
                    cc[(hex(t["token"]),"thunk",bool(tp))]+=1
                    if not tp and len(ex)<10: ex.append((name,hex(t["token"]),p["segment"],hex(t["pos"]),t["operands"],r,segblob[r[2]][t["operands"][0]:t["operands"][0]+22].hex()))
                elif r and r[0]==3: cc[(hex(t["token"]),"import",allnames.get(r[3]))]+=1
                else: cc[(hex(t["token"]),"noreloc")]+=1
for k,v in cc.most_common(60): print(k,v)
print("non-thunk ex",ex)
# 1670 operands
oc=collections.Counter()
for name,rel in SAMPLES:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne)
    for p in procs:
        toks=D._vb4_decode_proc(segblob[p["segment"]],p["start"],p["end"],runtime)
        if toks:
            for t in toks:
                if t["token"]==0x1670: oc[tuple(t["operands"][:2])]+=1
print("1670 (argb,vtable) distinct",len(oc),"argb",collections.Counter(k[0] for k,v in oc.items() for _ in range(v)),"vtable top",collections.Counter(k[1] for k,v in oc.items() for _ in range(v)).most_common(15))
