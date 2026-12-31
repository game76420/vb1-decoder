#!/usr/bin/env python3
"""v38 B patch 1: DESC上下文擴充 + LOAD_DESC_C轉傳。"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
p=os.path.join(HERE,"vb1_decoder.py")
s=open(p,encoding="utf-8").read()
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(s.count(old),old[:80])
    s=s.replace(old,new)

# 1) _vb36_desc_classify: triples + runtime/filecopy-first rules
rep('''def _vb36_desc_classify(desc_mn_nexts):
    """{(mn,next)} -> (type,byref) 或 None (證實分類)。"""
    types = set()
    for mn, nxt in desc_mn_nexts:''',
'''def _vb36_desc_classify(desc_mn_nexts):
    """{(mn,next[,next2])} -> (type,byref) 或 None (證實分類)。"""
    types = set()
    for _t38 in desc_mn_nexts:
        mn, nxt = _t38[0], _t38[1]
        nxt2 = _t38[2] if len(_t38) > 2 else ""''')
rep('''        elif mn == "LOAD_DESC_SINGLE":''',
'''        elif mn == "LOAD_DESC_C" and nxt == "RUNTIME_CALL_FRAME":
            # 第三十八輪 B: 描述子直達 Declare 字串引數框
            # 轉換 (fixup 字串實參); 非 String 參數傳 ByVal
            # String 會先 COERCE_VARIANT_STRING/STRING_OP
            # 物化 temp (Measures11 seg5_Proc17 Integer 參數
            # 對照), 不直達。sig34 GT: 已證實槽 String
            # ByVal 9/9 (另 2 槽舊標 Integer 係呼叫端
            # LOAD_DESC_C 標記循環誤判, 見 report)。
            types.add(("String", False))
        elif mn == "LOAD_DESC_C" and nxt == "LOAD_DESC_C" and \\
                nxt2 in ("FILECOPY_STMT", "STR_EQ", "STR_NE",
                         "STR_CONCAT"):
            # 第三十八輪 B: 雙描述子字串二元運算/FileCopy
            # 首運算元同為 String (末運算元 v36/v37 已收;
            # sig34 GT String 1/1, GradeBook302
            # seg4_Proc11 FileCopy 首引數未完整)。
            types.add(("String", False))
        elif mn == "LOAD_DESC_SINGLE":''')

# 2) desc access collectors -> triples (scan + post)
rep('''                            _nxt36 = (proc["insns"][_k36 + 1].get(
                                "mnemonic") or ""
                                if _k36 + 1 < len(proc["insns"])
                                else "")
                            _desc_acc36.setdefault(
                                (_o36[0] - 4) // 2, set()).add(
                                (_m36, _nxt36))''',
'''                            _nxt36 = (proc["insns"][_k36 + 1].get(
                                "mnemonic") or ""
                                if _k36 + 1 < len(proc["insns"])
                                else "")
                            _nxt2_38 = (proc["insns"][_k36 + 2].get(
                                "mnemonic") or ""
                                if _k36 + 2 < len(proc["insns"])
                                else "")
                            _desc_acc36.setdefault(
                                (_o36[0] - 4) // 2, set()).add(
                                (_m36, _nxt36, _nxt2_38))''')
rep('''                        _nxt36 = (proc["insns"][_k36 + 1].get(
                            "mnemonic") or ""
                            if _k36 + 1 < len(proc["insns"])
                            else "")
                        _byop36.setdefault(_o36[0], set()).add(
                            (_m36, _nxt36))''',
'''                        _nxt36 = (proc["insns"][_k36 + 1].get(
                            "mnemonic") or ""
                            if _k36 + 1 < len(proc["insns"])
                            else "")
                        _nxt2_38 = (proc["insns"][_k36 + 2].get(
                            "mnemonic") or ""
                            if _k36 + 2 < len(proc["insns"])
                            else "")
                        _byop36.setdefault(_o36[0], set()).add(
                            (_m36, _nxt36, _nxt2_38))''')

# 3) forwarding segmentation: LOAD_DESC_C caller-param descriptor = fwd
rep('''                    for _x in _seq37:
                        _m37 = _x.get("mnemonic") or ""
                        _o37 = _x.get("operands") or []
                        if _m37 == "LOAD_LOCAL_LONG" and _o37 \\
                                and 4 <= _o37[0] < 0x8000 \\
                                and _o37[0] - 4 + 2 <= len(_cimg):
                            _fr37 = struct.unpack_from(
                                "<h", _cimg, _o37[0] - 4)[0]
                            if _fr37 in _cframes:
                                _args37.append(
                                    ("fwd",
                                     _cframes.index(_fr37)))
                                continue''',
'''                    for _x in _seq37:
                        _m37 = _x.get("mnemonic") or ""
                        _o37 = _x.get("operands") or []
                        # 第三十八輪 B: LOAD_DESC_C 轉傳呼叫端
                        # 參數描述子與 LOAD_LOCAL_LONG 同為無
                        # 轉換直傳 (sig34 GT 雙端證實 183/183
                        # 型別/ByRef 相等; String 轉傳例
                        # Measures11 seg5_Proc22/25->24)。
                        # 非參數描述子 LOAD_DESC_C 維持標記。
                        if _m37 in ("LOAD_LOCAL_LONG",
                                    "LOAD_DESC_C") and _o37 \\
                                and 4 <= _o37[0] < 0x8000 \\
                                and _o37[0] - 4 + 2 <= len(_cimg):
                            _fr37 = struct.unpack_from(
                                "<h", _cimg, _o37[0] - 4)[0]
                            if _fr37 in _cframes:
                                _args37.append(
                                    ("fwd",
                                     _cframes.index(_fr37)))
                                continue''')
open(p,"w",encoding="utf-8").write(s)
print("patched")
