#!/usr/bin/env python3
# v41 B probe1: vtable/method/member call inventory (static only)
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

def guid_str(g):
    return (f"{struct.unpack_from('<I',g,0)[0]:08x}-{struct.unpack_from('<H',g,4)[0]:04x}-"
            f"{struct.unpack_from('<H',g,6)[0]:04x}-{g[8]:02x}{g[9]:02x}-"+"".join(f"{b:02x}" for b in g[10:16]))

vt_calls=collections.Counter()   # (token,iid,vt,argb)
iid_samples=collections.defaultdict(set)
method_vt=collections.Counter()  # 0x1670 vt
member_off=collections.Counter() # (kind,off)
per_sample={}
for name,rel in SAMPLES:
    data=open(os.path.join(ROOT,rel),"rb").read(); ne=D.NEFile(data,name)
    chains=D._vb4_reloc_chains(ne)
    procs,unres,segs=D._vb4_find_procs(ne,chains=chains)
    wraps=D._vb4_find_wrapper_procs(ne,chains,segs,procs)
    ctx={"chains":chains,"seg_blobs":segs}
    c=collections.Counter()
    for p in procs+wraps:
        toks=D._vb4_decode_proc(segs[p["segment"]],p["start"],p["end"],runtime)
        if not toks: continue
        for t in toks:
            sem=D._vb4_semantic(t["token"]); ops=t["operands"]
            if not sem: continue
            kind=sem[0]
            if kind in ("call_vtable","call_this"):
                iid=D._vb4_iid_at(ctx,p,t,ops)
                vt=ops[1] if len(ops)>1 else None; argb=ops[0] if ops else None
                vt_calls[(hex(t["token"]),iid,vt,argb)]+=1
                iid_samples[iid].add(name); c[kind]+=1; c["vt_iid" if iid else "vt_noiid"]+=1
            elif kind in ("call","call_method"):
                method_vt[(hex(t["token"]),ops[1] if len(ops)>1 else None,ops[0] if ops else None)]+=1
                c[kind]+=1
            elif kind in ("load_member","store_member","load_this_member","store_this_member","push_member_addr"):
                member_off[(kind,ops[0] if ops else None)]+=1; c[kind]+=1
    per_sample[name]=dict(c)
    # named resources + iid resource contents
    nr=D._vb4_named_resources(ne)
    print(name,dict(c))
    for r in nr:
        if r["type_name"].upper().startswith("_IID_") or r["type_name"].upper()=="TYPELIB":
            blob=data[r["file_off"]:r["file_off"]+r["length"]]
            print("  res",r["type_name"],r["id_name"],"len",r["length"],"head",blob[:32].hex(),
                  guid_str(blob[:16]) if len(blob)>=16 else "")
print("\n== IID inventory ==")
by_iid=collections.Counter(); vt_by_iid=collections.defaultdict(collections.Counter)
for (tok,iid,vt,argb),n in vt_calls.items():
    by_iid[iid]+=n; vt_by_iid[iid][vt]+=n
for iid,n in by_iid.most_common():
    print(iid,n,"samples",sorted(iid_samples[iid]),"vt",sorted(vt_by_iid[iid].items()))
print("\n== method (no IID) vt ==")
mv=collections.Counter()
for (tok,vt,argb),n in method_vt.items(): mv[(tok,vt)]+=n
for k,n in sorted(mv.items()): print(k,n)
print("\n== member offsets top ==")
for k,n in member_off.most_common(40): print(k,n)
print("member distinct",len(member_off),"total",sum(member_off.values()))
json.dump({"per_sample":per_sample,
 "vt_calls":[[k[0],k[1],k[2],k[3],v] for k,v in vt_calls.items()],
 "method_vt":[[k[0],k[1],k[2],v] for k,v in method_vt.items()],
 "member_off":[[k[0],k[1],v] for k,v in member_off.items()]},
 open(os.path.join(HERE,"probe1.json"),"w"),indent=1)
