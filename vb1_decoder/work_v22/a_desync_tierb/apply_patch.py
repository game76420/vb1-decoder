import re
p='work_v22/a_desync_tierb/vb1_decoder_v22a.py'
s=open(p,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    assert old in s, old[:80]
    s=s.replace(old,new,cnt)

# --- operand overrides: FOR_LONG (VB2 sim 6 / VB3 sim 2, handler 證 4), WMM cleanup 4
rep("VB2_OVERRIDE = {3375: 4, 3405: 4, 6941: 4, 7280: 4, 7662: 4, 7665: 4, 13102: 2, 13105: 2}",
    "VB2_OVERRIDE = {3375: 4, 3405: 4, 6941: 4, 7280: 4, 7662: 4, 7665: 4, 13102: 2, 13105: 2,\n"
    "                0x1A75: 4, 0x1A8C: 4,  # FOR_LONG_SETUP[_B]：lods frame + mov si,es:[si] 取 Next cell 位址，共 4（模擬誤計 6）\n"
    "                0x6231: 4}  # LOCAL_CLEANUP_B：lods frame、lods 型別表位移，共 4（callee inc si 為型別表指標非 p-code，模擬誤計 5）")
rep("VB3_OVERRIDE = {3320: 2,",
    "VB3_OVERRIDE = {0x1A8F: 4,  # FOR_LONG_SETUP：lods frame + mov si,es:[si] 取 Next cell 位址，共 4（模擬誤計 2，FontMonster desync 根因）\n 3320: 2,")

# --- v22 label overrides before vb23_token_semantics
labels = '''
# --- 第二十二輪 A：desync 根因 + Tier B 定案升級（證據見
# work_v22/a_desync_tierb/report.md；handler/thunk 靜態反組譯）---
VB2_LABELS.update({
    0x35D5: 'FILE_PRINT_SETUP',      # dispatch id79（同 VB3 375B 已定案）
    0x541D: 'PRINT_ITEM_STRING_SEMI',  # al=0x78 Print 字串分號形（同 VB3 6104）
    0x5458: 'PRINT_TAB',             # al=0x62，thunk id98 寬度取模+目前欄位算空格=Tab(n)
    0x5416: 'PRINT_EMPTY_SEMI',      # push 0,0 al=0x78，Print "";
    0x6231: 'LOCAL_CLEANUP_B',       # frame+型別表遞迴釋放，程序尾清理 identity
    0x326F: 'LOAD_FIELD_STRING', 0x326C: 'LOAD_FIELD_STRING',
    0x3296: 'LOAD_FIELD_STRING', 0x3282: 'LOAD_FIELD_STRING',
    0x3293: 'LOAD_FIELD_STRING', 0x66B3: 'LOAD_FIELD_STRING',  # id18
    0x66C2: 'STORE_FIELD_STRING',    # id20 定長字串存入
    0x3512: 'FILE_INPUT_VAR', 0x3559: 'FILE_INPUT_VAR',      # id123
    0x3536: 'FILE_INPUT_VAR_B',                              # id127
    0x4FB3: 'DATE_STR_FN',           # id62 DOS AH=2A 格式化 MM-DD-YYYY
    0x4FB9: 'TIME_STR_FN',           # id64 DOS AH=2C 格式化 hh:mm:ss
    0x19F2: 'DATESERIAL_FN',         # id51 三引數轉 Double 日期
    0x5101: 'MKDIR_STMT',            # id105 DOS AH=39
    0x510D: 'RMDIR_STMT',            # id125 DOS AH=3A
    0x34A5: 'LOC_FN',                # id96 檔案位置+1 回 Long
    0x353C: 'VARTYPE_FN',            # id139 Variant 型別碼映射
    0x3A27: 'ATN_FN',                # id143 fpatan
    0x3A33: 'LOG_FN', 0x3A3E: 'LOG_FN',  # id149 fldln2/fyl2x
    0x50DD: 'FILEDATETIME_FN',       # id88 DOS 日期時間解包
    0x3481: 'FILE_EOF_ID91',         # id91 EOF
    0x1A5E: 'DATE_NOW_ID61',         # id61 Now
    0x1F53: 'ON_GOTO_TABLE',         # On expr GoTo 跳表（可變 operand）
})
VB3_SEMANTICS.update({
    0x613F: ('CALL', 'PRINT_TAB（al=0x62，thunk id98 Tab(n) 定案）'),
    0x60FD: ('CALL', 'PRINT_EMPTY_SEMI（push 0,0 al=0x78 Print ""; 定案）'),
    0x1FC6: ('BRANCH', 'ON_ERROR_GOTO_B（lods 標籤、push si、錯誤框；同 VB2 1FAA）'),
    0x1F6D: ('BRANCH', 'ON_GOTO_TABLE（On expr GoTo 跳表，可變 operand）'),
    0x70D5: ('LOAD', 'LOAD_FIELD_STRING（dispatch id18 field 字串複製）'),
    0x32AF: ('LOAD', 'LOAD_FIELD_STRING（dispatch id18 field 字串複製）'),
    0x32B2: ('LOAD', 'LOAD_FIELD_STRING（dispatch id18 field 字串複製）'),
    0x70EE: ('STORE', 'STORE_FIELD_STRING（dispatch id20 定長字串存入）'),
    0x32EF: ('STORE', 'STORE_FIELD_STRING（dispatch id20 定長字串存入）'),
    0x32EC: ('STORE', 'STORE_FIELD_STRING（dispatch id20 定長字串存入）'),
    0x32F8: ('STORE', 'STORE_FIELD_STRING（dispatch id20 定長字串存入）'),
    0x3698: ('CALL', 'FILE_INPUT_VAR（dispatch id123 Input # 變數）'),
    0x36B6: ('CALL', 'FILE_INPUT_VAR_B（dispatch id127 Input # 變數）'),
    0x527D: ('CALL', 'DATE_STR_FN（dispatch id62 Date$）'),
    0x5283: ('CALL', 'TIME_STR_FN（dispatch id64 Time$）'),
    0x1A0C: ('CALL', 'DATESERIAL_FN（dispatch id51 DateSerial）'),
    0x1A12: ('CALL', 'TIMESERIAL_FN（dispatch id53 TimeSerial）'),
    0x5401: ('CALL', 'MKDIR_STMT（dispatch id105 MkDir）'),
    0x36C2: ('CALL', 'VARTYPE_FN（dispatch id139 VarType）'),
    0x3BAD: ('CALL', 'ATN_FN（dispatch id143 Atn）'),
    0x3BA1: ('CALL', 'COS_FN（dispatch id144 Cos）'),
    0x3BB3: ('CALL', 'EXP_FN（dispatch id145 Exp）'),
    0x3BB9: ('CALL', 'LOG_FN（dispatch id149 Log）'),
    0x3BC4: ('CALL', 'LOG_FN（dispatch id149 Log）'),
    0x3B9B: ('CALL', 'SIN_FN（dispatch id152 Sin）'),
    0x3BA7: ('CALL', 'TAN_FN（dispatch id153 Tan）'),
    0x3C98: ('CALL', 'CURRENCY_ABS（dispatch id154 Currency Abs）'),
    0x3C92: ('CALL', 'CURRENCY_NEG（dispatch id156 Currency Neg）'),
    0x3C8C: ('CALL', 'CURRENCY_SUB（dispatch id157 Currency Sub）'),
    0x3C9E: ('CALL', 'CURRENCY_MUL（dispatch id158 Currency Mul）'),
    0x53FB: ('CALL', 'KILL_STMT（dispatch id102 Kill，DOS AH=41）'),
})

'''
rep("def vb23_token_semantics(version, tok):", labels+"def vb23_token_semantics(version, tok):")

# --- jumptable operand kind
rep('''        override = VB2_OVERRIDE if self.version == 2 else VB3_OVERRIDE''',
    '''        if (self.version, token) in ((2, 0x1F53), (3, 0x1F6D)):
            # ON_GOTO_TABLE：operand=[表位元組數][目標位址...]，
            # handler lods ax 後 add si,ax 跳表 / mov si,[bx+si] 取目標
            return "jumptable"
        override = VB2_OVERRIDE if self.version == 2 else VB3_OVERRIDE''')
rep('''        if oplen < 0 or pos + 2 + oplen > len(code):''',
    '''        if oplen == "jumptable":
            if pos + 4 > len(code):
                return insns, pos
            tbl = struct.unpack_from("<H", code, pos + 2)[0]
            oplen = 2 + tbl
            if tbl % 2 or pos + 2 + oplen > len(code):
                return insns, pos
        if oplen < 0 or pos + 2 + oplen > len(code):''')

# --- non-code segment: flags 0x0100 且 index>=4（全126僅 FontMonster seg4，
# seg3 模組表不含、內容為描述子資料；其餘 861 段皆 0x1C10）
rep('''    code_segs = [s for s in ne.segments if s["index"] >= 4]''',
    '''    code_segs = [s for s in ne.segments if s["index"] >= 4
                 and not (s["flags"] & 0x0100)]  # 第22輪A：0x0100 段為描述子/資料段非 p-code 模組（FontMonster seg4）''')
rep('''    for seg in [s for s in ne.segments if s["index"] >= 4]:''',
    '''    for seg in [s for s in ne.segments if s["index"] >= 4
                and not (s["flags"] & 0x0100)]:''')

# --- step branches for upgraded identities (insert before Tier B guess branch)
step_new = '''        elif m == "PRINT_TAB":
            _n = pop("print_tab")
            _obj = (gfx or {}).get("obj", "?")
            stats["print_stmt"] += 1
            return f"{_obj}.Print Tab({_n});"
        elif m == "PRINT_EMPTY_SEMI":
            _obj = (gfx or {}).get("obj", "?")
            stats["print_stmt"] += 1
            return f'{_obj}.Print "";'
        elif m in ("DATE_STR_FN", "TIME_STR_FN"):
            push("Date$()" if m == "DATE_STR_FN" else "Time$()", 2)
            stats["dispatch_string_fn"] += 1
        elif m in ("DATESERIAL_FN", "TIMESERIAL_FN"):
            _d, _mo, _y = pop("dateserial"), pop("dateserial"), pop("dateserial")
            _fn = "DateSerial" if m == "DATESERIAL_FN" else "TimeSerial"
            push(f"{_fn}({_y}, {_mo}, {_d})", 3)
            stats["dateserial_fn"] += 1
        elif m in ("MKDIR_STMT", "RMDIR_STMT"):
            _fn = "MkDir" if m == "MKDIR_STMT" else "RmDir"
            return f"{_fn} {pop('mkdir')}"
        elif m == "LOC_FN":
            push(f"Loc({pop('loc')})", 2)
            stats["loc_fn"] += 1
        elif m == "VARTYPE_FN":
            push(f"VarType({pop('vartype')})")
            stats["vartype_fn"] += 1
        elif m in ("ATN_FN", "COS_FN", "EXP_FN", "SIN_FN", "TAN_FN"):
            _fn = m[:-3].capitalize()
            push(f"{_fn}({pop('math_fn')})", 2)
            stats["math_fn"] += 1
        elif m == "FILEDATETIME_FN":
            push(f"FileDateTime({pop('filedatetime')})", 3)
            stats["filedatetime_fn"] += 1
        elif m in ("CURRENCY_ABS", "CURRENCY_NEG"):
            _fn = "Abs" if m == "CURRENCY_ABS" else "-"
            _v = pop("currency_unary")
            push(f"Abs({_v})" if _fn == "Abs" else f"(-{_v})", 4)
            stats["currency_unary"] += 1
        elif m in ("CURRENCY_SUB", "CURRENCY_MUL"):
            _b, _a = pop("currency_binop"), pop("currency_binop")
            _op = "-" if m == "CURRENCY_SUB" else "*"
            push(f"({_a} {_op} {_b})", 4)
            stats["currency_binop"] += 1
        elif m == "ON_GOTO_TABLE":
            _expr = pop("on_goto")
            _tgts = ", ".join(f"@{t:#x}" for t in ops[1:])
            stats["on_goto_table"] += 1
            return f"On {_expr} GoTo {_tgts}" if _tgts else f"On {_expr} GoTo"
        elif m.endswith("_GUESS") or m.startswith('''
rep('''        elif m.endswith("_GUESS") or m.startswith(''', step_new)

open(p,'w',encoding='utf-8').write(s)
print("patched", len(s))
