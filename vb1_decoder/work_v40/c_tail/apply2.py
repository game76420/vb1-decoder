#!/usr/bin/env python3
"""v40C 第二批：GRAPHICS_ARC_FRAME/GRAPHICS_FRAME 定案為 Scale 敘述。"""
import io
p='vb1_decoder.py'; s=io.open(p,encoding='utf-8').read()
anchor='def vb23_token_semantics(version, tok):'
assert s.count(anchor)==1 and 'SCALE_SINGLE' not in s
block='''# --- 第四十輪 C 第二批：Scale 敘述定案（原 GRAPHICS_ARC/FRAME GUESS）---
# 證據（dis_gfx/dis_gfx3/dis_gfx3b.log + 語境）：VB2 2814 Single
# 形（FPU 四座標、fsub st(2) 差值、call 28AE 取物件尺寸、
# fidivr 縮放比、fstps frame 槽 1a/1e/22/26、差值槽 24/28、
# jmp 27EB frame 九字複製至物件）、2875 Integer 形（pop 四
# Integer、差值零跳錯誤 2384、ax=0）、27CC 預設形（原點 0、
# 寬高 1、旗標 [bp+18]=1）；三者皆 Scale 座標系設定，堆疊序
# [x1,y1,x2,y2]（2875 pop 序與槽位對應證實）。VB3 同構偏移
# +0x1C：2830 Single、2891 Integer（原 GRAPHICS_FRAME_GUESS）、
# 27E8 預設。ONETOUCH Form_Resize/繪圖程序 Scale 語境吻合。
VB2_LABELS.update({
    0x2814: 'SCALE_SINGLE',
    0x2875: 'SCALE_INT',
    0x27CC: 'SCALE_DEFAULT',
})
VB3_SEMANTICS.update({
    0x2830: ('CALL', 'SCALE_SINGLE（FPU 四座標差值/縮放比 frame）'),
    0x2891: ('CALL', 'SCALE_INT（pop 四 Integer 差值 frame）'),
    0x27E8: ('CALL', 'SCALE_DEFAULT（原點 0 寬高 1 預設座標系）'),
})

'''
s=s.replace(anchor,block+anchor)
old='''        elif m == "GFX_COLOR_SET":'''
assert s.count(old)==1
new='''        elif m in ("SCALE_SINGLE", "SCALE_INT", "SCALE_DEFAULT"):
            # v40C Scale 敘述：堆疊 [x1,y1,x2,y2]（預設形無座標），
            # 物件由 GFX_FRAME_OPEN frame 承載。
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_NO_OBJ"] += 1
            obj = gfx["obj"]
            gfx = gfx_stack.pop() if gfx_stack else None
            stats["scale_stmt"] += 1
            if m == "SCALE_DEFAULT":
                return f"{obj}.Scale"
            _y2, _x2, _y1, _x1 = (pop("scale_y2"), pop("scale_x2"),
                                  pop("scale_y1"), pop("scale_x1"))
            return f"{obj}.Scale ({_x1}, {_y1})-({_x2}, {_y2})"
        elif m == "GFX_COLOR_SET":'''
s=s.replace(old,new)
io.open(p,'w',encoding='utf-8').write(s)
print('applied')
