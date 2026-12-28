#!/usr/bin/env python3
"""家族/未知 token handler 型態分類（靜態）。
特徵：descriptor 前綴字（tok-2）、handler 首 bytes、mov ax,imm 入口、
與已知 token handler 的共同後綴長度、call/jmp 目標、NEXT 距離。
輸出 classify_tokens.json/txt。只靜態分析，不執行樣本/runtime。
"""
import collections, importlib.util, json, pathlib, struct
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]; WORK6 = ROOT / "work_v6"
spec = importlib.util.spec_from_file_location("dec", ROOT / "vb1_decoder.py")
dec = importlib.util.module_from_spec(spec); spec.loader.exec_module(dec)
import handler_dump as hd

def token_counts(version):
    sources = json.loads((WORK6 / "samples/sources.json").read_text())
    runtime = WORK6 / "runtime" / ("VBRUN200.DLL" if version == 2 else "VBRUN300.DLL")
    cnt = collections.Counter(); meta = {}
    for s in sources[f"vb{version}"]:
        rep = dec.analyze(str(WORK6 / s["dir"] / s["main_exe"]),
                          runtime_path=str(runtime))
        for mod in rep["modules"]:
            for proc in mod["procs"]:
                for i in proc["instructions"]:
                    cnt[i["token"]] += 1
                    meta[i["token"]] = (i["mnemonic"], bool(i.get("family")),
                                        len(i["operands"]))
    return cnt, meta

def features(code, tok):
    b = code[tok:tok+48]
    desc = struct.unpack_from("<H", code, tok-2)[0] if tok >= 2 else None
    f = {"desc_prefix": desc, "head": b[:16].hex(" ")}
    if b[:1] == b"\xb8":
        f["mov_ax_imm"] = struct.unpack_from("<H", b, 1)[0]
    # NEXT 距離
    idx = b.find(b"\x26\xad\xff\xe0")
    f["next_at"] = idx if idx >= 0 else None
    # 首個 call/jmp rel16 目標（粗掃前 24 bytes 的 e8/e9）
    for j in range(min(24, len(b)-2)):
        if b[j] in (0xE8, 0xE9):
            rel = struct.unpack_from("<h", b, j+1)[0]
            f.setdefault("call_jmp", []).append(
                [j, "call" if b[j] == 0xE8 else "jmp", tok+j+3+rel])
            break
    return f

def main():
    out = {}
    for version in (2, 3):
        code, seg = hd.interp_code(version)
        cnt, meta = token_counts(version)
        known = {t: m for t, (m, fam, _) in meta.items() if m and not fam}
        rows = []
        for tok, c in cnt.most_common():
            m, fam, nops = meta[tok]
            if m and not fam:
                continue
            f = features(code, tok)
            # 與已知 handler 共同前綴（入口即同一核心或 descriptor 變體）
            best = (0, None, None)
            for kt, km in known.items():
                kb = code[kt:kt+48]; b = code[tok:tok+48]
                n = 0
                while n < 48 and b[n] == kb[n]:
                    n += 1
                if n > best[0]:
                    best = (n, kt, km)
            # tok+3 是否已知入口（mov ax,imm descriptor 入口）
            plus3 = known.get(tok+3)
            rows.append({"token": tok, "count": c, "mnemonic": m,
                         "family": fam, "n_operands": nops, **f,
                         "common_prefix_len": best[0],
                         "common_prefix_known": [best[1], best[2]],
                         "tok_plus3_known": plus3})
        out[f"vb{version}"] = {
            "distinct_total": len(cnt),
            "distinct_precise": len(known),
            "distinct_family_unknown": len(rows),
            "family_unknown_hits": sum(r["count"] for r in rows),
            "rows": rows}
        print(f"VB{version}: distinct={len(cnt)} precise={len(known)} "
              f"fam/unk distinct={len(rows)} hits={sum(r['count'] for r in rows)}")
        # 型態彙總
        pat = collections.Counter()
        for r in rows:
            if r.get("mov_ax_imm") is not None and r["next_at"] == 3:
                k = "mov_ax_imm;NEXT (descriptor/type)"
            elif r.get("mov_ax_imm") is not None:
                k = "mov_ax_imm;core"
            elif r["common_prefix_len"] >= 12:
                k = "handler同已知核心(前綴>=12)"
            elif r.get("call_jmp"):
                k = f"首call/jmp->{r['call_jmp'][0][2]:#x}" if False else "call/jmp型"
            else:
                k = "其他"
            pat[k] += r["count"]
            r["pattern"] = k
        print("  patterns(hits):", dict(pat.most_common()))
        for r in rows[:45]:
            print(f"  {r['token']:#06x} x{r['count']} {r['mnemonic']} "
                  f"desc={r['desc_prefix']:#06x} ops={r['n_operands']} "
                  f"head={r['head']} next@{r['next_at']} "
                  f"common={r['common_prefix_len']}->{r['common_prefix_known']} "
                  f"calljmp={r.get('call_jmp')}")
    (HERE / "classify_tokens.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
