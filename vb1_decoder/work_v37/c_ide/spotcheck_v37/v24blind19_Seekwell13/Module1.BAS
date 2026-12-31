' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 4/None)

Declare Function sendmessage Lib "User." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByVal arg4 As Long) As Long
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 4 處、寬度唯一解 4 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；arg3=Integer[強推定]；arg4=Long[證實]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=10B

Function seg4_Proc0(arg1 As Variant) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；部分型別未分類，Variant 推定明標）
    On Error GoTo @0x738  ' @0x2
    local_00b2.prop_00 = "Fieldspec"  ' @0x8
    local_00ba.prop_04 = "Table"  ' @0x26
    local_00ba.prop_03 = 10  ' @0x40
    local_00ba.prop_06 = 30  ' @0x4e
    local_00b2.prop_07.method_38(local_00ba)  ' @0x5e
    local_00be.prop_04 = "Field"  ' @0x86
    local_00be.prop_03 = 10  ' @0xa0
    local_00be.prop_06 = 30  ' @0xae
    local_00b2.prop_07.method_38(local_00be)  ' @0xbe
    local_00c2.prop_04 = "Format"  ' @0xe6
    local_00c2.prop_03 = 10  ' @0x102
    local_00c2.prop_06 = 60  ' @0x110
    local_00b2.prop_07.method_38(local_00c2)  ' @0x120
    local_00c6.prop_04 = "Mask"  ' @0x148
    local_00c6.prop_03 = 10  ' @0x162
    local_00c6.prop_06 = 60  ' @0x170
    local_00b2.prop_07.method_38(local_00c6)  ' @0x180
    local_00ca.prop_04 = "IntegrityTbl"  ' @0x1a8
    local_00ca.prop_03 = 10  ' @0x1ca
    local_00ca.prop_06 = 30  ' @0x1d8
    local_00b2.prop_07.method_38(local_00ca)  ' @0x1e8
    local_00ce.prop_04 = "IntegrityIdx"  ' @0x210
    local_00ce.prop_03 = 10  ' @0x232
    local_00ce.prop_06 = 30  ' @0x240
    local_00b2.prop_07.method_38(local_00ce)  ' @0x250
    local_00d2.prop_04 = "Xposition"  ' @0x278
    local_00d2.prop_03 = 3  ' @0x296
    local_00b2.prop_07.method_38(local_00d2)  ' @0x2a4
    local_00d6.prop_04 = "YPosition"  ' @0x2cc
    local_00d6.prop_03 = 3  ' @0x2ea
    local_00b2.prop_07.method_38(local_00d6)  ' @0x2f8
    local_00da.prop_04 = "Tabsequence"  ' @0x320
    local_00da.prop_03 = 3  ' @0x340
    local_00b2.prop_07.method_38(local_00da)  ' @0x34e
    local_00de.prop_04 = "Useflag"  ' @0x376
    local_00de.prop_03 = 3  ' @0x392
    local_00b2.prop_07.method_38(local_00de)  ' @0x3a0
    local_00b6.prop_00 = "Main"  ' @0x3c8
    local_00b6.prop_01 = "Table;Field"  ' @0x3e2
    local_00b6.prop_02 = -1  ' @0x402
    local_00b6.prop_03 = -1  ' @0x410
    local_00b2.prop_08.method_38(local_00b6)  ' @0x41e
    local_00ae.prop_06.method_38(local_00b2)  ' @0x446
    local_00b2.prop_00 = "Tablelink"  ' @0x46e
    local_00ba.prop_04 = "Hometable"  ' @0x48c
    local_00ba.prop_03 = 10  ' @0x4aa
    local_00ba.prop_06 = 30  ' @0x4b8
    local_00b2.prop_07.method_38(local_00ba)  ' @0x4c8
    local_00be.prop_04 = "ForeignTable"  ' @0x4f0
    local_00be.prop_03 = 10  ' @0x512
    local_00be.prop_06 = 30  ' @0x520
    local_00b2.prop_07.method_38(local_00be)  ' @0x530
    local_00c2.prop_04 = "Homefield"  ' @0x558
    local_00c2.prop_03 = 10  ' @0x576
    local_00c2.prop_06 = 30  ' @0x584
    local_00b2.prop_07.method_38(local_00c2)  ' @0x594
    local_00c6.prop_04 = "Foreignfield"  ' @0x5bc
    local_00c6.prop_03 = 10  ' @0x5de
    local_00c6.prop_06 = 30  ' @0x5ec
    local_00b2.prop_07.method_38(local_00c6)  ' @0x5fc
    local_00ca.prop_04 = "Prompt"  ' @0x624
    local_00ca.prop_03 = 10  ' @0x640
    local_00ca.prop_06 = 50  ' @0x64e
    local_00b2.prop_07.method_38(local_00ca)  ' @0x65e
    local_00b6.prop_00 = "Main"  ' @0x686
    local_00b6.prop_01 = "Hometable;Foreigntable"  ' @0x6a0
    local_00b6.prop_02 = -1  ' @0x6cc
    local_00b6.prop_03 = -1  ' @0x6da
    local_00b2.prop_08.method_38(local_00b6)  ' @0x6e8
    local_00ae.prop_06.method_38(local_00b2)  ' @0x710
    If ((Err <> 0)) Then  ' @0x740
        global_00e2.prop_08 = (0)  ' @0x74c
        MsgBox Error$(Err), 0, -1  ' @0x75a
    End If
    local_00b2.prop_07.method_38(local_00ca)  ' @0x774
