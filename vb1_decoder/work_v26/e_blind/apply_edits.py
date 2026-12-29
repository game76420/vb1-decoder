import io
p='vb1_decoder.py'; s=open(p,encoding='utf-8').read()
def rep(old,new):
 global s
 assert s.count(old)==1,(old[:60],s.count(old)); s=s.replace(old,new)
# 1 token fixes after v25 E block
rep("""    0x4DEA: ('LOAD', 'LOAD_DESC_OBJECT_GUESS（物件描述子載入推定 Tier B）'),
})""",
"""    0x4DEA: ('LOAD', 'LOAD_DESC_OBJECT_GUESS（物件描述子載入推定 Tier B）'),
})

# --- 第二十六輪 E 新盲測（work_v26/e_blind）：handler 靜態
# 反組譯（VBRUN300 handler segment，probe_handler.log）---
# 0x0D43 IF_FALSE_INT_C：handler 與 VB2 完全同構（pop cx;
# jcxz; add sp,4; jmp d51 雙目標 Select dispatch，VB2 已
# override 4），VB3 漏 override 使模擬 operand=0，雙目標字
# 被誤讀為 unknown token 且段尾 desync（DISKERS desync 1、
# unknown 46 多為 operand 誤讀）；VB3 operand 0->4。
# 0x3654 ASSIGN_REF_MODE4：dispatch stub 家族（prefix
# 26 ad 83 f8 ff 74 01 50 + call 7958 + id byte 0x63，
# dispatch id100，同 VB2 0x34CE MODE4 與 VB3 3662/3670/
# 367E MODE6/5/7 stub 形；GIFWEB unknown 16）。
VB3_OVERRIDE.update({0x0D43: 4})
VB3_SEMANTICS.update({
    0x3654: ('STORE', 'ASSIGN_REF_MODE4（id100 helper=7958 ret=none prefix=[26 ad 83 f8 ff 74 01 50]）'),
})""")
# 2 VBX type tables after StatusBar block
rep('_fp_pt(["VBX:StatusBar"], [18], "u8")\n',
'''_fp_pt(["VBX:StatusBar"], [18], "u8")
# 第二十六輪 E 新盲測 WinShark（VB1）: 隨包 VBTOOLS.VBX
# （101,392 B，SHA-256 862e4a09…d88b）MODEL pprops 靜態
# 解析（probe_vbtools.log）定早期類別名 MhCard/Threed/
# HScroll/VScroll/Input 序號，與後期 MhCardDeck/MhThreed
# 同序（Threed 40 槽、MhCard 20 槽、H/VScroll 21 槽、
# Input 44 槽字母序即 pid 序）；型別由 WinShark 23 條串流
# 整段走完定案（修前 parse_error 21/21 控制項、修後 0；
# probe_winshark.log）。未儲存槽僅入共通代碼語意型別
# （Index u16/geom/Enabled/Visible/MousePointer/DragMode
# u8、DragIcon pic、TabIndex u16、TabStop bool、Tag str、
# Back/ForeColor color、FontName font），明標；Input
# PassChar23 僅定寬度 1（u8，str 空字串形亦走完，語意
# 歧義明標）、LinkMode17/LinkTimeOut18 u16 整鏈定案、
# TextLen29 i32=32767。VScroll 無盲測串流，MODEL 與
# HScroll 同表對稱入表（未儲存驗證，明標）。
_fp_pt(["VBX:MhCard"], [1, 9], "u16")
_fp_pt(["VBX:MhCard"], [2], "geom8")
_fp_pt(["VBX:MhCard"], [6, 7, 8, 11, 15], "u8")
_fp_pt(["VBX:MhCard"], [10, 16], "bool")
_fp_pt(["VBX:MhCard"], [14], "pic")
_fp_pt(["VBX:MhCard"], [17], "str")
_fp_pt(["VBX:MhCard"], [18], "color")
_fp_pt(["VBX:Threed"], [1, 25, 26, 27, 28, 30, 39], "u16")
_fp_pt(["VBX:Threed"], [2], "geom8")
_fp_pt(["VBX:Threed"], [6, 7, 8, 32, 34], "u8")
_fp_pt(["VBX:Threed"], [9], "pic")
_fp_pt(["VBX:Threed"], [10, 33], "str")
_fp_pt(["VBX:Threed"], [11], "font")
_fp_pt(["VBX:Threed"], [18, 19, 21, 22, 23, 24, 35], "color")
_fp_pt(["VBX:Threed"], [37], "bool")
_fp_pt(["VBX:HScroll", "VBX:VScroll"], [1, 11], "u16")
_fp_pt(["VBX:HScroll", "VBX:VScroll"], [2], "geom8")
_fp_pt(["VBX:HScroll", "VBX:VScroll"], [6, 7, 8, 9], "u8")
_fp_pt(["VBX:HScroll", "VBX:VScroll"], [10], "pic")
_fp_pt(["VBX:HScroll", "VBX:VScroll"], [12], "bool")
_fp_pt(["VBX:HScroll", "VBX:VScroll"], [13], "str")
_fp_pt(["VBX:HScroll", "VBX:VScroll"],
       [14, 15, 16, 17, 18, 19, 20], "i16")
_fp_pt(["VBX:Input"], [0, 12], "color")
_fp_pt(["VBX:Input"], [1, 4, 5, 21, 23, 32, 34, 36], "u8")
_fp_pt(["VBX:Input"], [3], "pic")
_fp_pt(["VBX:Input"], [8], "font")
_fp_pt(["VBX:Input"], [14, 17, 18, 25], "u16")
_fp_pt(["VBX:Input"], [15], "geom8")
_fp_pt(["VBX:Input"], [16, 19, 20, 27], "str")
_fp_pt(["VBX:Input"], [26, 35, 39], "bool")
_fp_pt(["VBX:Input"], [29], "i32")
''')
# 3 color map
rep('"VBX:Label3D": 3, "VBX:MhCardDeck": 18,',
    '"VBX:Label3D": 3, "VBX:MhCardDeck": 18,\n                    "VBX:MhCard": 18, "VBX:Threed": 18,\n                    "VBX:Input": 0,')
