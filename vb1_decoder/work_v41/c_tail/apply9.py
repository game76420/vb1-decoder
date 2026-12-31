#!/usr/bin/env python3
"""v41C apply9: OBJECT_TEMP_RELEASE 物件指派模型。
handler kind ax=0xb..0x17 共尾 7A53: Release *addr 舊物件、
清槽, far call runtime helper (kind) 完成指派; 堆疊
[src_object, addr:dst]。舊版只 pop addr, src 殘留累積
(WINGEN 深度逐句 +1, bare_residual 152)。改 pop dst+src
渲染 Set dst = src (同 OBJECT_ASSIGN 模型)。"""
src = open('vb1_decoder.py', encoding='utf-8').read()
old = '''        elif m == "OBJECT_TEMP_RELEASE":
            # v28D: 編譯器暫存物件 Release（vtable+0x10、清槽），
            # 消費 LOAD_DESC_FARREF 推入的 far 參照，無源碼敘述。
            pop("object_temp_release")
            stats["object_temp_release"] += 1'''
new = '''        elif m == "OBJECT_TEMP_RELEASE":
            # v41C: kind ax=0xb..0x17 共尾 Release *dst 舊物件
            # 後 far call helper 完成指派；堆疊 [src, addr:dst]，
            # pop 兩者渲染 Set（舊版只 pop addr 致 src 殘留累積）。
            _dst = pop("object_temp_release")
            if stack:
                _src = pop("object_temp_release_src")
                stats["object_temp_release"] += 1
                return f"Set {_dst} = {_src}"
            stats["object_temp_release"] += 1'''
assert src.count(old) == 1; src = src.replace(old, new)
open('vb1_decoder.py', 'w', encoding='utf-8').write(src)
print('ok')
