# v26 B 路 tracker/solver 第二批修正
p = "vb1_decoder.py"
s = open(p, encoding="utf-8").read()

# LEN kind 寬度 {2,4}（Len 回 Long、Declare Integer 引數隱含轉換，
# GetModuleFileName/GetProfileString frame 對照）
old = '''    "currency": {4, 8}, "variant": {2, 4, 8}, "far": {2, 4},'''
new = '''    "currency": {4, 8}, "variant": {2, 4, 8}, "far": {2, 4},
    # 第二十六輪 B：Len() 回 Long，傳入 Integer Declare 引數
    # 時隱含轉換寬 2（GetModuleFileName frame8=2+4+2、
    # GetProfileString frame18=4*4+2 對照），寬度由 frame 定。
    "len": {2, 4},'''
assert old in s; s = s.replace(old, new, 1)

# LOAD_LOCAL_STRING_DEREF 為 2B handle/整數載入（陣列索引、
# ADD_INT 語境；CascadeChildWindows frame2/4、WinExec
# frame6=4+2 對照），非字串 far ptr。
old = '''    if "FARREF" in m and "STRING" not in m:'''
new = '''    if m == "LOAD_LOCAL_STRING_DEREF":
        # 第二十六輪 B：2B 載入（作陣列索引/ADD_INT 運算元；
        # CascadeChildWindows frame2、WinExec frame6=4+2）。
        return "int"
    if "FARREF" in m and "STRING" not in m:'''
assert old in s; s = s.replace(old, new, 1)

# RUNTIME_CALL_FRAME 字串轉換含 addr/long far ptr
old = '''            elif stack and stack[-1] in (
                    "string", "far", "variant", "unknown",
                    "callresult"):'''
new = '''            elif stack and stack[-1] in (
                    "string", "far", "variant", "unknown",
                    "callresult", "addr", "long"):
                # 第二十六輪 B：addr/long 為字串資料 far ptr
                # 時同轉字串（LOAD_DESC_FARREF_C/LOAD_FIELD_
                # DWORD+RUNTIME_CALL_FRAME，GetProfileString）'''
assert old in s; s = s.replace(old, new, 1)

# ARG_FRAME_STORE/_B：frame 槽 pop dword，頂轉 long；
# INIT_LOCAL_DESC push variant temp；須在忽略清單前
old = '''        if m.startswith(("COERCE_", "TAG_", "TYPE_DESC",'''
new = '''        if m in ("ARG_FRAME_STORE", "ARG_FRAME_STORE_B"):
            # 第二十六輪 B：引數框槽 pop dword 存入，頂值
            # 佔 4B（SendMessage PUSH_0+ARG_FRAME_STORE
            # frame10=2+2+2+4、WinHelp dwData=0 對照）。
            if stack and stack[-1] != "return":
                stack[-1] = "long"
            continue
        if m == "INIT_LOCAL_DESC":
            # 第二十六輪 B：local descriptor temp push
            # （pseudo 段 width3；BioBase WinHelp dwData
            # temp frame12=2+4+2+4）。
            stack.append("variant")
            continue
        if m.startswith(("COERCE_", "TAG_", "TYPE_DESC",'''
assert old in s; s = s.replace(old, new, 1)

# LOAD_PROP_REF 彈索引、RESOLVE_PROP_DESC 彈物件
old = '''        if m.startswith("LOAD_ARRAY_ELEM"):'''
new = '''        if m == "LOAD_PROP_REF":
            # 第二十六輪 B：彈維度索引（pseudo 段同判準；
            # IconWorks WritePrivateProfileString arg3
            # LOAD_DESC_WORD+LOAD_PROP_REF+GET_PROP_DESC_B）。
            if len(ops) > 1 and 0x8000 <= ops[1] < 0x9000:
                pop()
            for _ in range(ops[0] if len(ops) > 1
                           and 1 <= ops[0] <= 4 else 1):
                pop()
            stack.append("variant")
            continue
        if m.startswith("RESOLVE_PROP_DESC"):
            # 第二十六輪 B：彈物件、push 屬性參照（pseudo
            # _VB23_PROP_RESOLVE 同效果；PrintLabel WinHelp）。
            pop()
            stack.append("variant")
            continue
        if m.startswith("LOAD_ARRAY_ELEM"):'''
assert old in s; s = s.replace(old, new, 1)

# LEN_FN kind
old = '''        if m == "LEN_FN":
            pop(); stack.append("long")
            continue'''
new = '''        if m == "LEN_FN":
            pop(); stack.append("len")
            continue'''
assert old in s; s = s.replace(old, new, 1)

# solver：string kind 不必有 fixup（VB2 字串引數可無 fixup：
# VmxGet PUSH_STRING_LIT+LOAD_LOCAL_VARIANT_ADDR frame28=7*4、
# VmxDelete LOAD_DESC_STRING_FAR 無 fixup）；fixup 仍須落在
# 寬4 引數起點。strpos = fixup 位置 ∪ string kind 位置。
old = '''            for j, k in enumerate(kinds):
                base = k or ""
                while base.startswith("temp:"):
                    base = base[5:]
                if base == "string" and starts[j] not in fixups:
                    return
            start_set = set(starts.values())'''
new = '''            # 第二十六輪 B：string kind 不必有 fixup（VB2
            # 字串引數可無 cleanup fixup，VmxGet/VmxDelete
            # frame 對照）；fixup 仍須落在寬4 引數起點，
            # 字串位置由 kind+fixup 聯集判定（solve_call）。
            start_set = set(starts.values())'''
assert old in s; s = s.replace(old, new, 1)

old = '''            strpos = tuple(i for i in range(nargs)
                           if starts[i] in fixups)'''
new = '''            strpos = tuple(
                i for i in range(nargs)
                if starts[i] in fixups
                or (kinds[i] or "").removeprefix("temp:")
                .removeprefix("temp:") == "string")'''
assert old in s; s = s.replace(old, new, 1)
open(p, "w", encoding="utf-8").write(s)
print("tracker2 edits ok")
