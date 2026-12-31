#!/usr/bin/env python3
# v41 B probe4: SLTG raw strings + runtime name-offset references
import collections, os, re, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
SAMPLES=[("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE")]
for name,rel in SAMPLES:
    data=open(os.path.join(ROOT,rel),"rb").read(); ne=D.NEFile(data,name)
    for r in D._vb4_named_resources(ne):
        if r["type_name"].upper()!="TYPELIB": continue
        blob=data[r["file_off"]:r["file_off"]+r["length"]]
        print(f"== {name} TYPELIB id={r['id_name']} len={len(blob)} head={blob[:64].hex()}")
        strs=[(m.start(),m.group().decode()) for m in re.finditer(rb"[ -~]{3,}",blob)]
        print(" strings:",strs)
# runtime: u16 refs to seg50 name offsets
rt=open(os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL"),"rb").read()
ne=D.NEFile(rt,"VB40016")
seg50=[s for s in ne.segments if s["index"]==50][0]; b50=ne.segment_bytes(seg50)
names={}
for m in re.finditer(rb"[A-Za-z][A-Za-z0-9_]{2,}",b50):
    if m.start()<0x1400: names[m.start()]=m.group().decode()
print("seg50 names<0x1400",len(names))
for seg in ne.segments:
    blob=ne.segment_bytes(seg)
    hits=collections.Counter()
    for i in range(0,len(blob)-1,2):
        v=struct.unpack_from("<H",blob,i)[0]
        if v in names: hits[v]+=1
    if hits:
        print(f"seg{seg['index']} u16 nameoff refs total={sum(hits.values())} distinct={len(hits)}",
              [(hex(k),names[k],v) for k,v in hits.most_common(10)])
# hexdump binary gaps in seg50
for a,b in [(0x370,0x420),(0xdd0,0xe60),(0x1380,0x1440)]:
    print(f"-- seg50 {a:#x}..{b:#x}")
    for i in range(a,b,16):
        chunk=b50[i:i+16]
        print(f"{i:05x} {' '.join(f'{x:02x}' for x in chunk):48s} {''.join(chr(x) if 32<=x<127 else '.' for x in chunk)}")