End Function

Sub seg4_Proc1()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x7b0
    var_seg4_0064(0, 0) = 19.2#  ' @0x7b6
    var_seg4_0064(1, 0) = 1  ' @0x7ce
    var_seg4_0064(2, 0) = 2.5#  ' @0x7de
    var_seg4_0064(3, 0) = 480  ' @0x7f6
    var_seg4_0064(4, 0) = 19.2#  ' @0x808
    var_seg4_0064(32, 0) = "011000100"  ' @0x820
    var_seg4_0064(36, 0) = "010101000"  ' @0x842
    var_seg4_0064(37, 0) = "000101010"  ' @0x864
    var_seg4_0064(42, 0) = "010010100"  ' @0x886
    var_seg4_0064(43, 0) = "010001010"  ' @0x8a8
    var_seg4_0064(45, 0) = "010000101"  ' @0x8ca
    var_seg4_0064(46, 0) = "110000100"  ' @0x8ec
    var_seg4_0064(47, 0) = "010100010"  ' @0x90e
    var_seg4_0064(48, 0) = "000110100"  ' @0x930
    var_seg4_0064(49, 0) = "100100001"  ' @0x952
    var_seg4_0064(50, 0) = "001100001"  ' @0x974
    var_seg4_0064(51, 0) = "101100000"  ' @0x996
    var_seg4_0064(52, 0) = "000110001"  ' @0x9b8
    var_seg4_0064(53, 0) = "100110000"  ' @0x9da
    var_seg4_0064(54, 0) = "001110000"  ' @0x9fc
    var_seg4_0064(55, 0) = "000100101"  ' @0xa1e
    var_seg4_0064(56, 0) = "100100100"  ' @0xa40
    var_seg4_0064(57, 0) = "001100100"  ' @0xa62
    var_seg4_0064(65, 0) = "100001001"  ' @0xa84
    var_seg4_0064(66, 0) = "001001001"  ' @0xaa6
    var_seg4_0064(67, 0) = "101001000"  ' @0xac8
    var_seg4_0064(68, 0) = "000011001"  ' @0xaea
    var_seg4_0064(69, 0) = "100011000"  ' @0xb0c
    var_seg4_0064(70, 0) = "001011000"  ' @0xb2e
    var_seg4_0064(71, 0) = "000001101"  ' @0xb50
    var_seg4_0064(72, 0) = "100001100"  ' @0xb72
    var_seg4_0064(73, 0) = "001001100"  ' @0xb94
    var_seg4_0064(74, 0) = "000011100"  ' @0xbb6
    var_seg4_0064(75, 0) = "100000011"  ' @0xbd8
    var_seg4_0064(76, 0) = "001000011"  ' @0xbfa
    var_seg4_0064(77, 0) = "101000010"  ' @0xc1c
    var_seg4_0064(78, 0) = "000010011"  ' @0xc3e
    var_seg4_0064(79, 0) = "100010010"  ' @0xc60
    var_seg4_0064(80, 0) = "001010010"  ' @0xc82
    var_seg4_0064(81, 0) = "000000111"  ' @0xca4
    var_seg4_0064(82, 0) = "100000110"  ' @0xcc6
    var_seg4_0064(83, 0) = "001000110"  ' @0xce8
    var_seg4_0064(84, 0) = "000010110"  ' @0xd0a
    var_seg4_0064(85, 0) = "110000001"  ' @0xd2c
    var_seg4_0064(86, 0) = "011000001"  ' @0xd4e
    var_seg4_0064(87, 0) = "111000000"  ' @0xd70
    var_seg4_0064(88, 0) = "010010001"  ' @0xd92
    var_seg4_0064(89, 0) = "110010000"  ' @0xdb4
    var_seg4_0064(90, 0) = "011010000"  ' @0xdd6
