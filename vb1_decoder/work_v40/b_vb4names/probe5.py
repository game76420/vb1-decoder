#!/usr/bin/env python3
import collections, os, struct, sys, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])

for name,rel in SAMPLES[:3]+[SAMPLES[9]]:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne)
    chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    print(f"\n== {name} imports={ne.imported_modules}")
    shown=collections.Counter()
    # descriptor/stub maps
    descs=D._vb4_parse_descriptors(ne); stubs=D._vb4_parse_stubs(ne)
    desc_at={(d["segment"],d["off"]):d for d in descs}
    stub_at={(s["segment"],s["off"]):s for s in stubs}
    thunk_at={(p["thunk_segment"],p["thunk_offset"]):p for p in procs}
    for p in procs:
        toks=D._vb4_decode_proc(segblob[p["segment"]],p["start"],p["end"],runtime)
        if not toks: continue
        ch=chains[p["segment"]]
        for t in toks:
            for wi in range(len(t["operands"])):
                r=ch.get(t["pos"]+2+2*wi)
                if not r or r[0]!=2: continue
                tgt=r[2]; off=t["operands"][wi-1] if wi>0 else None
                if shown[t["token"]]>=4: continue
                shown[t["token"]]+=1
                bb=segblob.get(tgt,b"")
                dump=bb[off:off+48] if off is not None and off<len(bb) else b""
                print(f" tok0x{t['token']:04x}@{p['segment']}:{t['pos']:#x} ops={[hex(o) for o in t['operands']]} reloc_word{wi} -> seg{tgt} off={off:#x}" if off is not None else f" tok{t['token']:04x} reloc->{tgt}")
                print(f"   bytes {dump.hex(' ')} ascii {''.join(chr(c) if 32<=c<127 else '.' for c in dump)}")
                print(f"   desc_at={desc_at.get((tgt,off))} stub_at={stub_at.get((tgt,off))} thunk_at={bool(thunk_at.get((tgt,off)))}")
                # strings near
                for m in re.finditer(rb"[ -~]{3,}",bb[max(0,(off or 0)-64):(off or 0)+128]):
                    print("   strnear",m.group())
