#!/usr/bin/env python3
"""v40C 第四批：id29 前綴入口、id82 FileAttr、id7 Environ 索引形。"""
import io
p='vb1_decoder.py'; s=io.open(p,encoding='utf-8').read()
anchor='def vb23_token_semantics(version, tok):'
assert s.count(anchor)==1
block='''# --- 第四十輪 C 第四批：GUESS 逐類定案（續）---
# VB3 7753 ASSIGN_VARIANT_REF 前綴入口（xor ax/push ax/
# mov ax,009B 落入 7759 dispatch id29 本體，InvestorsToolkit/
# ADDER30 [value,target_ref] 指派語境）。dispatch id82
# FileAttr（VB2 入口 3487/VB3 360D，檔案函式群 id91 EOF/
# 92 Input$/93 Seek/94 LOF/95 FreeFile/96 Loc 中唯一未定者；
# FontMonster 恆 [檔案號,2] 兩引數回 Long 存 Integer，
# FileAttr(filenumber,2)=DOS handle 語境吻合）。dispatch
# id7 Environ$ 索引形（VB2 4FD9/VB3 52A3，緊鄰 id8 Environ$
# 名稱形 4FDF/52A9；恆 Integer 引數回字串，EMAIL 環境字串
# 串接 CRLF 語境，Environ(n) 回第 n 條 NAME=value）。
VB2_LABELS.update({
    0x3487: 'FILEATTR_FN',
    0x4FD9: 'ENVIRON_FN_IDX',
})
VB3_SEMANTICS.update({
    0x7753: ('CALL', 'ASSIGN_VARIANT_REF（ax=009B 前綴落入 id29 本體）'),
    0x360D: ('EXPR', 'FILEATTR_FN（dispatch id82 FileAttr 檔案號/型別）'),
    0x52A3: ('EXPR', 'ENVIRON_FN_IDX（dispatch id7 Environ$ 索引形）'),
})

'''
s=s.replace(anchor,block+anchor)
old='''        elif m == "ENVIRON_FN":'''
assert s.count(old)==1
# 先看該分支形狀再插入（apply 腳本內 assert 保護）
import re
m=re.search(r'        elif m == "ENVIRON_FN":\n(?:.*\n)*?        elif ',s)
print(m.group(0)[:400] if m else 'NO MATCH')
io.open(p,'w',encoding='utf-8').write(s)
