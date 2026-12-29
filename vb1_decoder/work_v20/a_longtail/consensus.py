#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪 A：dispatch id / runtime al / far stub 共識盤點。唯讀。"""
import collections, json, os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "work_v11", "longtail"))
import vb1_decoder as D
import templates as T

handlers = {}
for ver in (2, 3):
    data = open(os.path.join(ROOT, f"work_v6/runtime/VBRUN{ver}00.DLL"), "rb").read()
    handlers[ver] = D.Vb23Handler(data, ver)

def known_tokens(ver):
    toks = D.VB2_LABELS if ver == 2 else D.VB3_SEMANTICS
    for tok in toks:
        mn, _d, fam = D.vb23_token_semantics(ver, tok)
        if mn and not fam:
            yield tok, mn

# dispatch id -> mnemonic (both versions pooled: id table shared)
by_id = collections.defaultdict(collections.Counter)
by_id_ret = collections.defaultdict(collections.Counter)
for ver in (2, 3):
    h = handlers[ver]
    for tok, mn in known_tokens(ver):
        dc = T.dispatch_call(ver, h.code, tok, window=24)
        if dc and dc[0] - tok <= 20:
            by_id[dc[2]][mn] += 1
            by_id_ret[(dc[2], dc[3])][mn] += 1
print("== dispatch id consensus (known labels) ==")
for rid in sorted(by_id):
    print(rid, by_id[rid].most_common(6))
print("== bad tokens dispatch ==")
signed = json.load(open(os.path.join(HERE, "signed.json")))
agg = collections.Counter()
for e in signed:
    ver, tok = e["ver"], int(e["token"], 16)
    dc = T.dispatch_call(ver, handlers[ver].code, tok, window=24)
    if dc and dc[0] - tok <= 20 and b"\xeb" not in handlers[ver].code[tok:dc[0]]:
        agg[(dc[2], dc[3])] += e["occ"]
for k, v in agg.most_common():
    print(k, "occ", v, "known", (by_id_ret[k].most_common(4) if k in by_id_ret else by_id[k[0]].most_common(4) if k[0] in by_id else []))