End Sub

Function seg4_Proc2(ByVal arg1 As Variant, ByVal arg2 As Variant, ByVal arg3 As Integer) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_00f0 = 99)) Then  ' @0xe00
        If ((local_00e8 <> 0)) Then  ' @0xe10
            local_00f0 = 8  ' @0xe1c
        Else
            local_00f0 = 10  ' @0xe2a
        End If
    End If
    local_00ec = UCase$(local_00ec)  ' @0xe3a
    If (((local_00ec = "LIKE") Or (local_00ec = "NOT LIKE"))) = False Then GoTo @0x10a2  ' 保留標籤：target_mid_stmt；@0xe4c
    For var_seg4_00f2 = 1 To global_0030.prop_00  ' @0xe84
        If (InStr((local_00f2 - 1), (UCase$(var_seg4_0001.prop_04) & " "))) Then  ' @0xe9c
            local_00f6 = 1  ' @0xee8
            GoTo Label_0f08  ' 保留標籤：user_goto_or_exit_unknown；@0xef2
        End If
    Next var_seg4_00f2  ' @0xefc
    Label_0f08:  ' 保留標籤（結構化證據不足）
    If (((Right$(local_00e8, 1) = "?") Or (Right$(local_00e8, 1) = "#"))) = False Then GoTo @0xf76  ' 保留標籤：target_mid_stmt；@0xf08
    local_00e8 = (("'" & local_00e8) & "'")  ' @0xf4c
    GoTo Label_1002  ' 保留標籤：branch_semantics_unverified；@0xf72
    If ((Right$(local_00e8, 1) = "'")) = False Then GoTo @0xfb6  ' 保留標籤：unreachable_part
    local_00e8 = ("'" & local_00e8)  ' @0xf9a
    GoTo Label_1002  ' 保留標籤：branch_semantics_unverified；@0xfb2
    If ((local_00f6 = 1)) = False Then GoTo Label_0fd6  ' 保留標籤：unreachable_part
    local_00e8 = local_00e8  ' @0xfc6
    GoTo Label_1002  ' 保留標籤：user_goto_or_exit_unknown；@0xfd0
    Label_0fd6:  ' 保留標籤（結構化證據不足）
    local_00e8 = (("'" & local_00e8) & "*'")  ' @0xfd6
    Label_1002:  ' 保留標籤（結構化證據不足）
    If ((Left$(local_00e8, 2) = "''")) Then  ' @0x1002
        local_00e8 = Mid$(local_00e8, 2)  ' @0x1028
    End If
    If ((Right$(local_00e8, 3) = "'*'")) Then  ' @0x1042
        local_00e8 = (Left$(local_00e8, (Len(local_00e8) - 3)) & "*'")  ' @0x1068
    End If
    GoTo Label_19a0  ' 保留標籤：branch_semantics_unverified；@0x109e
    If (((((((local_00ec = "=   IS") Or (local_00ec = "<   LESS THAN")) Or (local_00ec = "<= LESS THAN")) Or (local_00ec = ">   MORE THAN")) Or (local_00ec = ">= MORE THAN")) Or (local_00ec = "<> IS NOT"))) = False Then GoTo @0x1284  ' 保留標籤：unreachable_part
    For var_seg4_00f2 = 1 To global_0030.prop_00  ' @0x115c
        If (InStr((local_00f2 - 1), UCase$(var_seg4_0001.prop_04))) Then  ' @0x1174
            local_00f6 = 1  ' @0x11a4
            GoTo Label_11c4  ' 保留標籤：user_goto_or_exit_unknown；@0x11ae
        End If
    Next var_seg4_00f2  ' @0x11b8
    Label_11c4:  ' 保留標籤（結構化證據不足）
    If ((local_00f6 = 1)) = False Then GoTo @0x11e2  ' 保留標籤：target_mid_stmt；@0x11c4
    local_00e8 = local_00e8  ' @0x11d4
    GoTo Label_126a  ' 保留標籤：branch_semantics_unverified；@0x11de
    If (((local_00f0 = 8) And local_00e8)) = False Then GoTo @0x1222  ' 保留標籤：unreachable_part
    local_00e8 = (("#" & local_00e8) & "#")  ' @0x11f8
    GoTo Label_126a  ' 保留標籤：branch_semantics_unverified；@0x121e
    If ((local_00f0 <> 10)) = False Then GoTo Label_1240  ' 保留標籤：unreachable_part
    local_00e8 = local_00e8  ' @0x1230
    GoTo Label_126a  ' 保留標籤：user_goto_or_exit_unknown；@0x123a
    Label_1240:  ' 保留標籤（結構化證據不足）
    local_00e8 = (("'" & local_00e8) & "'")  ' @0x1240
    Label_126a:  ' 保留標籤（結構化證據不足）
    local_00ec = Left$(local_00ec, 2)  ' @0x126a
    GoTo Label_19a0  ' 保留標籤：branch_semantics_unverified；@0x1280
    If (((local_00ec = "BETWEEN") Or (local_00ec = "NOT BETWEEN"))) = False Then GoTo @0x1644  ' 保留標籤：unreachable_part
    local_00fa = InStr(UCase$(local_00e8), "AND")  ' @0x12c0
    If ((local_00fa = (0))) = False Then GoTo Label_135c  ' 保留標籤：external_entry_into_body；@0x12e2
    MsgBox "You must give two parameters, separated by the word 'and'", 0, -1  ' @0x12f2
    local_00e4 = "error"  ' @0x133c
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1352
    Label_135c:  ' 保留標籤（結構化證據不足）
    local_00fe = LTrim$(Left$(local_00e8, (local_00fa - 1)))  ' @0x135c
    local_0102 = LTrim$(Mid$(local_00e8, (InStr(UCase$(local_00e8), "AND") + 3)))  ' @0x1382
    For var_seg4_00f2 = 1 To global_0030.prop_00  ' @0x13c0
        If (InStr((local_00f2 - 1), UCase$(var_seg4_0001.prop_04))) Then  ' @0x13d8
            local_00f6 = 1  ' @0x1408
            GoTo Label_1428  ' 保留標籤：user_goto_or_exit_unknown；@0x1412
        End If
    Next var_seg4_00f2  ' @0x141c
    Label_1428:  ' 保留標籤（結構化證據不足）
    If ((local_00f6 = 1)) = False Then GoTo @0x1446  ' 保留標籤：target_mid_stmt；@0x1428
    local_00fe = local_00fe  ' @0x1438
    GoTo Label_14ea  ' 保留標籤：branch_semantics_unverified；@0x1442
    If (((local_00f0 = 8) And local_00fe)) = False Then GoTo @0x1486  ' 保留標籤：unreachable_part
    local_00fe = (("#" & local_00fe) & "#")  ' @0x145c
    GoTo Label_14ea  ' 保留標籤：branch_semantics_unverified；@0x1482
    If ((local_00f0 = 8)) = False Then GoTo @0x14a2  ' 保留標籤：unreachable_part
    local_00fe = local_00fe  ' @0x1494
    GoTo Label_14ea  ' 保留標籤：branch_semantics_unverified；@0x149e
    If ((local_00f0 <> 10)) = False Then GoTo Label_14c0  ' 保留標籤：unreachable_part
    local_00fe = local_00fe  ' @0x14b0
    GoTo Label_14ea  ' 保留標籤：user_goto_or_exit_unknown；@0x14ba
    Label_14c0:  ' 保留標籤（結構化證據不足）
    local_00fe = (("'" & local_00fe) & "'")  ' @0x14c0
    Label_14ea:  ' 保留標籤（結構化證據不足）
    local_00f6 = (0)  ' @0x14ea
    For var_seg4_00f2 = 1 To global_0030.prop_00  ' @0x14f4
        If (InStr((local_00f2 - 1), UCase$(var_seg4_0001.prop_04))) Then  ' @0x150c
            local_00f6 = 1  ' @0x153c
            GoTo Label_155c  ' 保留標籤：user_goto_or_exit_unknown；@0x1546
        End If
    Next var_seg4_00f2  ' @0x1550
    Label_155c:  ' 保留標籤（結構化證據不足）
    If ((local_00f6 = 1)) = False Then GoTo @0x157a  ' 保留標籤：target_mid_stmt；@0x155c
    local_0102 = local_0102  ' @0x156c
    GoTo Label_161e  ' 保留標籤：branch_semantics_unverified；@0x1576
    If (((local_00f0 = 8) And local_0102)) = False Then GoTo @0x15ba  ' 保留標籤：unreachable_part
    local_0102 = (("#" & local_0102) & "#")  ' @0x1590
    GoTo Label_161e  ' 保留標籤：branch_semantics_unverified；@0x15b6
    If ((local_00f0 = 8)) = False Then GoTo @0x15d6  ' 保留標籤：unreachable_part
    local_0102 = local_0102  ' @0x15c8
    GoTo Label_161e  ' 保留標籤：branch_semantics_unverified；@0x15d2
    If ((local_00f0 <> 10)) = False Then GoTo Label_15f4  ' 保留標籤：unreachable_part
    local_0102 = local_0102  ' @0x15e4
    GoTo Label_161e  ' 保留標籤：user_goto_or_exit_unknown；@0x15ee
    Label_15f4:  ' 保留標籤（結構化證據不足）
    local_0102 = (("'" & local_0102) & "'")  ' @0x15f4
    Label_161e:  ' 保留標籤（結構化證據不足）
    local_00e8 = ((local_00fe & " AND ") & local_0102)  ' @0x161e
    GoTo Label_19a0  ' 保留標籤：branch_semantics_unverified；@0x1640
    If (((local_00ec = "IN") Or (local_00ec = "NOT IN"))) = False Then GoTo @0x18d2  ' 保留標籤：unreachable_part
    Do Until ((local_00e8 = ""))  ' @0x1678；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
        local_0106 = InStr(local_00e8, ",")  ' @0x1690
        If ((local_0106 = (0))) Then  ' @0x16a8
            local_010a = LTrim$(local_00e8)  ' @0x16b8
            local_00e8 = ""  ' @0x16ca
        Else
            local_010a = LTrim$(Left$(local_00e8, (local_0106 - 1)))  ' @0x16e2
            local_00e8 = Mid$(local_00e8, (local_0106 + 1))  ' @0x1708
        End If
        local_00f6 = (0)  ' @0x172a
        For var_seg4_00f2 = 1 To global_0030.prop_00  ' @0x1734
            If (InStr((local_00f2 - 1), UCase$(var_seg4_0001.prop_04))) Then  ' @0x174c
                local_00f6 = 1  ' @0x177c
                GoTo Label_179c  ' 保留標籤：user_goto_or_exit_unknown；@0x1786
            End If
        Next var_seg4_00f2  ' @0x1790
        Label_179c:  ' 保留標籤（結構化證據不足）
        If ((local_00f6 = 1)) = False Then GoTo @0x17ba  ' 保留標籤：target_mid_stmt；@0x179c
        local_010a = local_010a  ' @0x17ac
        GoTo Label_185e  ' 保留標籤：branch_semantics_unverified；@0x17b6
        If (((local_00f0 = 8) And local_010a)) = False Then GoTo @0x17fa  ' 保留標籤：unreachable_part
        local_010a = (("#" & local_010a) & "#")  ' @0x17d0
        GoTo Label_185e  ' 保留標籤：branch_semantics_unverified；@0x17f6
        If ((local_00f0 = 8)) = False Then GoTo @0x1816  ' 保留標籤：unreachable_part
        local_010a = local_010a  ' @0x1808
        GoTo Label_185e  ' 保留標籤：branch_semantics_unverified；@0x1812
        If ((local_00f0 <> 10)) = False Then GoTo Label_1834  ' 保留標籤：unreachable_part
        local_010a = local_010a  ' @0x1824
        GoTo Label_185e  ' 保留標籤：user_goto_or_exit_unknown；@0x182e
        Label_1834:  ' 保留標籤（結構化證據不足）
        local_010a = (("'" & local_010a) & "'")  ' @0x1834
        Label_185e:  ' 保留標籤（結構化證據不足）
        local_010e = (local_010e & local_010a)  ' @0x185e
        If ((local_00e8 <> "")) Then  ' @0x186e
            local_010e = (local_010e & ",")  ' @0x1886
        End If
    Loop  ' @0x18a2
    local_00e8 = (("(" & local_010e) & ")")  ' @0x18a8
    GoTo Label_19a0  ' 保留標籤：branch_semantics_unverified；@0x18ce
    If (((local_00ec = "IS NULL") Or (local_00ec = "IS NOT NULL"))) = False Then GoTo Label_19a0  ' 保留標籤：unreachable_part
    If ((LTrim$(local_00e8) <> "")) = False Then GoTo Label_19a0  ' 保留標籤：external_entry_into_body；@0x190e
    MsgBox "With the NULL operator, the filter expression must be blank.", 0, -1  ' @0x192e
    local_00e4 = "error"  ' @0x197c
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1992
    Label_19a0:  ' 保留標籤（結構化證據不足）
    local_00e4 = ((local_00ec & " ") & local_00e8)  ' @0x19a0
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

