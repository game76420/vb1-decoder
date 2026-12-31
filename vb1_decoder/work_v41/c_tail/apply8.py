#!/usr/bin/env python3
"""v41C apply8: VARIANT binop 雙標籤剝除誤觸修正。
Mid$(prop, 3, Len(prop)-2) 堆疊 [prop,3,Len,2] 中 start=3
與值 2 被誤認 [A,tag,B,tag], 連彈 4 個致 underflow:mid。
真標籤形 A/B 為 Variant 寬3運算式; 加寬度條件
widths[-2]==3 且 widths[-4]==3 才剝除。"""
src = open('vb1_decoder.py', encoding='utf-8').read()
old = '''            if m.startswith("VARIANT_") and len(stack) >= 3 and \\
                    stack[-1] in ("2", "3", "4", "5", "6", "7", "8") and \\
                    stack[-3] in ("2", "3", "4", "5", "6", "7", "8"):'''
new = '''            if m.startswith("VARIANT_") and len(stack) >= 4 and \\
                    stack[-1] in ("2", "3", "4", "5", "6", "7", "8") and \\
                    stack[-3] in ("2", "3", "4", "5", "6", "7", "8") and \\
                    widths[-2] == 3 and widths[-4] == 3:
                # v41C: A/B 須 Variant 寬3，防 Mid start/值誤認標籤'''
assert src.count(old) == 1; src = src.replace(old, new)
open('vb1_decoder.py', 'w', encoding='utf-8').write(src)
print('ok')