rep('"VBX:MhThreed": 19, "VBX:Mh3dLabel": 13,',
    '"VBX:MhThreed": 19, "VBX:Threed": 19,\n                    "VBX:Input": 12, "VBX:Mh3dLabel": 13,')
rep('"VBX:MhCardDeck": ("back_color",),',
    '"VBX:MhCardDeck": ("back_color",),\n    "VBX:MhCard": ("back_color",), "VBX:Threed": ("fore_color",),')
# 4 font prop
rep('"VBX:PicBtn": 12, "VBX:StatusBar": 11}  # PicBtn v24-E/StatusBar v25-E MODEL',
    '"VBX:PicBtn": 12, "VBX:StatusBar": 11,\n                 "VBX:Threed": 11, "VBX:Input": 8}  # PicBtn v24-E/StatusBar v25-E/Threed+Input v26-E MODEL')
# 5 EV map
rep('"VBX:MhInput": (5, 32),',
    '"VBX:MhInput": (5, 32), "VBX:Input": (5, 32),\n    "VBX:MhCard": (6, 7), "VBX:Threed": (6, 7),\n    "VBX:HScroll": (6, 7), "VBX:VScroll": (6, 7),')
# 6 caption/tab pid
rep('"VBX:StatusBar": (10,)}',
    '"VBX:StatusBar": (10,), "VBX:Threed": (33,)}')
rep('"VBX:SSCommand": 20, "VBX:MhCardDeck": 9,',
    '"VBX:SSCommand": 20, "VBX:MhCardDeck": 9, "VBX:MhCard": 9,\n                    "VBX:Threed": 39, "VBX:HScroll": 11,\n                    "VBX:VScroll": 11, "VBX:Input": 25,')
