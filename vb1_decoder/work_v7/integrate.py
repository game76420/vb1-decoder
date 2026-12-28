#!/usr/bin/env python3
"""第七輪整合：把 work_v7 三線證實修法套入 vb1_decoder.py。
備份在 work_v7/backup_v6/。只做文字替換與區塊拼接，可重跑檢查。"""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
p = ROOT / "vb1_decoder.py"
s = p.read_text(encoding="utf-8")
orig = s

def rep(old, new, cnt=1):
    global s
    assert old in s, f"找不到: {old[:80]!r}"
    s = s.replace(old, new, cnt)

# ---- 檔頭與第六輪註解更新 ----
rep("VB1/VB2/VB3 萬用解碼器第六輪（Visual Basic 1.0/2.0/3.0 p-code\n"
    "disassembler / decompiler；VB2/VB3 支援見 README 第六輪）",
    "VB1/VB2/VB3 萬用解碼器第七輪（Visual Basic 1.0/2.0/3.0 p-code\n"
    "disassembler / decompiler；VB2/VB3 支援見 README 第六、七輪）")

# ---- VB2 標籤修正（handler 定案）----
vb2_renames = [
    ("204: 'LOAD_ARRAY_ELEM'", "204: 'STORE_ARRAY_ELEM'"),      # 00CC pop [bx]
    ("11740: 'LOAD_GLOBAL_STRING_VAR'", "11740: 'STORE_GLOBAL_STRING'"),
    ("11743: 'LOAD_GLOBAL_STRING_VAR_B'", "11743: 'STORE_GLOBAL_STRING_B'"),
    ("14387: 'CMP_LE_INT'", "14387: 'CMP_GT_INT'"),            # 方向修正
    ("14406: 'CMP_GE_INT'", "14406: 'CMP_LT_INT_B'"),
    ("18601: 'GET_PROP_DESC_B'", "18601: 'RESOLVE_PROP_DESC_B'"),
    ("18613: 'GET_PROP_DESC'", "18613: 'RESOLVE_PROP_DESC'"),
    ("19037: 'PROP_DISPATCH_8'", "19037: 'GET_PROP_DISPATCH'"),  # 取值
    ("19142: 'PROP_DISPATCH_C'", "19142: 'SET_PROP_DISPATCH'"),  # 設定
]
for a, b in vb2_renames:
    rep(a, b)

# ---- VB3 語意修正 ----
vb3_renames = [
    ("106: ('CALL', 'CALL_DESC4_B')",
     "106: ('LOAD', 'LOAD_ARRAY_ELEM_B（全域陣列元素 load）')"),
    ("126: ('CALL', 'CALL_DESC4_H（operand [0001][desc]，推定）')",
     "126: ('LOAD', 'LOAD_ARRAY_ELEM_C（陣列元素 load）')"),
    ("204: ('CALL', 'CALL_DESC4_A（operand [desc][desc]）')",
     "204: ('STORE', 'STORE_ARRAY_ELEM（全域陣列元素 store）')"),
    ("586: ('CALL', 'CALL_DESC4_F')",
     "586: ('STORE', 'STORE_ARRAY_SINGLE_ELEM（fstps [bx]）')"),
    ("1061: ('CALL', 'CALL_DESC4_G')",
     "1061: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR（元素位址 far ptr）')"),
    ("1153: ('CALL', 'CALL_DESC4_E')",
     "1153: ('LOAD', 'LOAD_ARRAY_ELEM_RT_B（字串/Variant 元素 load，型別未定案）')"),
    ("1295: ('CALL', 'CALL_DESC4_D')",
     "1295: ('LOAD', 'LOAD_ARRAY_ELEM_RT（型別分派元素 load，型別未定案）')"),
    ("1545: ('CALL', 'CALL_DESC4_C')",
     "1545: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（Variant 元素 load）')"),
    ("12186: ('LOAD', 'LOAD_ARRAY_ELEM（desc，推定）')",
     "12186: ('STORE', 'STORE_DESC_VAR（描述子字串/Variant 存入）')"),
    ("12852: ('LOAD', 'LOAD_ARRAY_ELEM_B（推定）')",
     "12852: ('LOAD', 'LOAD_DESC_REF（描述子參照載入）')"),
    ("14183: ('PUSH', 'PUSH_浮點/描述字 78/69/86（推定）')",
     "14183: ('TYPE', 'TYPE_DESC_78（型別描述字 identity）')"),
    ("14186: ('PUSH', 'PUSH_浮點變體（推定）')",
     "14186: ('TYPE', 'TYPE_DESC_69（型別描述字 identity）')"),
    ("14189: ('PUSH', 'PUSH_浮點變體（推定）')",
     "14189: ('TYPE', 'TYPE_DESC_86（型別描述字 identity）')"),
    ("15223: ('ARITH', '浮點運算變體（推定）')",
     "15223: ('ARITH', 'FSUBR_SINGLE（fsubrp）')"),
    ("17149: ('COERCE', 'VARIANT_CMP（推定）')",
     "17149: ('COERCE', 'VARIANT_AND（Variant And）')"),
    ("19043: ('STORE', 'COERCE_ONLY（call 49EE 後 NEXT）')",
     "19043: ('LOAD', 'RESOLVE_PROP_DESC（屬性參照解析，kind 0x11）')"),
    ("19465: ('STORE', 'STORE_DESC_B')",
     "19465: ('LOAD', 'GET_PROP_DESC_B（屬性取值，kind 0x11 dispatch 8）')"),
    ("19570: ('STORE', 'STORE_DESC（型別轉換後存入）')",
     "19570: ('STORE', 'SET_PROP_DESC（屬性設定，kind 0x12 dispatch 0x0C）')"),
    ("25255: ('MARK', 'STMT_MARK_DESC_C（推定）')",
     "25255: ('CALL', 'CALL_PROC_C（間接呼叫，operand=[nargs,slot]）')"),
    ("25309: ('MARK', 'STMT_MARK_DESC_B（描述字 23h，推定）')",
     "25309: ('CALL', 'CALL_PROC（直呼叫 A，operand=[nargs,desc]）')"),
    ("25312: ('MARK', 'STMT_MARK_DESC（operand [0][desc]，推定）')",
     "25312: ('CALL', 'CALL_PROC_B（直呼叫 B，operand=[nargs,desc]）')"),
]
for a, b in vb3_renames:
    rep(a, b)
