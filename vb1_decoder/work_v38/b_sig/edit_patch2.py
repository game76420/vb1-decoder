#!/usr/bin/env python3
"""v38 B patch 2: caller marker 擴充 (LOAD_DESC_REF / ARG_FRAME_STORE_B 前置)。"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
p=os.path.join(HERE,"vb1_decoder.py")
s=open(p,encoding="utf-8").read()
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(s.count(old),old[:80])
    s=s.replace(old,new)

rep('''    "LOAD_GLOBAL_ADDR": ("String", False),
})''',
'''    "LOAD_GLOBAL_ADDR": ("String", False),
    # 第三十八輪 B: 全域/模組 String 變數描述子直傳
    # (sig34 分段 GT String ByVal 20/20, 未證實站點
    # 42 處集中 GradeBook302 seg5_Proc19/Message_Proc4;
    # 加入後既有分段位置型別集合零變化)。
    "LOAD_DESC_REF": ("String", False),
})''')
rep('''            if prev in ("PUSH_TYPE_8004", "LOAD_LOCAL_TYPED"):
                out.append(("Variant", False))
            elif prev == "INT_TO_LONG":
                out.append(("Long", False))''',
'''            if prev in ("PUSH_TYPE_8004", "LOAD_LOCAL_TYPED"):
                out.append(("Variant", False))
            elif prev in ("INT_TO_LONG", "LOAD_DESC_DWORD",
                          "QBCOLOR_FN", "COERCE_VARIANT_LONG",
                          "PUSH_LONG_CONST"):
                # 第三十八輪 B: Long 值直存引數框槽
                # (QBColor/CoerceLong/Long 描述子載入;
                # sig34 未證實站點全在 Spades27 Long 槽,
                # 無反例; Currency ByVal 槽寬 8 不符)。
                out.append(("Long", False))
            elif prev == "COERCE_VARIANT_INT":
                # 第三十八輪 B: Variant 強制 Integer temp
                # ByRef 傳入 (sig34 GT Integer ByRef 14/14)。
                out.append(("Integer", True))''')
open(p,"w",encoding="utf-8").write(s)
print("patched2")
