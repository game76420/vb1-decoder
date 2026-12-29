#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪 A：handler 線性路徑簽名（跟隨無條件 jmp、記錄 call/jcc/far，
至 NEXT/ret/jmp_rm）。供整族聚類與已知 mnemonic 對照。唯讀靜態分析。"""
import collections, json, os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "work_v11", "longtail"))
import vb1_decoder as D
from family_group import resolve_entry
import templates as T

def path(code, tok, max_steps=40):
    """回傳 (events list, end_kind)。events 為正規化字串。"""
    pc, ev, seen = tok, [], set()
    for _ in range(max_steps):
        if pc < 0 or pc >= len(code) - 1 or pc in seen:
            ev.append(f"STOP@{pc:04X}"); break
        seen.add(pc)
        if code[pc:pc+4] == b"\x26\xad\xff\xe0":
            ev.append("NEXT"); break
        r = D._insn_len_vb2(code, pc)
        if r is None:
            ev.append(f"BAD@{pc:04X}:{code[pc]:02X}"); break
        ln, cls, det = r
        raw = code[pc:pc+ln]
        nxt = pc + ln
        if cls == "lodsw" and det == 0x26:
            ev.append("LODS")
        elif cls == "lodsb" and det == 0x26:
            ev.append("LODSB")
        elif cls in ("jmp", "jmp8"):
            tgt = nxt + det
            ev.append(f"JMP->{tgt:04X}")
            pc = tgt; continue
        elif cls == "call":
            tgt = nxt + det
            ev.append(f"CALL->{tgt:04X}")
            # dispatch helper 描述子 byte
            if tgt in T.HELPERS[2] or tgt in T.HELPERS[3]:
                b = code[nxt] if nxt < len(code) else 0
                rid = (b + 1) if b != 0xFF else (0x100 | code[nxt+1])
                ev.append(f"DISPATCH_ID{rid}")
                ev.append("STOP_DISPATCH"); break
        elif cls in ("farcall", "farjmp"):
            ev.append(f"FAR{cls}@{pc:04X}")
            if cls == "farjmp":
                break
        elif cls in ("ret", "ret_imm"):
            ev.append("RET"); break
        elif cls in ("jmp_rm", "call_rm"):
            ev.append(f"{cls.upper()}@{pc:04X}"); break
        elif cls == "mov_r16_imm":
            reg = raw[0] - 0xB8 if 0xB8 <= raw[0] <= 0xBF else -1
            ev.append(f"MOV_R{reg}={det:04X}")
        elif cls == "mov_r8_imm":
            ev.append(f"MOV_R8_{raw[0]-0xB0}={det:02X}")
        elif cls in ("inc_r", "dec_r") and det == 6:
            ev.append("INC_SI" if cls == "inc_r" else "DEC_SI")
        elif cls in ("add_si", "sub_si"):
            ev.append(f"{cls.upper()}{det}")
        elif cls == "push_r":
            ev.append(f"PUSH_R{det}")
        elif cls == "pop_r":
            ev.append(f"POP_R{det}")
        elif cls == "x87":
            ev.append(f"X87_{det[0]:02X}_{det[1]:02X}")
        elif cls == "push_rm":
            ev.append(f"PUSH_RM_{det:02X}")
        elif cls == "pop_rm":
            ev.append(f"POP_RM_{det:02X}")
        elif cls == "jcc8":
            ev.append(f"JCC{raw[0]:02X}->{nxt+struct.unpack_from('<b',code,pc+1)[0]:04X}")
        else:
            ev.append(f"{cls}:{raw.hex()}")
        pc = nxt
    return ev

def main():
    handlers = {}
    for ver in (2, 3):
        data = open(os.path.join(ROOT, f"work_v6/runtime/VBRUN{ver}00.DLL"), "rb").read()
        handlers[ver] = D.Vb23Handler(data, ver)
    classified = json.load(open(os.path.join(HERE, "classified.json")))
    out = []
    for e in classified:
        ver, tok = e["ver"], int(e["token"], 16)
        h = handlers[ver]
        ev = path(h.code, tok)
        body, entry = resolve_entry(h.code, tok)
        # 跨版同 token
        other = 5 - ver
        omn, _od, ofam = D.vb23_token_semantics(other, tok)
        out.append(dict(e, path=ev, other_mnemonic=omn, other_family=ofam,
                        other_head=handlers[other].code[tok:tok+16].hex(" ")))
    json.dump(out, open(os.path.join(HERE, "signed.json"), "w"),
              ensure_ascii=False, indent=1)
    # 已知 token 簽名 -> mnemonic 共識（同版）
    for ver in (2, 3):
        h = handlers[ver]
        known = {}
        toks = D.VB2_LABELS if ver == 2 else D.VB3_SEMANTICS
        for tok in toks:
            if tok >= len(h.code):
                continue
            mn, _d, fam = D.vb23_token_semantics(ver, tok)
            if not mn or fam:
                continue
            sig = " ".join(path(h.code, tok))
            known.setdefault(sig, collections.Counter())[mn] += 1
        hit = collections.Counter()
        for e in out:
            if e["ver"] != ver:
                continue
            sig = " ".join(e["path"])
            if sig in known:
                hit[(e["token"], e["occ"], tuple(known[sig].most_common(3)))] += 1
        print(f"VB{ver} exact-signature known matches:",
              sum(k[1] for k in hit), "occ,", len(hit), "distinct")
        for k in sorted(hit, key=lambda k: -k[1])[:40]:
            print(" ", k)
    # 跨版同 token 已知
    c = collections.Counter()
    for e in out:
        if e["other_mnemonic"] and not e["other_family"]:
            c[(e["ver"], e["other_mnemonic"])] += e["occ"]
    print("cross-version same-token known occ", sum(c.values()))
    for k, v in c.most_common(50):
        print(" ", k, v)
if __name__ == "__main__":
    main()
