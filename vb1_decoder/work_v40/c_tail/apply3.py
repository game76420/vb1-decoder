#!/usr/bin/env python3
"""v40C 第三批：GUESS 逐類定案（dispatch id 對照 VB2 已定案入口）。"""
import io
p='vb1_decoder.py'; s=io.open(p,encoding='utf-8').read()
anchor='def vb23_token_semantics(version, tok):'
assert s.count(anchor)==1
block='''# --- 第四十輪 C 第三批：GUESS 逐類定案（dispatch id 跨版對照）---
# 證據（handler 靜態反組譯 dis_guess_vb2/vb3、dis_id29、dis_str、
# dis_fileid*.log + id 入口掃描）：dispatch id 為跨版穩定編號，
# 同 id 入口位元組形同構（call helper + id byte + 描述字）。
# VB3 7759 id29：與 VB2 6A0F ASSIGN_VARIANT_REF 入口同構
# （call 7958/6C07、db1C、dw0105、tag 分派存入本體逐字同形），
# 堆疊 [value,target_ref] 指派形，原 DISPATCH_29_GUESS 升級。
# VB3 74F6 id66：VB2 同 id 入口 67BA 已定案 HEX_FN（Variant
# 形 67B2 tag 表落入 67BA 本體），原 DISPATCH_66_GUESS 升級。
# VB3 540D id125：VB2 同 id 入口 510D 已定案 RMDIR_STMT
# （DOS AH=3A，鄰 id102 Kill/105 MkDir/106 Name），原
# DISPATCH_125_GUESS 升級。VB2 0EC2：mov ax,006A 落入 0EC5
# LONG_TO_INT_CHECK 本體（pop ax/cwd/pop cx/cmp 高字），同
# VB3 0EC2 定案，原 LONG_CHECK_GUESS 升級。VB2 0F25/0EB9
# Str$ stub（mov ax,006A call 6BEE db45/db44 = id70/id69，
# 同 VB3 0F25 STR_LONG_FN/0EB9 STR_FN 定案；0F25 後 FPU
# 精度捨入尾），原 DISPATCH_69_GUESS（id 誤計）升級。
VB2_LABELS.update({
    0x0EC2: 'LONG_TO_INT_CHECK',
    0x0F25: 'STR_LONG_FN',
    0x0EB9: 'STR_FN',
})
VB3_SEMANTICS.update({
    0x7759: ('CALL', 'ASSIGN_VARIANT_REF（dispatch id29 tag 分派存入，同 VB2 6A0F）'),
    0x74F6: ('EXPR', 'HEX_FN（dispatch id66 Hex$，同 VB2 67BA）'),
    0x540D: ('CALL', 'RMDIR_STMT（dispatch id125 RmDir，同 VB2 510D）'),
})

'''
s=s.replace(anchor,block+anchor)
io.open(p,'w',encoding='utf-8').write(s)
print('applied')
