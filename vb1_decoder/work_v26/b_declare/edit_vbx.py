# v26 B 路 VBX 型別定案（decoder + GUI 同步）
# 證據：38 支子集串流逐位元組判讀，整鏈走完+值域合理+多例一致
for p in ("vb1_decoder.py", "vb1_gui.py"):
    s = open(p, encoding="utf-8").read()

    # 新型別 u16arr（u16 count + count*u16 資料陣列，GRAPH
    # GraphData 尾段）與 str16（u16 長度字串，MListBox 欄寬表
    # "04.56"）解析支援
    old = '''            elif typ == "vsblob11":'''
    new = '''            elif typ == "u16arr":
                # 第二十六輪 B：u16 count + count*u16 資料陣列
                # （GRAPH prop81 GraphData：04 00 後 4 個 u16
                # 值，WINTRIV/InvestorsToolkit 3/3 整鏈走完）
                _n = struct.unpack_from("<H", stream, pos)[0]
                pos += 2
                val = list(struct.unpack_from(
                    "<%dH" % _n, stream, pos))
                pos += 2 * _n
            elif typ == "str16":
                # 第二十六輪 B：u16 長度字串（MListBox prop72
                # 欄寬表 "04.56"，HebrewCalendar 5/5 整鏈走完；
                # 主表 str 誤讀首字節長度留 '6' 假 pid54）
                _n = struct.unpack_from("<H", stream, pos)[0]
                pos += 2
                if pos + _n > len(stream):
                    return _ret(False, "str16-overrun %d" % pid)
                val = stream[pos:pos + _n].decode("latin1")
                pos += _n
            elif typ == "vsblob11":'''
    assert old in s, p
    s = s.replace(old, new, 1)

    # 主表型別：csPicture 全鏈（MultiLabel 3/3）、GRAPH
    # DrawMode 等 u8 + 資料尾段 pids（WINTRIV/Investors 3/3）
    old = '''_fp_pt(["VBX:TxtWnd"], [13], "u16")'''
    new = '''_fp_pt(["VBX:TxtWnd"], [13], "u16")
# 第二十六輪 B：VBX EV 未解串流整鏈走完定案（38 支子集）。
# csPicture 21/30/37/49/56/58/59/63=u8、40-43/48/50=i32
# （50 為 f32 1.0 位元組，僅定寬）、52=u16，MultiLabel 3/3
# 整鏈走完至 ff 尾段，EV(22,25) 缺存判預設。
# GRAPH 35/37/40/41=u8（MODEL DrawMode/RandomData/Labels/
# LegendStyle）、81=u16arr GraphData 陣列、107-117=u16 尾段
# 槽，WINTRIV/InvestorsToolkit 3/3 整鏈走完，EV(6,7) 預設。
_fp_pt(["VBX:csPicture"], [21, 30, 37, 49, 56, 58, 59, 63], "u8")
_fp_pt(["VBX:csPicture"], [40, 41, 42, 43, 48, 50], "i32")
_fp_pt(["VBX:csPicture"], [52], "u16")
_fp_pt(["VBX:GRAPH"], [35, 37, 40, 41], "u8")
_fp_pt(["VBX:GRAPH"], list(range(107, 118)), "u16")
_fp_pt(["VBX:GRAPH"], [81], "u16arr")'''
    assert old in s, p
    s = s.replace(old, new, 1)

    # Grid variant 擴充：17=u8 空白槽（主表 u16 誤讀使後續
    # pid 錯位，Parsec/WealthPartner/VirtualElectronic/
    # GradeBook 位元組對照）、49=u16、54=i32、0=u8 尾槽；
    # MListBox variant：50=u8（52=u16 300/1560 值域合理）、
    # 72=str16，HebrewCalendar 5/5 整鏈走完。
    old = '''    "VBX:Grid": [{39: "pic", 41: "u8", 5: "u8", 7: "u8",
                  48: "u16"}],'''
    new = '''    # 第二十六輪 B 擴充：17=u8 空白槽、49=u16、54=i32、
    # 0=u8 尾槽（GradeBook/MathWiz/Parsec 等 6/6 走完）
    "VBX:Grid": [{39: "pic", 41: "u8", 5: "u8", 7: "u8",
                  48: "u16", 17: "u8", 49: "u16", 54: "i32",
                  0: "u8"}],
    # 第二十六輪 B：MListBox 50=u8/72=str16（HebrewCalendar
    # 5/5 整鏈走完，EV(4,23) 缺存判預設）
    "VBX:MListBox": [{50: "u8", 72: "str16"}],'''
    assert old in s, p
    s = s.replace(old, new, 1)
    open(p, "w", encoding="utf-8").write(s)
    print(p, "vbx edits ok")
