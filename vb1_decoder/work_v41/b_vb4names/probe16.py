#!/usr/bin/env python3
# v41 B probe16: IID identity correlation + vt/arg distributions per IID family
import collections, json, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
RT=os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL")
SAMPLES=[("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]
def guid_str(g):
    return (f"{struct.unpack_from('<I',g,0)[0]:08x}-{struct.unpack_from('<H',g,4)[0]:04x}-"
            f"{struct.unpack_from('<H',g,6)[0]:04x}-{g[8]:02x}{g[9]:02x}-"+"".join(f"{b:02x}" for b in g[10:16]))
runtime=D._Vb4RuntimeInfo(open(RT,"rb").read())
allcalls=collections.Counter()  # (iid,vt,argb,kind)
for name,rel in SAMPLES:
    path=os.path.join(ROOT,rel); data=open(path,"rb").read(); ne=D.NEFile(data,name)
    rep=D.analyze(path,RT)
    chains=D._vb4_reloc_chains(ne)
    found,unres,seg_blobs=D._vb4_find_procs(ne,chains=chains)
    wraps=D._vb4_find_wrapper_procs(ne,chains,seg_blobs,found)
    ctx={"chains":chains,"seg_blobs":seg_blobs}
    iids=collections.Counter()
    for proc in found+wraps:
        toks=D._vb4_decode_proc(seg_blobs[proc["segment"]],proc["start"],proc["end"],runtime) or []
        for t in toks:
            sem=D._vb4_semantic(t["token"])
            if not sem: continue
            kind=sem[0]
            if kind in ("call_vtable","call_this"):
                iid=D._vb4_iid_at(ctx,proc,t,t["operands"])
                vt=t["operands"][1] if len(t["operands"])>1 else None
                argb=t["operands"][0] if t["operands"] else None
                iids[iid]+=1; allcalls[(iid,vt,argb,kind)]+=1
            elif kind in ("call","call_method"):
                vt=t["operands"][1] if len(t["operands"])>1 else None
                argb=t["operands"][0] if t["operands"] else None
                allcalls[(None,vt,argb,kind)]+=1
    classes={c["class_code"] for f in rep["forms"] for c in f["control_records"] if c["class_code"] is not None}
    exp={f"e98916{0x19+8*c:02x}-45da-101b-b176-08002b336f60" for c in classes if c<0x20}
    obs={i for i in iids if i and i.startswith("e98916")}
    print(name,"stdIID obs-exp",sorted(obs-exp),"exp-obs",sorted(exp-obs))
    print("  other IIDs",{k:v for k,v in iids.most_common() if not (k and k.startswith('e98916'))})
json.dump([[k[0],k[1],k[2],k[3],v] for k,v in allcalls.items()],open(os.path.join(HERE,"probe16.json"),"w"))
# vt distribution for main families
for iid in ["e9891619-45da-101b-b176-08002b336f60","e9891621-45da-101b-b176-08002b336f60",
"e9891629-45da-101b-b176-08002b336f60","e9891639-45da-101b-b176-08002b336f60",
"fcfb3d22-a0fa-1068-a738-08002b3371b5","00000000-0000-0000-0000-000000000000"]:
    rows=collections.defaultdict(collections.Counter)
    for (i,vt,argb,kind),v in allcalls.items():
        if i==iid: rows[vt][argb]+=v
    print(iid, {vt:dict(c) for vt,c in sorted(rows.items(),key=lambda x:(x[0] is None,x[0]))})
rows=collections.defaultdict(collections.Counter)
for (i,vt,argb,kind),v in allcalls.items():
    if i is None: rows[vt][argb]+=v
print("method(no IID)",{vt:dict(c) for vt,c in sorted(rows.items(),key=lambda x:(x[0] is None,x[0]))})
