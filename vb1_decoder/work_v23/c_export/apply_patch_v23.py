#!/usr/bin/env python3
"""v23-C 套用匯出 IDE 可開化修改到本目錄 vb1_decoder.py 副本。"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "vb1_decoder.py")
src = open(path, encoding="utf-8").read()
orig = src


def rep(old, new, count=1):
    global src
    assert old in src, "not found: %r" % old[:120]
    src = src.replace(old, new, count)


# --- 1. 匯出原則註解 + Index 非 runtime-only（設計時陣列索引） ---
rep("""# 中文說明在復原報告.md）。FRX 為原始圖片 payload 串接 +
# "file.frx":OFFSET 參照，未實測 VB3/VB6 IDE 載入，不宣稱可開。""",
    """# 中文說明在復原報告.md）。FRX 依目標序列化（v23-C）：
# VB2/VB3 文字 FRM = u32 payload 長度 + payload、參照不加引號
# （真專案 SCROLL-1.FRM/.FRX 對照）；VB6 內建圖片 =
# u32(len+8)+'lt\\0\\0'+u32(len)+payload、參照加引號；VB6 自訂
# 控制項圖片 = u32(16+len)+StdPicture CLSID+payload（PropertyBag
# 形式，推定）；VB6 多行 Text = u8/0xFF+u16 長度前綴字串、
# Caption 長字串 = u32 長度前綴、List = u16 計數/最長/逐項長度。
# 未實測 VB3/VB6 IDE 載入，不宣稱可直接開啟。""")
rep("""_EXP_RUNTIME_ONLY = {"Name", "hWnd", "hDC", "Parent", "Image",
                     "ActiveControl", "ActiveForm", "ListCount",
                     "SelCount", "NewIndex", "Database", "Recordset",
                     "Fonts", "FontCount", "Index"}""",
    """# Index 為設計時屬性（控制項陣列索引，真文字 FRM 有 Index = n
# 行），不列 runtime-only；其餘為執行期唯讀/物件參照，註解保留。
_EXP_RUNTIME_ONLY = {"Name", "hWnd", "hDC", "Parent", "Image",
                     "ActiveControl", "ActiveForm", "ListCount",
                     "SelCount", "NewIndex", "Database", "Recordset",
                     "Fonts", "FontCount"}""")

# --- 2. VBX MODEL propmap + 類別->VBX 檔 + OCX 對映表插入 ---
literal = open(os.path.join(HERE, "vbx_prop_names_literal.py"),
               encoding="utf-8").read()
literal = literal.split("\n", 1)[1]  # 去 generated 註解行
anchor = '''_EXP_VBX_TAB_PID = {"VBX:SSFrame": 20, "VBX:SSCheck": 20,
                    "VBX:SSOption": 20, "VBX:SSPanel": 13,
                    "VBX:SSCommand": 20, "VBX:MhCardDeck": 9,
                    "VBX:Grid": 16, "VBX:Label3D": 20,
                    "VBX:Mh3dButn": 20, "VBX:MMControl": 10}
'''
assert anchor in src
insert = anchor + '''
# v23-C：VBX MODEL pprops 屬性名表（67 類別，index=串流 prop id）。
# 證據：work_v19/research_vbx_model.py 對 58 支唯一 VBX 靜態解析
# MODEL pprops（work_v19/vbx_model.log）+ v22 盲測 MODEL
# （work_v22/c_blind/vbx_models.json、b_form research log）；
# 共通代碼 -1..-29 依 VBX 標準屬性序（-4 BackColor/-5 ForeColor/
# -6..-9 Left/Top/Width/Height/-12 MousePointer/-21 Parent/
# -22 DragMode/-23 DragIcon/-26 Tag/-29 BorderStyle，Label3D/
# SSCommand/SSRibbon 串流值域交叉吻合）；變體衝突槽位留空不猜，
# (About) 與含空白名留空。名稱分級：MODEL 證實、匯出行註明推定
# （實際載入的 VBX 版本可能與盤點樣本不同）。
''' + literal + '''
# VB6 OCX 對映（僅證據充分者）：VBX 類別 -> (VB6 類別, GUID, 版本,
# OCX 檔)。CommonDialog/COMDLG32 GUID 見公開 .vbp 範例多處一致；
# 其餘 VBX 無已知 OCX GUID，不捏造 Object 行，僅在報告列未解。
_EXP_OCX_MAP = {
    "VBX:CommonDialog": ("MSComDlg.CommonDialog",
                         "{F9043C88-F6F2-101A-A3C9-08002B2F49FB}",
                         "1.2", "COMDLG32.OCX"),
}
_EXP_STDOLE_REFERENCE = (
    "Reference=*\\\\G{00020430-0000-0000-C000-000000000046}"
    "#2.0#0#StdOle2.tlb#OLE Automation")
'''
src = src.replace(anchor, insert, 1)

# --- 3. _exp_vbx_prop_name 加 MODEL 表 fallback ---
rep('''    if _FP_PROP_TYPES.get((cls, pid)) == "pic":
        return "Picture", None
    return None, None''',
    '''    if _FP_PROP_TYPES.get((cls, pid)) == "pic":
        return "Picture", None
    names = _EXP_VBX_PROP_NAMES.get(cls)
    if names and isinstance(pid, int) and 0 <= pid < len(names) \\
            and names[pid]:
        return names[pid], None
    return None, None''')

open(path, "w", encoding="utf-8").write(src)
print("part1 ok", len(orig), "->", len(src))
