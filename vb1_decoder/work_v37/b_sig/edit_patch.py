#!/usr/bin/env python3
"""v37 B 路 patch 套用到工作副本 vb1_decoder.py (冪等檢查)。"""
import os, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "vb1_decoder.py")
s = open(P, encoding="utf-8").read()
orig = s

def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (s.count(old), old[:80])
    s = s.replace(old, new)

# 1. DESC 字串賦值/FileCopy 後繼
rep('''        elif mn == "LOAD_DESC_C" and nxt in _VB36_DESC_INT_NEXT:
            types.add(("Integer", True))''',
    '''        elif mn == "LOAD_DESC_C" and nxt in _VB36_DESC_INT_NEXT:
            types.add(("Integer", True))
        elif mn == "LOAD_DESC_C" and nxt in (
                "STORE_DESC_STRING_B", "STORE_DESC_STRING_C",
                "FILECOPY_STMT"):
            # 第三十七輪 B: 描述子載入後直接存入字串描述子
            # (字串賦值來源) / FileCopy 雙字串引數末引數,
            # 來源描述子為 String (sig34 未完整 Spades27
            # seg4_Proc7/GradeBook302 seg8_Proc7/seg4_Proc11
            # 上下文; Integer ByRef 賦值字串會先載值轉換,
            # 不直達字串描述子 store dispatch)
            types.add(("String", False))''')

# 2. 陣列 tag 擴充 C504-C508 + 型別碼表
rep('_VB35_ARRAY_TAGS = (-15103, -15102, -15101, -15100)',
    '''# 第三十七輪 B: 陣列描述子 tag 0xC5xx 低 byte 為元素型別碼
# (1 Integer/2 Long/3 Single/7 String; typed 陣列存取對照
# sig34: tag1 LOAD_ARRAY_ELEM_B/G/Q/TYPED_B/R、tag2
# LOAD/STORE_ARRAY_ELEM_TYPED、tag3 SINGLE、tag7
# STORE_ARRAY_STRING 全一致, 見 analyze_gt.log; 呼叫端
# tag GT 同 v36)。v35 僅收 C501-C504, String 陣列 C507
# 描述子被當 plain (Measures11/GradeBook302/Grocery
# 未完整主因)。C505/C506/C508 一併收 tag 形, 型別未有
# GT 不分類。
_VB35_ARRAY_TAGS = (-15103, -15102, -15101, -15100, -15099,
                    -15098, -15097, -15096)
_VB37_ARRAY_ELEM_TAG = {1: "Integer", 2: "Long", 3: "Single",
                        7: "String"}''')

# 3. scan 套用: 陣列 tag 型別碼分類 (typed 存取優先/一致性)
rep('''                        elif _tag and _tag.startswith("array"):
                            _arr_dims = int(_tag.split(":")[1])
                            _ets = {_VB35_ARRAY_ELEM[_m]
                                    for _m in _arr_by_pos.get(
                                        _pos35[_j], [])
                                    if _m in _VB35_ARRAY_ELEM}
                            if len(_ets) == 1:
                                _cls = (next(iter(_ets)), True)''',
    '''                        elif _tag and _tag.startswith("array"):
                            _arr_dims = int(_tag.split(":")[1])
                            _ets = {_VB35_ARRAY_ELEM[_m]
                                    for _m in _arr_by_pos.get(
                                        _pos35[_j], [])
                                    if _m in _VB35_ARRAY_ELEM}
                            # 第三十七輪 B: tag 低 byte 型別碼
                            _words37 = (_ctx35[0]
                                        if _ctx35 else [])
                            if _pos35[_j] is not None and \\
                                    _pos35[_j] + 2 < len(_words37):
                                _tl37 = _VB37_ARRAY_ELEM_TAG.get(
                                    _words37[_pos35[_j] + 2] & 0xFF)
                                if _tl37:
                                    _ets.add(_tl37)
                            if len(_ets) == 1:
                                _cls = (next(iter(_ets)), True)''')

# 4. 嚴格標記: placeholder 允許 + Variant/Double acc/slot
rep('''                        if _tags35[_j] is not None:
                            continue''',
    '''                        # 第三十七輪 B: placeholder (plain 描述子
                        # frame word 為 0, 掃描 maximal 選 1-word)
                        # 非 Variant/陣列描述子, 標記嚴格升級
                        # 允許 (PrintSwitch13/Spades27 未存取槽);
                        # variant/array placeholder 仍排除
                        if _tags35[_j] not in (None, "placeholder"):
                            continue''')
rep('''                                  ("Integer", False): 2}''',
    '''                                  ("Integer", False): 2,
                                  ("Variant", True): 4,
                                  ("Double", None): 4,
                                  ("Double", False): 8}''')
rep('''                    _acc_ok35 = {
                        "Integer": {"LOAD_LOCAL_LONG",
                                    "LOAD_LOCAL_FAR_DWORD"},''',
    '''                    _acc_ok35 = {
                        "Variant": {"LOAD_LOCAL_LONG",
                                    "LOAD_LOCAL_VARIANT_C"},
                        "Double": {"LOAD_LOCAL_DOUBLE_B",
                                   "STORE_LOCAL_DOUBLE_C"},
                        "Integer": {"LOAD_LOCAL_LONG",
                                    "LOAD_LOCAL_FAR_DWORD"},''')

# 5. ParseString transfer spec ByRef String 修正
rep("    'qpro200|parsestring|3': ('l4,S4,S4', 0, 'E'),",
    '''    # 第三十七輪 B: ParseString 公開形 Work$/delimit$ 無
    # ByVal = ByRef String (s4); 舊 S4 與本樣本呼叫點
    # LOAD_DESC_REF 描述子參照+無字串 fixup 衝突致
    # transfer 被守衛擋 (剩 1 支)。修正後 l4,s4,s4。
    'qpro200|parsestring|3': ('l4,s4,s4', 0, 'E'),''')

assert s != orig
open(P, "w", encoding="utf-8").write(s)
print("patched", len(orig), "->", len(s))
