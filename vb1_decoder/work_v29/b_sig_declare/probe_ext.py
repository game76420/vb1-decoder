#!/usr/bin/env python3
"""探 ext w12 區塊: 指向 heap 模板/global_blob/seg3 何處, 內容形狀。
樣本只靜態分析不執行。用法 probe_ext.py <relpath> <ver>"""
import importlib.util, os, struct, sys, collections
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
import collect as C
s = importlib.util.spec_from_file_location("dec", os.path.join(ROOT, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)

rel, ver = sys.argv[1], int(sys.argv[2])
exe = os.path.join(ROOT, rel)
ne = DEC.NEFile(open(exe, "rb").read())
forms, project, blob, skipped = DEC._vb23_parse_forms(ne, ver)
tpls = DEC._vb28_heap_templates(blob)
print("blob len", len(blob), "templates", {k: [len(x) for x in v] for k, v in tpls.items()})
seg3 = ne.segment_bytes(ne.segments[2]) if len(ne.segments) >= 3 else b""
print("seg3 len", len(seg3), "segments", [(x["index"], x["length"]) for x in ne.segments])
proc_recs, ext_recs = DEC._vb23_scan_seg3_records(seg3, ver)
print("proc_recs", len(proc_recs), "ext_recs", len(ext_recs))
print("proc w10 set", sorted({w[10] for w in proc_recs.values()}))
print("ext w10 set", sorted({w[10] for w in ext_recs.values()}))
r = DEC.analyze(exe, os.path.join(ROOT, C.RT[ver]))
decl_by_desc = {}
for d in r.get("declares") or []:
    for o in d.get("desc_offs") or []:
        decl_by_desc[o] = d
for off in sorted(ext_recs):
    w = ext_recs[off]
    d = decl_by_desc.get(off) or {}
    print(f"\next@{off} {d.get('dll')} {d.get('name')} nargs={d.get('nargs')} "
          f"frame={d.get('frame_bytes')} ret={d.get('return_type')} "
          f"arg_types={[(a['type'],a['byval'],a['grade']) for a in d.get('arg_types') or []]} "
          f"transfer={[(a['type'],a['byval']) for a in d.get('arg_types_transfer') or []]} src={d.get('transfer_source')}")
    print(" words", [hex(x) for x in w])
    w12 = w[12]
    for label, data in (("seg3", seg3), ("blob", blob)):
        if 0 <= w12 < len(data):
            print(f" {label}[w12:w12+64]", data[w12:w12+64].hex(" "))
    for key, imgs in tpls.items():
        for img in imgs:
            if 0 <= w12 < len(img):
                print(f" tpl[{key} len={len(img)}][w12:w12+64]", img[w12:w12+64].hex(" "))
