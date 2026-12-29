# v26 B 路 tracker 堆疊效果修正（套用到副本 vb1_decoder.py）
import re
p = "vb1_decoder.py"
s = open(p, encoding="utf-8").read()

# 1) FARREF = far 參照（位址寬4），非字串本身；字串轉換由
#    DECLARE_FARCALL/STRING_OP 標記（VmxFlush 無 fixup、Stab_NED
#    有 FARCALL+fixup 對照）。
old = '''def _vb23_declare_kind_of_load(m):
    if "ADDR" in m:
        return "addr"
    if "STRING" in m or "FARREF" in m:
        return "string"'''
new = '''def _vb23_declare_kind_of_load(m):
    if "ADDR" in m:
        return "addr"
    if "FARREF" in m and "STRING" not in m:
        # 第二十六輪 B：FARREF 為 far 參照（位址），字串實參
        # 由 DECLARE_FARCALL/STRING_OP 轉換標記；無 fixup 時
        # 為 ByRef 位址（VmxFlush），有 FARCALL+fixup 時為
        # 字串（Stab_NED）。
        return "addr"
    if "STRING" in m:
        return "string"'''
assert old in s; s = s.replace(old, new, 1)

# 2) STORE_*_VARIANT 頂為回傳槽時：descriptor variant 物化為
#    temp 引數（sndplaysound: PUSH_0/STORE_GLOBAL_VARIANT/
#    RUNTIME_CALL_FRAME/LOAD word，frame6 fixup2），不彈回傳槽。
old = '''        if "STORE" in m and "VARIANT" in m:
            pending_temp = pop()
            continue'''
new = '''        if "STORE" in m and "VARIANT" in m:
            if stack and stack[-1] == "return":
                # 第二十六輪 B：頂為回傳槽＝無值可存，operand
                # descriptor 的 variant 物化為 temp 引數，
                # 待 RUNTIME_CALL_FRAME 轉字串 far ptr。
                pending_temp = "variant"
            else:
                pending_temp = pop()
            continue'''
assert old in s; s = s.replace(old, new, 1)

# 3) GET_PROP_DESC_C 不彈物件（pseudo push variant width3；
#    FS WinHelp hWnd）；LOAD_ARRAY_ELEM 彈索引、LOAD_FIELD
#    彈 base（handler 證實 pop far ptr push field）；
#    STORE_LOCAL_ADDR 為 arg_ref temp（pseudo arg_ref(val)，
#    WinHelp dwData/VmxGet 對照），頂轉 addr 不彈；
#    STORE_FIELD 彈 base+值。
old = '''        if "GET_PROP" in m:
            pop()
            stack.append("variant")
            continue
        if m.startswith("LOAD"):
            stack.append(_vb23_declare_kind_of_load(m))
            continue
        if m.startswith("STORE_"):
            pop()
            continue'''
new = '''        if m == "GET_PROP_DESC_C":
            # 第二十六輪 B：descriptor 屬性讀取不彈物件
            # （pseudo 段 push variant；FS.EXE WinHelp hWnd
            # 前無物件 push，舊版誤彈回傳槽）。
            stack.append("variant")
            continue
        if "GET_PROP" in m:
            pop()
            stack.append("variant")
            continue
        if m.startswith("LOAD_ARRAY_ELEM"):
            # 第二十六輪 B：彈維度索引（operand[0]=dim，
            # 0x8000=整陣列參照無索引，pseudo 段同判準），
            # 依尾綴定 kind（_D=元素位址，NED Stab_NED）。
            if not (ops and ops[0] >= 0x8000):
                for _ in range(ops[0] if ops and 1 <= ops[0] <= 8
                               else 1):
                    pop()
            if m.endswith(("_D", "_ADDR", "_ADDR_B")):
                stack.append("addr")
            else:
                stack.append(_vb23_declare_kind_of_load(m))
            continue
        if m.startswith("LOAD_FIELD"):
            # 第二十六輪 B：彈 base far ptr、push 欄位值
            # （handler 證實；ExtractIcon LOAD_GLOBAL_ADDR_B+
            # LOAD_FIELD_DWORD_B+DECLARE_FARCALL=字串引數）。
            pop()
            stack.append(_vb23_declare_kind_of_load(m))
            continue
        if m.startswith("LOAD"):
            stack.append(_vb23_declare_kind_of_load(m))
            continue
        if m == "STORE_LOCAL_ADDR":
            # 第二十六輪 B：ByRef temp 引數（pseudo 段
            # arg_ref(val) pop 後 push；WinHelp dwData=0、
            # VmxGet 兩 temp 引數 frame 對照），頂轉位址
            # 不彈出，寬度 4。
            if stack and stack[-1] != "return":
                stack[-1] = "addr"
            else:
                stack.append("addr")
            continue
        if m.startswith("STORE_FIELD"):
            pop(); pop()
            continue
        if m.startswith("STORE_"):
            pop()
            continue'''
assert old in s; s = s.replace(old, new, 1)
open(p, "w", encoding="utf-8").write(s)
print("tracker edits ok")