# VB3 00E0 陣列 store 補標籤（第六輪未知 42 次）
rep("VB3_SEMANTICS = {106:", "VB3_SEMANTICS = {224: ('STORE', 'STORE_ARRAY_ELEM_B（陣列元素 store）'),\n 106:")

# ---- 第六輪整合註解 -> 第七輪口徑 ----
rep("""# 誠實邊界：程序名/變數名本體不在 exe 內（seg3 無字串、id2 無程序名），
# 直接還原率 0%；程序顯示名為「模組標籤_Proc序號」推定，模組↔表單
# 對應僅在 code segment 數與表單數相等時依順序推定並明標。
# 完成度七元件權重同 VB1，分母定義見 README 第六輪；描述子/呼叫
# 元件只計真對應（VB2 CALL_PROC operand 對到 seg3 程序描述子者計
# 「推定名對應」，程序名直接還原仍 0），不以推定名冒充原名。""",
    """# 第七輪整合（2026-12-28）：描述子身分/真名分開報、真呼叫分母修正
# （第六輪 VB3 CALL_DESC4 實為陣列存取）、事件參照命名、Declare 池
# 解析、偽 Basic handler 角色修正。證據 work_v7/{descriptor,calls,
# pseudo}/report.md。
# 誠實邊界：程序名/變數名本體不在 exe 內（seg3 無字串、id2 無程序名），
# 直接還原率 0%；事件處理器以「控制項真名_事件推定名」命名（參照
# 證實、事件名推定），其餘程序為模組+序號推定；模組↔表單由事件
# 參照投票證實，無票模組標全域/BAS 推定。完成度七元件權重同 VB1，
# 分母定義見 README 第七輪；描述子元件計身分對應並另報真名率，
# 不以身分名冒充原名。""")
rep("""VB2_CALL_TOKENS = {0x55F6, 0x55F9, 0x55C0}   # CALL_PROC 家族
VB3_CALL_TOKENS = {0x00CC, 0x006A, 0x0609, 0x050F, 0x0481, 0x024A,
                   0x0425, 0x007E}            # CALL_DESC4 家族""",
    """VB2_CALL_TOKENS = {0x55F6, 0x55F9, 0x55C0}   # 真呼叫（直A/直B/間接）
VB3_CALL_TOKENS = {0x62DD, 0x62E0, 0x62A7}   # 真呼叫（第六輪誤把陣列
# 家族 {00CC,006A,0609,050F,0481,024A,0425,007E} 當呼叫，本輪修正）""")

# ---- 區塊拼接：seg3/forms/declare/classify ----
seg3_snippet = (HERE / "snippet_seg3.py").read_text(encoding="utf-8")
start = s.index("def _vb23_declare_strings")
end = s.index("def _vb23_decode_segment")
s = s[:start] + seg3_snippet + "\n\n" + s[end:]

