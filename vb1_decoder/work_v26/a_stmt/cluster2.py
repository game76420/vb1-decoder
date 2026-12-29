#!/usr/bin/env python3
"""精簡聚類：未知/family/guess token 頻率 + 各 reason 形狀簽名。"""
import collections, json, sys
for path in sys.argv[1:]:
    d = json.load(open(path, encoding="utf-8"))
    stmts = [s for r in d for s in r["stmts"]]
    print("###", path, [r["name"] for r in d], "partial stmts", len(stmts))
    unk = collections.Counter(); fam = collections.Counter()
    guess = collections.Counter(); ex = {}
    for s in stmts:
        for tok, m, ops in s["insns"]:
            if m is None:
                unk[(s["ver"], tok, tuple(ops))] += 1
                ex.setdefault(("u", s["ver"], tok), s)
            elif "FAMILY" in m or m.endswith("_FAM"):
                fam[(s["ver"], tok, m)] += 1
                ex.setdefault(("f", s["ver"], tok), s)
            elif "GUESS" in m:
                guess[(s["ver"], tok, m)] += 1
                ex.setdefault(("g", s["ver"], tok), s)
    for label, c, tag in (("UNKNOWN token", unk, "u"),
                          ("FAMILY token", fam, "f"),
                          ("GUESS token", guess, "g")):
        print(f"-- {label} distinct={len(c)} total={sum(c.values())}")
        for k, v in c.most_common(30):
            ver, tok = k[0], k[1]
            s = ex[(tag, ver, tok)]
            print(" ", v, f"VB{ver}", hex(tok), k[2:], "|", s["sample"],
                  s["proc"], "|", str(s["parts"][:1])[:90],
                  "|", [x[1] for x in s["insns"]][:14])
    # reason 形狀簽名（mnemonic 序列，數字正規化）
    for reason in ("expr_operand_lost", "underflow:call_arg",
                   "underflow:field_base", "call_unresolved",
                   "call_indirect_unresolved",
                   "digit_method_receiver_lost", "bare_residual_unconsumed",
                   "underflow:binop", "bare_array_fragment"):
        sel = [s for s in stmts if (s.get("delta") or {}).get(reason)]
        if not sel:
            continue
        shapes = collections.Counter()
        sex = {}
        for s in sel:
            sig = tuple((x[1] or "UNK") for x in s["insns"])
            shapes[sig] += 1; sex.setdefault(sig, s)
        print(f"-- shape {reason} stmts={len(sel)} distinct={len(shapes)}")
        for sig, v in shapes.most_common(8):
            s = sex[sig]
            print(" ", v, s["sample"], s["proc"], "|",
                  str(s["parts"][:1])[:100], "| resid",
                  str(s.get("resid"))[:120], "|", list(sig)[:16])