# 7 export prop names (insert before CGroupBox entry)
rep("    'VBX:CGroupBox': ('Caption',",
"""    'VBX:MhCard': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Autosize', 'CardBack', 'Value', 'Suit', 'DragIcon', 'DragMode', 'TabStop', 'Tag', 'BackColor', 'Parent'),
    'VBX:Threed': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'DragMode', 'DragIcon', 'Tag', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'BackColor', 'ForeColor', 'BorderColor', 'ShadowColor', 'LightColor', 'OuterFillColor', 'FillColor', 'InnerTop', 'InnerLeft', 'InnerRight', 'InnerBottom', 'Min', 'Max', 'Value', 'Alignment', 'Caption', 'Style', 'TextFillColor', 'TextColor', 'MultiLine', 'MousePointer', 'TabIndex'),
    'VBX:HScroll': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'DragMode', 'DragIcon', 'TabIndex', 'TabStop', 'Tag', 'LargeUp', 'LargeDown', 'Max', 'Min', 'SmallUp', 'SmallDown', 'Value'),
    'VBX:VScroll': ('Name', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'DragMode', 'DragIcon', 'TabIndex', 'TabStop', 'Tag', 'LargeUp', 'LargeDown', 'Max', 'Min', 'SmallUp', 'SmallDown', 'Value'),
    'VBX:Input': ('BackColor', 'BorderStyle', 'Name', 'DragIcon', 'DragMode', 'Enabled', 'FieldType', 'FontBold', 'FontName', 'FontSize', 'FontStrikethru', 'FontUnderline', 'ForeColor', 'Height', 'Index', 'Left', 'LinkItem', 'LinkMode', 'LinkTimeOut', 'LinkTopic', 'Mask', 'MousePointer', 'Parent', 'PassChar', 'Position', 'TabIndex', 'TabStop', 'Tag', '', 'TextLen', 'Top', 'Undo', 'Visible', 'Width', 'ScrollBars', 'MultiLine', 'Alignment', 'CaretInsert', 'CaretOverStrike', 'WordWrap', 'TextRaw', 'SelStart', 'SelLength', 'SelText'),
    'VBX:CGroupBox': ('Caption',""")
# 8 class files
rep("    'VBX:StatusBar': ('STATUS.DLL',),",
"""    'VBX:StatusBar': ('STATUS.DLL',),
    'VBX:MhCard': ('VBTOOLS.VBX',), 'VBX:Threed': ('VBTOOLS.VBX',),
    'VBX:HScroll': ('VBTOOLS.VBX',), 'VBX:VScroll': ('VBTOOLS.VBX',),
    'VBX:Input': ('VBTOOLS.VBX',),""")

# ImageMan types (GIFWEB IMVB3.VBX MODEL)
rep('_fp_pt(["VBX:Input"], [29], "i32")\n',
'''_fp_pt(["VBX:Input"], [29], "i32")
# 同輪 GIFWEB（VB3）: 隨包 IMVB3.VBX（247,424 B，SHA-256
# 803731f7…ecba）MODEL 90 槽與既有匯出名表吻合；2 條
# ImageMan 串流整段走完定案（2 BackColor color/3 geom8/
# 7 Visible/21 TabIndex u16/23 Picture u8 旗標（pic 形
# 走不完）/28-31 Scale i32/32-34,47,70,72,77-79 u8/
# 80 Quality u16+ff00 尾段），修前串流 parse_error 2/2。
# 未儲存共通槽：1 Index u16/9 DragMode/20 MousePointer
# u8、10 DragIcon pic、11 Tag str、16 TabStop bool。
_fp_pt(["VBX:ImageMan"], [1, 21, 80], "u16")
_fp_pt(["VBX:ImageMan"], [2], "color")
_fp_pt(["VBX:ImageMan"], [3], "geom8")
_fp_pt(["VBX:ImageMan"], [9, 20, 23, 32, 33, 34, 47, 70, 72,
                          77, 78, 79], "u8")
_fp_pt(["VBX:ImageMan"], [10], "pic")
_fp_pt(["VBX:ImageMan"], [11], "str")
_fp_pt(["VBX:ImageMan"], [16], "bool")
_fp_pt(["VBX:ImageMan"], [28, 29, 30, 31], "i32")
''')
rep('"VBX:MhCard": 18, "VBX:Threed": 18,',
    '"VBX:MhCard": 18, "VBX:Threed": 18, "VBX:ImageMan": 2,')
rep('"VBX:VScroll": 11, "VBX:Input": 25,',
    '"VBX:VScroll": 11, "VBX:Input": 25, "VBX:ImageMan": 21,')

open(p,'w',encoding='utf-8').write(s); print("edited ok")
