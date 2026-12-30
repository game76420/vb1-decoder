#!/usr/bin/env python3
"""v35 B 普查: sig34 程序(描述子words/簽名/存取/模板) + declare99
(ext全words/w12區塊內容/池記錄)。靜態不執行。
用法 census_v35.py <decoder> <out.json>"""
import collections, importlib.util, json, os, struct, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v22"))
sys.path.insert(0, os.path.join(ROOT, "work_v25", "e_blind"))
import collect as C
from collect147 import plan147
from quant_v25 import plan206
DEC = None
def load(p):
    s = importlib.util.spec_from_file_location("dec_mod", p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m
def init(dec):
    global DEC; DEC = load(dec)

def one(item):
    name, rel, ver, grp, in_sig, in_decl = item
    exe = os.path.join(ROOT, rel)
    try:
        r = DEC.analyze(exe, os.path.join(ROOT, C.RT[ver]))
    except Exception as e:
        return dict(name=name, error=repr(e))
    data = open(exe, "rb").read()
    ne = DEC.NEFile(data, os.path.basename(exe))
    try:
        _f, _p, blob, _s = DEC._vb23_parse_forms(ne, ver)
    except Exception:
        blob = b""
    tpls = DEC._vb28_heap_templates(blob)
    tpl_words = {}
    for k, imgs in tpls.items():
        img = imgs[0]
        tpl_words[str(k)] = [struct.unpack_from("<h", img, i)[0]
                             for i in range(0, len(img) - 1, 2)]
    procs = []
    if in_sig:
        for mod in r.get("modules", []):
            shared = collections.Counter()
            for pr in mod.get("procs", []):
                shared.update({i["operands"][0]
                               for i in pr.get("instructions", [])
                               if i.get("mnemonic")
                               and "LOCAL" in i["mnemonic"]
                               and i.get("operands")
                               and i["operands"][0] < 0x8000})
            for pr in mod.get("procs", []):
                sg = pr.get("signature") or {}
                words = (pr.get("descriptor") or {}).get("words") or []
                ins = pr.get("instructions", [])
                ops_uniq = sorted({i["operands"][0] for i in ins
                                   if i.get("mnemonic")
                                   and "LOCAL" in i["mnemonic"]
                                   and i.get("operands")
                                   and i["operands"][0] < 0x8000
                                   and shared.get(i["operands"][0], 0) == 1})
                full = bool(sg.get("kind_proven")
                            and sg.get("nparam_proven")
                            and sg.get("types_proven")
                            and (sg.get("kind") == "Sub"
                                 or sg.get("return_type")))
                procs.append(dict(
                    sample=name, ver=ver, mod=mod.get("name"),
                    seg=mod.get("segment"), name=pr.get("name"),
                    desc=pr.get("desc"),
                    event=(pr.get("event") or {}).get("event"),
                    full=full, kind=sg.get("kind"),
                    ret=sg.get("return_type"),
                    nparam=sg.get("nparam"),
                    kp=bool(sg.get("kind_proven")),
                    np=bool(sg.get("nparam_proven")),
                    tp=bool(sg.get("types_proven")),
                    tile=bool(sg.get("param_desc_tile")),
                    scan=bool(sg.get("param_desc_scan")),
                    frame=(words[7] >> 8) * 2 if len(words) > 7 else None,
                    w10=words[10] if len(words) > 10 else None,
                    words=words,
                    types=[p.get("type") for p in sg.get("params", [])],
                    byref=[p.get("byref") for p in sg.get("params", [])],
                    proven=[bool(p.get("proven"))
                            for p in sg.get("params", [])],
                    frame_offsets=[p.get("frame_offset")
                                   for p in sg.get("params", [])],
                    call_nargs=sg.get("call_nargs"),
                    comb=bool(sg.get("complete_combined_inferred")),
                    types_comb=sg.get("types_combined_inferred"),
                    types_caller=sg.get("types_caller_inferred"),
                    types_event=sg.get("types_event_shape_inferred"),
                    types_v27=sg.get("types_inferred"),
                    ops_uniq=ops_uniq,
                    mn=[i.get("mnemonic") or "" for i in ins],
                    operands=[i.get("operands") for i in ins]))
    decls = []
    if in_decl:
        # ext 全 words + w12 區塊 (模板 w10 影像內 w12 起 160B)
        seg3 = ne.segment_bytes(ne.segments[2]) if len(ne.segments) >= 3 else b""
        _pr, ext_recs = DEC._vb23_scan_seg3_records(seg3, ver)
        ext_words = {str(o): w for o, w in ext_recs.items()}
        w12_blocks = {}
        for o, w in ext_recs.items():
            imgs = tpls.get(w[10]) or []
            if imgs and w[12] < len(imgs[0]):
                w12_blocks[str(o)] = imgs[0][w[12]:w[12] + 192].hex()
        for d in r.get("declares", []):
            decls.append(dict(
                name=d.get("name"), dll=d.get("dll"),
                nargs=d.get("nargs"), calls=d.get("call_sites"),
                ret=d.get("return_type"),
                typed=bool(d.get("signature_typed_complete")),
                strict=bool(d.get("signature_typed_complete_strict")),
                transfer=bool(d.get("signature_typed_complete_transfer")),
                transfer_source=d.get("transfer_source"),
                alias_inferred=d.get("alias_inferred_vb_name"),
                arg_types=[dict(type=a.get("type"), byval=a.get("byval"),
                                grade=a.get("grade"), width=a.get("width"),
                                kinds=a.get("kinds"),
                                string_actual=a.get("string_actual"))
                           for a in d.get("arg_types", [])],
                transfer_types=[a.get("type")
                                for a in d.get("arg_types_transfer", [])],
                desc_off=d.get("desc_off"), desc_offs=d.get("desc_offs")))
        pool = r.get("declare_pool") or {}
        pool_recs = pool.get("records") or []
        pool_start = pool.get("pool_start")
        # 池前後原始 bytes (Alias 第二名欄查證: 池外鄰近字串)
        blob_hex = blob.hex() if len(blob) <= 262144 else None
    else:
        ext_words, w12_blocks, pool_recs, pool_start, blob_hex = {}, {}, [], None, None
    return dict(name=name, rel=rel, ver=ver, in_sig=in_sig,
                in_decl=in_decl, procs=procs, tpl_words=tpl_words,
                declares=decls, ext_words=ext_words,
                w12_blocks=w12_blocks, pool_recs=pool_recs,
                pool_start=pool_start, blob_hex=blob_hex,
                totals={k: v for k, v in (r.get("totals") or {}).items()
                        if isinstance(v, (int, float))})

def main():
    dec = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    if not os.path.isfile(dec) or not dec.endswith(".py"):
        raise SystemExit(f"decoder not a .py file: {dec}")
    load(dec)
    sig = {p[1]: p for p in plan206()
           if p[3] in ("main31", "v22blind21") and p[2] in (2, 3)}
    decl = {p[1]: p for p in plan147() if p[2] in (2, 3)}
    items = []
    for rel in sorted(set(sig) | set(decl)):
        p = sig.get(rel) or decl[rel]
        items.append((p[0], p[1], p[2], p[3], rel in sig, rel in decl))
    print("samples", len(items), flush=True)
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        rows = pool.map(one, items)
    json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    procs = [p for r in rows for p in r.get("procs", [])]
    decls = [d for r in rows for d in r.get("declares", [])]
    print("procs", len(procs), "inc", sum(1 for p in procs if not p["full"]),
          "declares", len(decls), "typed", sum(d["typed"] for d in decls),
          "errors", [r["name"] for r in rows if "error" in r])

if __name__ == "__main__":
    main()
