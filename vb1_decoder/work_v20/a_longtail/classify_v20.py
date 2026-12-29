#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪 A：以 v11 handler 形狀模板分類 census 壞 token（唯讀）。"""
import collections, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "work_v11", "longtail"))
import vb1_decoder as D
import templates as T
from family_group import resolve_entry

census = json.load(open(os.path.join(HERE, "census_v19.json")))
handlers = {}
for ver in (2, 3):
    data = open(os.path.join(ROOT, f"work_v6/runtime/VBRUN{ver}00.DLL"), "rb").read()
    handlers[ver] = D.Vb23Handler(data, ver)

out = []
for e in census["tokens"]:
    ver, tok = e["ver"], int(e["token"], 16)
    h = handlers[ver]
    try:
        fam, mn, tier, note = T.classify(ver, h.code, tok)
    except Exception as ex:
        fam, mn, tier, note = "error", None, "?", repr(ex)
    body, entry = resolve_entry(h.code, tok)
    out.append(dict(ver=ver, token=e["token"], kind=e["kind"],
                    family_mnemonic=e["family_mnemonic"], occ=e["occ"],
                    samples=e["samples"], groups=e["groups"],
                    oplens=e["oplens"], operands=e["operands"],
                    prev=e["prev"], nxt=e["nxt"], contexts=e["contexts"],
                    template=fam, proposal=mn, tier=tier, note=note,
                    body=f"{body:04X}", entry=entry,
                    head=h.code[tok:tok+24].hex(" "),
                    body_head=h.code[body:body+24].hex(" "),
                    handler_oplen=h.operand_len(tok)))
json.dump(out, open(os.path.join(HERE, "classified.json"), "w"),
          ensure_ascii=False, indent=1)
agg = collections.Counter(); distinct = collections.Counter()
for e in out:
    k = (e["ver"], e["template"], e["tier"], e["proposal"])
    agg[k] += e["occ"]; distinct[k] += 1
for k, v in agg.most_common():
    print(k, "occ", v, "distinct", distinct[k])
print("--- unclassified/error top ---")
for e in [x for x in out if x["template"] in ("unclassified", "error")][:60]:
    print(e["ver"], e["token"], e["kind"], e["occ"], e["head"], e["note"],
          list(e["samples"].items())[:3])
