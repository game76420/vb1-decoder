#!/usr/bin/env python3
"""w12 引數區塊內容探針（靜態，不執行樣本）。
dump ext 描述子 w12/w13 指向的 id2 global_blob / heap 模板位元組，
與已知 Declare 名稱對照，找逐引數型別碼。"""
import importlib.util, os, struct, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
spec = importlib.util.spec_from_file_location(
    "dec", os.path.join(ROOT, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)

def probe(rel, ver):
    exe = os.path.join(ROOT, rel)
    data = open(exe, "rb").read()
    ne = DEC.NEFile(data, os.path.basename(exe))
    forms, project, blob, skipped = DEC._vb23_parse_forms(ne, ver)
    pool = DEC._vb23_parse_declare_pool(blob)
    seg3 = ne.segment_bytes(ne.segments[2])
    proc_recs, ext_recs = DEC._vb23_scan_seg3_records(seg3, ver)
    print(f"== {rel} ver{ver} blob={len(blob) if blob else 0} "
          f"ext={len(ext_recs)} proc={len(proc_recs)}")
    if not pool:
        print(" no pool"); return
    ps = pool["pool_start"]
    sym_name, sym_dll = {}, {}
    for r in pool["records"]:
        s = 90 + r["off"] - ps
        sym_name[s] = r["name"]
        if r["is_dll"]:
            sym_dll[s] = r["name"]
    tpls = DEC._vb28_heap_templates(blob)
    print(" tpl keys", sorted(tpls)[:20], "counts",
          {k: len(v) for k, v in list(sorted(tpls.items()))[:10]})
    for off, w in sorted(ext_recs.items()):
        name = sym_name.get(w[23], "?")
        dll = sym_dll.get(w[20], "?")
        print(f"ext@{off} {dll}!{name} w={w}")
        # w12/w13 as blob offsets
        for tag, o in (("w12", w[12]), ("w13", w[13])):
            if blob and 0 <= o < len(blob):
                print(f"  {tag}={o} blob[{o}:{o+64}]="
                      f"{blob[o:o+64].hex(' ')}")
        # template for w10, dump at w12 within template image
        imgs = tpls.get(w[10], [])
        for img in imgs[:1]:
            print(f"  tpl w10={w[10]} len={len(img)} "
                  f"img[w12:w12+64]={img[w[12]:w[12]+64].hex(' ')}")
            print(f"  tpl head64={img[:64].hex(' ')}")

if __name__ == "__main__":
    probe(sys.argv[1], int(sys.argv[2]))
