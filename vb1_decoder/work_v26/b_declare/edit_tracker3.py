# v26 B 路 tracker 第三批修正
p = "vb1_decoder.py"
s = open(p, encoding="utf-8").read()

# BOS 清 pending_temp：跨敘述殘留 temp 誤入下一敘述引數
# （Createfont/textout/WinHelp temp:* 殘留對照）
old = '''        if m.startswith("BOS"):
            after_bos, frame, fixups = True, None, []
            continue'''
new = '''        if m.startswith("BOS"):
            after_bos, frame, fixups = True, None, []
            pending_temp = None
            continue'''
assert old in s; s = s.replace(old, new, 1)

# LOAD_FIELD 頂為回傳槽時無 base 可彈（descriptor 欄位載入）
old = '''            pop()
            stack.append(_vb23_declare_kind_of_load(m))
            continue
        if m.startswith("LOAD"):'''
new = '''            if stack and stack[-1] != "return":
                pop()
            stack.append(_vb23_declare_kind_of_load(m))
            continue
        if m.startswith("LOAD"):'''
assert old in s; s = s.replace(old, new, 1)

# binop 前綴型別 LONG_OR 等
old = '''            elif "_LONG" in m:
                k = "long"
            elif "_SINGLE" in m:
                k = "single"
            elif "_DOUBLE" in m:
                k = "double"
            elif "_INT" in m:
                k = "int"'''
new = '''            elif "_LONG" in m or m.startswith("LONG_"):
                k = "long"
            elif "_SINGLE" in m or m.startswith("SINGLE_"):
                k = "single"
            elif "_DOUBLE" in m or m.startswith("DOUBLE_"):
                k = "double"
            elif "_INT" in m or m.startswith("INT_"):
                k = "int"'''
assert old in s; s = s.replace(old, new, 1)

# RGB_FN pop3 push Long（handler 證實三 byte 組色值）；
# ASC_FN pop push Integer word
old = '''        if m == "LEN_FN":'''
new = '''        if m == "RGB_FN":
            pop(); pop(); pop(); stack.append("long")
            continue
        if m == "ASC_FN":
            pop(); stack.append("int")
            continue
        if m == "LEN_FN":'''
assert old in s; s = s.replace(old, new, 1)
open(p, "w", encoding="utf-8").write(s)
print("tracker3 edits ok")
