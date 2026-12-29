#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪 A patch 產生器：讀主程式 vb1_decoder.py + proposals.json，
產出副本 vb1_decoder_v20a.py 與 unified diff patch_v20a.diff。
不修改主程式。錨點皆 assert 恰出現一次。"""
import difflib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
src = open(os.path.join(ROOT, "vb1_decoder.py"), encoding="utf-8").read()
props = json.load(open(os.path.join(HERE, "proposals.json")))


def cat(mn):
    if mn.startswith(("LOAD_", "PUSH_")):
        return "LOAD"
    if mn.startswith("STORE_"):
        return "STORE"
    if mn.startswith(("CALL_", "ARG_FRAME")):
        return "CALL"
    if mn.startswith(("BOS", "BRANCH", "IF_", "FOR", "NEXT", "ON_ERROR")):
        return "BRANCH"
    if mn.endswith(("_STMT", "_GUESS")) or "PRINT" in mn:
        return "RUNTIME"
    return "EXPR"


vb2, vb3, ov2, ov3 = {}, {}, {}, {}
for p in props:
    if not p["mnemonic"] or p["tier"] not in ("A", "B"):
        continue
    tok = int(p["token"], 16)
    note = f"{p['mnemonic']}（第二十輪A {p['class']} Tier {p['tier']}：{p['evidence']}）"
    if p["ver"] == 2:
        vb2[tok] = p["mnemonic"]
        if p["oplen_override"]:
            ov2[tok] = p["oplen_override"]
    else:
        vb3[tok] = (cat(p["mnemonic"]), note)
        if p["oplen_override"]:
            ov3[tok] = p["oplen_override"]

block = ["# 第二十輪 A：全 92 支 unknown/family 長尾逐類攻（handler/thunk/",
         "# kind 入口/陣列尾形/desc 尾形/dispatch 定案證據；Tier B 為",
         "# *_GUESS 推定明標，step explicit 不計 restored；見",
         "# work_v20/a_longtail/report.md 與 proposals.json）",
         "VB2_LABELS.update({"]
for tok in sorted(vb2):
    block.append(f"    0x{tok:04X}: {vb2[tok]!r},")
block.append("})")
block.append("VB3_SEMANTICS.update({")
for tok in sorted(vb3):
    block.append(f"    0x{tok:04X}: {vb3[tok]!r},")
block.append("})")
if ov2:
    block.append(f"VB2_OVERRIDE.update({ov2!r})")
if ov3:
    block.append(f"VB3_OVERRIDE.update({ov3!r})")
block.append("")
label_block = "\n".join(block) + "\n"

STEP_BRANCHES = '''        elif m == "UBOUND_FN":
            _arr = pop("ubound")
            push(f"UBound({_arr})")
            stats["ubound_fn"] += 1
        elif m == "UBOUND_FN_DIM":
            _dim = pop("ubound_dim")
            _arr = pop("ubound")
            push(f"UBound({_arr}, {_dim})")
            stats["ubound_fn"] += 1
        elif m == "LCASE_FN":
            push(f"LCase$({pop('lcase')})", 2)
            stats["dispatch_string_fn"] += 1
        elif m == "KILL_STMT":
            return f"Kill {pop('kill')}"
        elif m == "NAME_STMT":
            _new, _old = pop("name_new"), pop("name_old")
            return f"Name {_old} As {_new}"
        elif m == "CHDRIVE_STMT":
            return f"ChDrive {pop('chdrive')}"
        elif m == "LOAD_VARIANT_DESC_B":
            pop("variant_desc_addr")
            push(desc_expr(m, ops[0] if ops else None), 3)
            stats["load_variant_desc"] += 1
        elif m == "FOR_LONG_SETUP_B":
            _limit, _start = pop("for_long"), pop("for_long")
            _var = desc_expr(m, ops[1] if len(ops) > 1 else None)
            stats["for_setup"] += 1
            return f"For {_var} = {_start} To {_limit}"
        elif m == "ON_ERROR_GOTO_B":
            tgt = ops[0] if ops else None
            stats["on_error"] += 1
            return (f"On Error GoTo @{tgt:#x}"
                    if tgt is not None else "On Error GoTo")
        elif m in ("VARIANT_BOOL", "LONG_TO_BOOL"):
            push(f"({pop('bool_coerce')} <> 0)")
            stats["bool_coerce"] += 1
        elif m == "PUSH_SINGLE_VALUE":
            push("single_const#", 2)
        elif m == "PUSH_SINGLE_INLINE_VALUE":
            _raw = struct.pack("<2H", *(ops + [0, 0])[:2])
            push(repr(struct.unpack("<f", _raw)[0]) + "#", 2)
        elif m == "PUSH_NULL_OBJECT":
            push("Nothing", 2)
        elif m in ("FIELD_ADDR", "CURRENCY_FROM_DOUBLE",
                   "CURRENCY_TO_DOUBLE"):
            stats["identity_modelled"] += 1
            return None
'''

GUESS_BRANCHES = '''            elif m == "PRINT_TAB_GUESS":
                _n = pop("print_tab_guess")
                _obj = (gfx or {}).get("obj", "?")
                return f"{_obj}.Print Tab({_n});"
            elif m == "PRINT_EMPTY_SEMI_GUESS":
                _obj = (gfx or {}).get("obj", "?")
                return f'{_obj}.Print "";'
            elif m in ("VARIANT_UNARY_GUESS", "FORMAT_VARIANT_GUESS",
                       "VARIANT_COERCE_GUESS", "TABLE_DISPATCH_GUESS",
                       "VARIANT_OP_GUESS", "ARG_FRAME_GUESS",
                       "OBJECT_RELEASE_GUESS", "ON_ERROR_GUESS",
                       "STACK_CLEANUP_GUESS"):
                stats["guess_identity"] += 1
            elif m == "LOAD_ARRAY_STRING_GUESS":
                _dim = ops[0] if ops and ops[0] <= 8 else 1
                _idx = [pop("array_idx_guess") for _ in range(_dim)]
                push(f"{desc_expr('ARRAY', ops[1] if len(ops) > 1 else None)}"
                     f"({', '.join(reversed(_idx))})", 2)
            elif m in ("CURRENCY_CMP_GUESS", "LONG_ADD_GUESS"):
                _b, _a = pop("guess_binop"), pop("guess_binop")
                push(f"({_a} ? {_b})", 2)
            elif m == "CURRENCY_OP_GUESS":
                stats["guess_identity"] += 1
            elif m == "OBJECT_ASSIGN_GUESS":
                _src = pop("object_assign_guess")
                _dst = pop("object_assign_guess")
                return f"Set {_dst} = {_src}"
            elif m == "MID_ASSIGN_GUESS":
                _src = pop("mid_assign_guess")
                return f"Mid$ assign guess = {_src}"
            elif m.startswith("DISPATCH_"):
                # dispatch 身分未定案：依命名後綴無從得知回傳寬度，
                # 推 placeholder 寬度 2 供後續渲染（Tier B 不計 restored）
                push("dispatch_guess()", 2)
'''


def replace_once(text, old, new, label):
    n = text.count(old)
    assert n == 1, f"錨點 {label} 出現 {n} 次"
    return text.replace(old, new)


out = src
out = replace_once(out, "VB2_BOS_RANGE = (0x4700, 0x4827)",
                   label_block + "VB2_BOS_RANGE = (0x4700, 0x4827)",
                   "label_block")
out = replace_once(out, '        elif m == "INSTR_FN":',
                   STEP_BRANCHES + '        elif m == "INSTR_FN":',
                   "step_branches")
out = replace_once(out, '            stats["tier_b_guess"] += 1',
                   GUESS_BRANCHES + '            stats["tier_b_guess"] += 1',
                   "guess_branches")
# 間接呼叫 kind 入口：以助記符判定（55B1/55BA/55B4、6298/629B/62A1）
out = replace_once(
    out, "elif tok in direct_tokens or tok == indirect_token:",
    'elif tok in direct_tokens or m == "CALL_PROC_C":', "indirect_step")
out = replace_once(
    out, "            if tok == indirect_token:\n"
         "                resolved = indirect_map.get((seg_idx, desc))",
    '            if m == "CALL_PROC_C":\n'
    "                resolved = indirect_map.get((seg_idx, desc))",
    "indirect_resolve")
# 陣列元素寬度：Single/Double/Currency/Long/String 為寬度 2
out = replace_once(
    out, '                 3 if "VARIANT" in m else 1)',
    '                 3 if "VARIANT" in m else\n'
    '                 2 if any(k in m for k in ("SINGLE", "DOUBLE",\n'
    '                          "CURRENCY", "LONG", "STRING", "DWORD"))\n'
    '                 else 1)', "array_width")
# Print Single/Double 項目
out = replace_once(
    out, '        elif m == "PRINT_ITEM":',
    '        elif m in ("PRINT_ITEM", "PRINT_ITEM_SINGLE",\n'
    '                   "PRINT_ITEM_DOUBLE"):', "print_item")
# Long 乘除/字串比較 binop
out = replace_once(
    out, '_VB23_BINOP_WIDTH.update({"LONG_OR": 2})',
    '_VB23_BINOP_WIDTH.update({"LONG_OR": 2})\n'
    '# 第二十輪 A：Long 乘除（farcall 目標+上下文）、字串比較 jcc 方向\n'
    '_VB23_BINOPS.update({"LONG_MUL": "*", "LONG_DIV": "\\\\",\n'
    '                     "STR_GE_CMP": ">=", "STR_LE_CMP": "<="})\n'
    '_VB23_BINOP_WIDTH.update({"LONG_MUL": 2, "LONG_DIV": 2})',
    "binops")

open(os.path.join(HERE, "vb1_decoder_v20a.py"), "w",
     encoding="utf-8").write(out)
diff = difflib.unified_diff(
    src.splitlines(keepends=True), out.splitlines(keepends=True),
    fromfile="vb1_decoder.py", tofile="vb1_decoder_v20a.py")
open(os.path.join(HERE, "patch_v20a.diff"), "w",
     encoding="utf-8").writelines(diff)
print(f"VB2 labels {len(vb2)} (override {len(ov2)}), "
      f"VB3 labels {len(vb3)} (override {len(ov3)})")
print("wrote vb1_decoder_v20a.py + patch_v20a.diff")
