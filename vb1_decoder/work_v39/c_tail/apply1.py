src=open('vb1_decoder.py',encoding='utf-8').read()
def rep(old,new):
    global src
    assert src.count(old)==1,(old[:60],src.count(old))
    src=src.replace(old,new)
# VB1 block before VB2 table comment
rep("\n# --- VB2/VB3 語意/override 表（原型抽取，證據見格式報告）---",
"""
# --- 第三十九輪 C：WFORMAT desync 根因（VB1 Select Case Currency）---
# 證據（VBRUN100 靜態反組譯 dis_vb1*.log + WFORMAT word 流）：
# Case 雙標籤分支族入口以描述字 6c00 間隔成組：0B09 Currency
# （pop cx 型別標記、jcxz 0AC2 dup、add sp,8 丟 Currency、
# jmp 0B37 inc si x2 跳過首 operand、0B00 mov si,es:[si] 跳
# 第二 operand）、0B13 Variant/0B1F Double（既有）、0B29
# Long/String（add sp,4）、0B33 Int（既有）；operand 恆
# [下一 Case 標籤, 本體標籤] 共 4 bytes。舊表缺 0B09/0B29
# override，模擬器 oplen=0，operand 字被誤讀為 token
# （0160 inc si+lods 模擬 oplen 3 奇數）整段錯位 desync 1。
# 0AC2 Currency dup 入口（描述字 5600，dup 8B 後 jmp 0B00
# 分支，operand=首 Case 標籤 2 bytes，同 0AEC Double dup）。
# 24C7 kind0B LOAD_LOCAL_CURRENCY（push [bp+di+6..0] 8B）、
# 266D kind0C STORE_LOCAL_CURRENCY（pop 8B 入 [bp+di]）。
TOKEN_SEMANTICS.update({
    0x0B09: ('CASE_BRANCH_CURRENCY', 'Select Case Currency 雙標籤分支（pop cx/jcxz dup/add sp,8，operand=[下一Case,本體]）'),
    0x0B29: ('CASE_BRANCH_LONG', 'Select Case Long/String 雙標籤分支（pop cx/jcxz dup/add sp,4，operand=[下一Case,本體]）'),
    0x0AC2: ('CASE_DUP_CURRENCY', 'Select Case Currency 複製比較值後標籤跳（dup 8B，operand=標籤）'),
    0x24C7: ('LOAD_LOCAL_CURRENCY', 'push 區域 Currency 8B（kind0B，operand=slot）'),
    0x266D: ('STORE_LOCAL_CURRENCY', '存入區域 Currency 8B（kind0C，operand=slot）'),
})
OPLEN_OVERRIDE.update({0x0B09: 4, 0x0B29: 4, 0x0AC2: 2})
CASE_BRANCH_TOKENS |= {0x0B09, 0x0B29}
CASE_DUP_TOKENS |= {0x0AC2}
LOAD_EXTRA |= {0x24C7}
STORE_EXTRA |= {0x266D}

# --- VB2/VB3 語意/override 表（原型抽取，證據見格式報告）---""")
# VB2 block after SEEKER VB3 block
rep("""VB3_SEMANTICS.update({
    0x361F: ('EXPR', 'DISPATCH_93_GUESS（dispatch id93 檔案位置函式推定，Tier B）'),
})
""",
"""VB3_SEMANTICS.update({
    0x361F: ('EXPR', 'DISPATCH_93_GUESS（dispatch id93 檔案位置函式推定，Tier B）'),
})

# --- 第三十九輪 C：VB2 kind 入口長尾（v38 盲測 unknown20/family29）---
# 證據（VBRUN200 靜態反組譯 dis1/dis2/dis3/dis4.log + 語境）：
# 陣列族 kind0E/0F 入口（mov ax,kind 落入既有本體，operand=
# [維度,desc]）：0126 全域 Long 元素 load（lea+call 0B57 後
# push [bx+2]/[bx]，同 VB3 0126 LOAD_ARRAY_ELEM_LONG）、
# 01E6 全域元素 store（pop [bx]/[bx+2]，同 VB3 01E6）、
# 0706 全域元素 far 位址（push dx/bx，同本體 0709
# LOAD_ARRAY_ELEM_D/ADDR_B 形，Input # 語境）、02EF 區域
# Double 元素 load（add bx,bp、fldl [bx]，Format$ 日期語境；
# 本體 02F2 舊標 STORE_ARRAY_ELEM_DOUBLE 與 fldl 不符，
# 本輪更正為 LOAD）、03AC 區域 Double 元素 store
# （fstpl [bx]，本體 03AF 同名）、076E kind 鏈
# 080E/0C0E/040E/000E 元素 far 位址（inc si x2、lods desc、
# call 0AF8、push ax/bx，同 0771/0774/0777 ADDR_B；
# 引擎 ReDim 形已預期 076E）。
# 5FDA kind12 欄位 word store（本體 5FDD STORE_FIELD）、
# 30E0 kind0C 區域 Single store 經 desc（fstps [bx]，
# 本體 30E3 STORE_LOCAL_SINGLE_C）、37F7 Integer <> 比較
# （描述字 f1、pop ax/cx、cmp cx,ax、je 跳過 dec，
# 本體 37FA CMP_NE_INT；對照 37E1 CMP_EQ_INT_B jne 形）、
# 4247 Variant Select 測試（mov cx,3AA7 續段 je dec
# 等於為真、dx=-1 型別表分派，同 4251 CASE_TEST_VARIANT_EQ
# 族，Case -1 語境）。
# 4ED3 物件 Variant 引數框（call 5E35 lods frame 偏移、
# [bx]=9 型別 Object、pop far 物件入 [bx+2..4]、push ss/bx、
# jmp 4DAA AddRef 登記；語境 GET_PROP_IDX 物件後作呼叫
# 引數，堆疊 identity，operand=frame 偏移）。
VB2_LABELS.update({
    0x0126: 'LOAD_ARRAY_ELEM_LONG',
    0x01E6: 'STORE_ARRAY_ELEM',
    0x0706: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x02EF: 'LOAD_ARRAY_ELEM_DOUBLE_B',
    0x02F2: 'LOAD_ARRAY_ELEM_DOUBLE_B',
    0x03AC: 'STORE_ARRAY_ELEM_DOUBLE_B',
    0x076E: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x5FDA: 'STORE_FIELD',
    0x30E0: 'STORE_LOCAL_SINGLE_C',
    0x37F7: 'CMP_NE_INT',
    0x4247: 'CASE_TEST_VARIANT_EQ',
    0x4ED3: 'OBJECT_VARIANT_ARG_FRAME',
})
""")
# identity prefix
rep('"CURRENCY_ARG_FRAME", "CURRENCY_TO_")',
    '"CURRENCY_ARG_FRAME", "CURRENCY_TO_",\n                         "OBJECT_VARIANT_ARG_FRAME")')
open('vb1_decoder.py','w',encoding='utf-8').write(src)
print("ok")
