#!/usr/bin/env python3
"""v41C apply6: EXIT_BRANCH 落點程序尾時, 若程序內此前無任何
迴圈頭 (FOR_SETUP/FOR_VARIANT/WHILE_HEAD/DO_*_HEAD), Exit
For/Do 不可能, 種類必為 Exit Sub/Function (簽名 kind 證實),
不再 exit_ambiguous 降級。有迴圈頭者維持誠實降級。"""
src = open('vb1_decoder.py', encoding='utf-8').read()
old = '''            if tgt is not None and _epi and tgt >= min(_epi) - 2:
                # 第二十輪 C P3：落點程序尾，Exit 種類不可區分（R9 補洞）
                reasons["exit_ambiguous"] += 1
                stats["exit_ambiguous_downgraded"] += 1
            stmt_notes.append("Exit kind 0x3c（Exit For/Do 依目標推定）")
            return (f"Exit ' kind3c -> @{tgt:#x}"
                    if tgt is not None else "Exit")'''
new = '''            if tgt is not None and _epi and tgt >= min(_epi) - 2:
                # v41C: 此前無迴圈頭者 Exit For/Do 不可能，
                # 種類必為 Exit Sub/Function（簽名 kind）
                _prior = []
                for _i2 in insns:
                    if _i2 is insn:
                        break
                    _prior.append(_i2["mnemonic"] or "")
                _heads = sum(1 for _m2 in _prior if _m2.startswith(
                    ("FOR_SETUP", "FOR_VARIANT", "WHILE_HEAD",
                     "DO_WHILE_HEAD", "DO_HEAD")))
                _kind = (signature or {}).get("kind")
                if _heads == 0 and _kind in ("Sub", "Function"):
                    stats["exit_sub_proven"] += 1
                    return f"Exit {_kind}"
                # 第二十輪 C P3：落點程序尾，Exit 種類不可區分
                reasons["exit_ambiguous"] += 1
                stats["exit_ambiguous_downgraded"] += 1
            stmt_notes.append("Exit kind 0x3c（Exit For/Do 依目標推定）")
            return (f"Exit ' kind3c -> @{tgt:#x}"
                    if tgt is not None else "Exit")'''
assert src.count(old) == 1; src = src.replace(old, new)
open('vb1_decoder.py', 'w', encoding='utf-8').write(src)
print('ok')
