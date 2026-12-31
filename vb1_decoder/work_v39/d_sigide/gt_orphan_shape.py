#!/usr/bin/env python3
"""孤兒事件形狀推定 GT: frame4/8, form 模組?, 無呼叫, Sub。
對照組: 綁定事件 (真陽性型別) vs tile 證實一般程序 (假陽性)。"""
import collections, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "..", "..", "work_v38", "b_sig", "census_sig34.json")))
# form module: label base is form name? census proc has seg; module info absent.
# Use event presence in same seg as form-module proxy.
for frame_want in (4, 8, 16, 20):
    bound = collections.Counter(); general = collections.Counter()
    general_nocall = collections.Counter()
    for s in data:
        form_segs = {p["seg"] for p in s["debug"]["procs"] if p.get("event")}
        for p in s["debug"]["procs"]:
            w = p["words"]
            if len(w) < 8 or (w[7] >> 8) * 2 != frame_want:
                continue
            if (w[6] & 0xFF) != 1:
                continue
            types = tuple(x.get("type") for x in p["params"])
            if p.get("event"):
                bound[types] += 1
            elif p["sig"].get("param_desc_tile") and \
                    p["sig"].get("types_proven") and p["seg"] in form_segs:
                general[types] += 1
                if not p["sig"].get("call_nargs"):
                    general_nocall[types] += 1
    print("frame", frame_want, "bound", dict(bound))
    print("  general form-seg tile-proven", dict(general))
    print("  general nocall", dict(general_nocall))
