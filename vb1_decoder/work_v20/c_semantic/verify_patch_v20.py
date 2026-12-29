#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""副本驗證 P1-P3：複製主程式套 patch，主 20 支 VB2/VB3 量化對照。
不改主檔；只靜態分析。產出 verify_patch_v20.json。"""
import os, sys, json, re, shutil
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(ROOT,"work_v9","structure"))
src=open(os.path.join(ROOT,"vb1_decoder.py"),encoding="utf-8").read()

# P1
old1='''        elif m.startswith("PUSH_SINGLE_CONST_"):
            bits = int(m.rsplit("_", 1)[1], 16)
            val = struct.unpack("<f", struct.pack("<I", bits))[0]
            push(repr(val) + "#", 2)'''
new1='''        elif m.startswith("PUSH_SINGLE_CONST_"):
            # 第二十輪 C：handler fild word cs:[bx]，後綴=(n+1)<<16|n，
            # 值為常數表 int16 n，非 IEEE float bits（見 patch_snippets_v20 P1）
            bits = int(m.rsplit("_", 1)[1], 16)
            _lo = bits & 0xFFFF
            if _lo >= 0x8000:
                _lo -= 0x10000
            if ((bits >> 16) & 0xFFFF) == _lo + 1:
                push(f"{_lo}#", 2)
            else:
                val = struct.unpack("<f", struct.pack("<I", bits))[0]
                push(repr(val) + "#", 2)'''
assert old1 in src; src=src.replace(old1,new1,1)

# P3: EXIT_BRANCH 落點程序尾降級（step closure 可見 insns）
old3='''        elif m.startswith("EXIT_BRANCH"):
            tgt = ops[-1] if ops else None
            stats["exit_branch"] += 1'''
new3='''        elif m.startswith("EXIT_BRANCH"):
            tgt = ops[-1] if ops else None
            stats["exit_branch"] += 1
            _epi = [i["off"] for i in insns if (i["mnemonic"] or "") in
                    ("PROC_EPILOGUE", "END_PROC")]
            if tgt is not None and _epi and tgt >= min(_epi) - 2:
                # 第二十輪 C P3：落點程序尾，Exit 種類不可區分（R9 補洞）
                reasons["exit_ambiguous"] += 1
                stats["exit_ambiguous_downgraded"] += 1'''
assert old3 in src; src=src.replace(old3,new3,1)

# P2: partial 判定前殘留守衛
old2='''        partial = sum(reasons.values()) > before
        if partial:
            stats["partial"] += 1
        else:
            stats["restored"] += 1'''
new2='''        if rendered_parts and sum(reasons.values()) == before:
            _resid = stack[prev_depth:]
            if len(_resid) >= 2 and not all(
                    x in ("0", "select_expr") or x.startswith("call:")
                    for x in _resid):
                # 第二十輪 C P2：運算元遺失守衛（見 patch_snippets_v20）
                reasons["expr_operand_lost"] += 1
                stmt_notes.append("expr_operand_lost，降 partial（第二十輪 C）")
                stats["expr_operand_lost_downgraded"] += 1
        partial = sum(reasons.values()) > before
        if partial:
            stats["partial"] += 1
        else:
            stats["restored"] += 1'''
assert old2 in src; src=src.replace(old2,new2,1)
open(os.path.join(HERE,"decoder_patched_v20.py"),"w",encoding="utf-8").write(src)

import decoder_patched_v20 as D
from common_v9 import VB23
base=json.load(open(os.path.join(HERE,"census_residual.json"),encoding="utf-8"))
out={}; denorm=re.compile(r'\d\.\d+e-4[0-9]#')
for ver,name,rel,blind in VB23:
    r=D.analyze(os.path.join(ROOT,rel), os.path.join(ROOT,f"work_v6/runtime/VBRUN{ver}00.DLL"))
    lines=[l for m in r["modules"] for ls in m["pseudo_basic"].values() for l in ls]
    out[name]={"version":ver,"restored_before":base[name]["restored"],
        "restored_after":r["totals"]["pseudo_restored"],
        "statements":r["totals"]["pseudo_statements"],
        "denormal_lines_after":sum(1 for l in lines if denorm.search(l)),
        "exit_ambig_restored_after":sum(1 for l in lines
            if re.search(r"Exit (For|Do)/Sub/Function",l) and "partial" not in l)}
    print(name,out[name])
json.dump(out,open(os.path.join(HERE,"verify_patch_v20.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
tb=sum(v["restored_before"] for v in out.values()); ta=sum(v["restored_after"] for v in out.values())
ts=sum(v["statements"] for v in out.values())
print(f"VB23 main20 restored {tb}/{ts} -> {ta}/{ts} delta {ta-tb}")