# ---- 區塊拼接：偽 Basic ----
pseudo_snippet = (HERE / "snippet_pseudo.py").read_text(encoding="utf-8")
start = s.index("# --- 偽 Basic 渲染")
end = s.index("def analyze_vb23")
s = s[:start] + pseudo_snippet + "\n\n" + s[end:]

# ---- 區塊拼接：analyze_vb23 ----
analyze_snippet = (HERE / "snippet_analyze.py").read_text(encoding="utf-8")
start = s.index("def analyze_vb23")
end = s.index("\ndef main(")
s = s[:start] + analyze_snippet + s[end + 1:]

# ---- render_text / render_pseudo VB2/VB3 文字更新 ----
rep("""            f"程序名直接還原 {t.get('proc_name_direct', 0)}"
            f"/{t.get('proc_name_total', 0)}（0%：名稱本體不在 exe 內，"
            "程序名為模組+序號推定，非原名）")""",
    """            f"程序名直接還原 {t.get('proc_name_direct', 0)}"
            f"/{t.get('proc_name_total', 0)}（0%：名稱本體不在 exe 內；"
            f"事件處理器真名_事件推定名 {t.get('events_named_control', 0)}"
            f"/{t.get('events_total', 0)}，其餘模組+序號推定）")
        lines.append(
            f"描述子身分對應 {t.get('slot_identity', 0)}/{t.get('slot_ops', 0)}"
            f"，真名對應 {t.get('slot_true_named', 0)}/{t.get('slot_ops', 0)}"
            f"；真呼叫直 {t.get('calls_direct', 0)}"
            f"（程序 {t.get('calls_proc_target', 0)}+外部 "
            f"{t.get('calls_ext_target', 0)}）/間接 {t.get('calls_indirect', 0)}"
            f"；陣列存取 {t.get('array_access', 0)}（非呼叫）")
        lines.append(
            f"表單 caption {t.get('form_caption', 0)}/{t.get('forms', 0)}"
            f"、幾何 {t.get('form_geometry', 0)}/{t.get('forms', 0)}"
            f"；控制項記錄 {t.get('control_records', 0)}"
            f"/{t.get('control_count_total', 0)}"
            f"；Declare 函式 {t.get('declare_functions', 0)}"
            f"、外部描述子 {t.get('ext_descriptors', 0)}"
            f"、link=w23 對應 {t.get('declare_link_matched', 0)}")""")
rep("""            ctls = [c for c in form.get("controls") or [] if c]
            lines.append(f"  表單 {form.get('name')}（RCDATA id"
                         f"{form.get('rcdata_id')}，控制項 {len(ctls)}）: "
                         + ", ".join(ctls[:20]))""",
    """            ctls = [c for c in form.get("controls") or [] if c]
            lines.append(f"  表單 {form.get('name')}（RCDATA id"
                         f"{form.get('rcdata_id')}，控制項 {len(ctls)}"
                         f"，caption={form.get('caption')!r}"
                         f"，幾何={form.get('geometry')}）: "
                         + ", ".join(ctls[:20]))
            for e in (form.get("events") or [])[:30]:
                lines.append(
                    f"    事件 seg{e['seg']} Proc{e['proc_index']} <- "
                    f"{e.get('control') or '（選單/未對名）'}"
                    f"_{e['event']}（推定，caption={e.get('caption')!r}）")""")
rep("""        lines.append(f"呼叫目標命名 {s['calls_named'] if 'calls_named' in s else s['call_named']}"
                     f"/{s['call_count']}；slot 命名 {s['slot_named']}/"
                     f"{s['slot_operand_count']}（{s['slot_coverage']:.1%}）")""",
    """        lines.append(f"呼叫目標對應 {s['calls_named'] if 'calls_named' in s else s['call_named']}"
                     f"/{s['call_count']}（直 {s.get('calls_direct', '?')}"
                     f"/間接 {s.get('calls_indirect', '?')}）；"
                     f"描述子身分對應 {s['slot_named']}/"
                     f"{s['slot_operand_count']}（{s['slot_coverage']:.1%}），"
                     f"真名 {s.get('slot_true_named', 0)}")""")
rep("""        lines.append("' 程序名為模組+序號推定（原名不在 exe 內，直接還原 0%）；"
                     "desc_xxxx 為未命名描述子。")""",
    """        lines.append("' 程序名：事件處理器為控制項真名_事件推定名，其餘"
                     "模組+序號推定（原名不在 exe 內，直接還原 0%）；"
                     "var_segN_xxxx/prop_nn 為描述子身分名，非原名。")""")

assert s != orig
p.write_text(s, encoding="utf-8")
print(f"整合完成：{len(orig)} -> {len(s)} chars")
