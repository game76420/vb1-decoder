#!/usr/bin/env python3
"""v40C 第五批：id93 Seek、VB3 id96 Loc 更正、COERCE_TAG 前綴。"""
import io
p='vb1_decoder.py'; s=io.open(p,encoding='utf-8').read()
anchor='def vb23_token_semantics(version, tok):'
assert s.count(anchor)==1
block='''# --- 第四十輪 C 第五批：檔案函式群定案 + COERCE_TAG 前綴 ---
# dispatch id82 FileAttr 定案後，檔案函式群 id91 EOF/92 Input$/
# 94 LOF/95 FreeFile/96 Loc 皆定案，id93 為群中唯一未定者，
# 恆一檔案號引數回 Long 位置（SEEKER PUSH_1 後 *128、
# PrintVB 語境），即 Seek(檔案號) 函式形（Seek 敘述形為
# id129 SEEK_STMT 兩引數，異形）。VB3 362B 同 id96 原標
# SEEK_FN 推定與 VB2 34A5 LOC_FN 定案衝突，依跨版 id 穩定
# 更正為 LOC_FN（渲染更正，計數不變）。VB3 10D4 mov ax,006A
# 前綴落入 10D7 COERCE_VARIANT_INT_B 本體（di=1009 pop tag
# 表分派 Variant->Integer），原 COERCE_TAG_GUESS 升級。
VB2_LABELS.update({
    0x3499: 'SEEK_FN',
})
VB3_SEMANTICS.update({
    0x361F: ('EXPR', 'SEEK_FN（dispatch id93 Seek 檔案位置）'),
    0x362B: ('EXPR', 'LOC_FN（dispatch id96 Loc 檔案位置，同 VB2 34A5）'),
    0x10D4: ('EXPR', 'COERCE_VARIANT_INT_B（mov ax,006A 前綴落入 10D7 本體）'),
})

'''
s=s.replace(anchor,block+anchor)
io.open(p,'w',encoding='utf-8').write(s)
print('ok')
