#!/usr/bin/env python3
"""v40C 第一批：family 44 定案（ONETOUCH/THUNKVB）+ VB3 Date/Time variant。
證據見 report.md / dis_family.log / dis_coerce.log / dis_array.log / dis_vb3date.log。"""
import io
p='vb1_decoder.py'; s=io.open(p,encoding='utf-8').read()
anchor='def vb23_token_semantics(version, tok):'
assert s.count(anchor)==1
block='''# --- 第四十輪 C：敘述長尾 family 44（v39 新盲測 ONETOUCH/THUNKVB）---
# 證據（VBRUN200/300 靜態反組譯 dis_family/dis_coerce/dis_array/
# dis_vb3date.log + 語境 census_family.json，只讀不執行）：
# VB2 1182 Variant->Long 轉換（push 型別碼 3、call 6BEE dispatch
# id74、描述字 ab10；同族 117A push2 Int/119B push5 Double，
# Mid$/Left$/Right$ 字串結果存 Long/Int 語境）；0720 陣列元素
# far 位址 kind 鏈入口（ax=0C0E/040E/000E、lods [dim,desc]、
# lea bx,[bx+6]、call 0B57、push dx/bx，同 0706 本體 072F，
# Declare 引數陣列元素位址語境）；0ED6 Long->FPU（mov ax,006A、
# fildl ss:[bx]、add sp,4，存 Currency/Double Variant 引數語境）；
# 0E85 Integer->Single kind 鏈入口（ax=0CAB/006A、filds ss:[bx]、
# pop ax，同 0E88 本體與 VB3 0E85 定案）；5B34 Double 存堆疊
# 引數槽（sub sp,8、fstpl ss:[bx]，無 operand，同 VB3 6834
# DOUBLE_ARG_FRAME_B 形，呼叫引數 Double 語境）。
# 509F/50A6 Date/Time 指派 Variant 形（cx=1/0、dx=50AE 續段、
# jmp 148A Variant tag 分派表、續段 push cx call 6C1B dispatch
# id76 終端消費；緊鄰 5093 dispatch id63 DATE_SET 字串形；
# ONETOUCH/WINSTIME 恆 Now+偏移連續兩敘述先 509F 後 50A6、
# SuperClock13 字串單獨 53A6，cx 對應 Date/Time 由順序與
# 語境互證）。VB3 539F/53A6 同構（dx=53AE、jmp 1492），
# 原 DISPATCH_76_GUESS 升級定案。
VB2_LABELS.update({
    0x1182: 'COERCE_VARIANT_LONG_C',
    0x0720: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x0ED6: 'LONG_TO_SINGLE',
    0x0E85: 'INT_TO_SINGLE',
    0x5B34: 'DOUBLE_ARG_FRAME_C',
    0x509F: 'DATE_SET_VARIANT',
    0x50A6: 'TIME_SET_VARIANT',
})
VB3_SEMANTICS.update({
    0x539F: ('CALL', 'DATE_SET_VARIANT（cx=1 Variant tag 分派 dispatch id76 Date 指派）'),
    0x53A6: ('CALL', 'TIME_SET_VARIANT（cx=0 Variant tag 分派 dispatch id76 Time 指派）'),
})

'''
s=s.replace(anchor,block+anchor)
old='''        elif m == "DATE_SET":
            # v39C dispatch id63：Date = 值（終端消費一引數）。
            stats["date_set"] += 1
            return f"Date = {pop('date_set')}"'''
assert s.count(old)==1
new=old+'''
        elif m in ("DATE_SET_VARIANT", "TIME_SET_VARIANT"):
            # v40C：Date/Time = Variant 值（tag 分派 + dispatch
            # id76 終端消費一引數，cx=1 Date / cx=0 Time）。
            stats["date_time_set_variant"] += 1
            _kw = "Date" if m == "DATE_SET_VARIANT" else "Time"
            return f"{_kw} = {pop('date_time_set_variant')}"'''
s=s.replace(old,new)
io.open(p,'w',encoding='utf-8').write(s)
print('applied')
