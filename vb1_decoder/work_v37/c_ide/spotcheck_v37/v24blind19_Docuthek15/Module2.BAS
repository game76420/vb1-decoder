' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 5/None)

Function seg5_Proc0() As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x2
    If ((global_0082 = 0)) Then  ' @0x8
        If ((Right$(global_00c0.prop_02, 1) = "\")) Then  ' @0x16
            local_00ba = (global_00c0.prop_02 & "AUTOTEXT.MDB")  ' @0x3e
        Else
            local_00ba = (global_00c0.prop_02 & "\AUTOTEXT.MDB")  ' @0x6c
        End If
        Call dispatch_46(frame_space, frame_space)  ' partial @0x98；堆疊殘留 3 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
        global_0080.method_45("AUTOTEXT")  ' @0xba；method id 原始編碼 0xc02d
        global_007c.prop_04 = "index1"  ' @0xf4
        If ((Err <> 0)) Then  ' @0x110
            MsgBox (UCase$(local_00ba) & " database does not exist."), 0, -1  ' @0x11c
            GoTo Label_047a  ' 保留標籤：branch_semantics_unverified；@0x158
        End If
        global_0082 = 1  ' @0x162
    End If
    On Error GoTo @0x46c  ' @0x16e
    Set local_00b8 = global_00c8.prop_0d.prop_34  ' @0x174
    local_00ca = ""  ' @0x188
    local_00b0 = local_00b8.prop_01  ' @0x19a
    local_00b2 = Left$(local_00b8, local_00b0)  ' @0x1aa
    local_00ca = Right$(local_00b2, 12)  ' @0x1c2
    For var_seg5_00ce = Len(local_00ca) To 1 Step (-1)  ' @0x1da
        local_00d2 = Asc(Mid$(local_00ca, local_00ce))  ' @0x1f8
        If ((((local_00d2 = 32) Or (local_00d2 = 10)) Or (local_00d2 = 9))) Then  ' @0x216
            local_00ce = (local_00ce + 1)  ' @0x240
            GoTo Label_0266  ' 保留標籤：user_goto_or_exit_unknown；@0x250
        End If
    Next var_seg5_00ce  ' @0x25a
    Label_0266:  ' 保留標籤（結構化證據不足）
    If ((local_00ce = (0))) Then  ' @0x266
        local_00ce = 1
    End If
    local_00ca = Mid$(local_00ca, local_00ce)  ' @0x27e
    If ((LTrim$(local_00ca) <> "")) Then  ' @0x296
        global_007c.method_58("=", local_00ca)  ' @0x2b6
    End If
    If ((global_007c.prop_0d = (0))) Then  ' @0x2ec
        local_00d6 = var_seg5_007c(1)  ' @0x300
    Else
        local_00d6 = "errorx"  ' @0x316
        Beep  ' @0x32e
    End If
    If ((local_00d6 = "errorx")) Then  ' @0x336
        local_00d6 = ""  ' @0x354
        GoTo Label_047a  ' 保留標籤：branch_semantics_unverified；@0x366
    Else
        If ((Asc(Left$(local_00ca, 1)) < 91)) Then  ' @0x372
            If ((Asc(Left$(local_00d6, 1)) > 91)) Then  ' @0x392
                local_00d6 = (UCase$(Left$(local_00d6, 1)) & Mid$(local_00d6, 2))  ' @0x3b2
            End If
        End If
        local_00da = Len(local_00ca)  ' @0x3ea
        local_00b8 = (local_00b0 - local_00da)  ' @0x3f8
        local_00b8 = local_00da  ' @0x40e
        local_00b8 = local_00d6  ' @0x41c
        local_00b8 = ((local_00b0 - local_00da) + Len(local_00d6))  ' @0x42a
        local_00de = Timer()  ' @0x44a
        SendKeys "{Tab}", 0  ' @0x454
    End If
    Label_047a:  ' 保留標籤（結構化證據不足）
    frame_space  ' @0x47a
End Function

Function seg5_Proc1(ByVal arg1 As String) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；型別 tag/存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x634  ' @0x486
    local_00e8 = (Len(var_seg5_00e6) - 4)  ' @0x48c
    For var_seg5_00ec = 8 To 1 Step (-1)  ' @0x4a0
        local_00f0 = Left$(var_seg5_00e6, (local_00e8 - local_00ec))  ' @0x4ba
        local_00f4 = Mid$(var_seg5_00e6, ((local_00e8 - local_00ec) + 1), local_00ec)  ' @0x4d4
        local_00f8 = Mid$(var_seg5_00e6, (local_00e8 + 1))  ' @0x4fa
        If ((local_00f4 <> 0)) Then  ' @0x514
            local_00fc = ((100000000 + Val(local_00f4)) + 1#)  ' @0x520
            local_00f4 = ("A" & local_00fc)  ' @0x53e
            local_00f4 = Right$(local_00f4, local_00ec)  ' @0x55a
            If ((Val(local_00f4) = 0#)) Then  ' @0x572
                MsgBox "Please check serial number in file name.", 0, -1  ' @0x586
            End If
            local_00e2 = ((local_00f0 & local_00f4) & local_00f8)  ' @0x5c8
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x5de
        End If
    Next var_seg5_00ec  ' @0x5e8
    MsgBox "This file name cannot be incremented.", 0, -1  ' @0x5f4
    local_00e2 = var_seg5_00e6  ' @0x62a
    Beep  ' @0x63c
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Sub seg5_Proc2()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0x824  ' @0x64e
    local_0100 = Right$(var_seg5_00a8, 4)  ' @0x654
    local_0104 = Left$(var_seg5_00a8, (Len(var_seg5_00a8) - 4))  ' @0x666
    local_010a = seg4_Proc2(local_0104, 1)  ' @0x684；間接呼叫 id2 模板命中 desc=0x598
    If ((local_010a = "error")) Then  ' @0x6a4
        MsgBox "File not found", 0, -1  ' @0x6c0
    Else
        On Error GoTo @0xfffe  ' @0x6ea
        local_010e = Dir$((local_010a & local_0100))  ' @0x6f0
        If ((Err <> 0)) Then  ' @0x706
            Beep  ' @0x712
        Else
            Err = 0  ' @0x720
            global_0114.prop_03 = (local_010a & local_0100)  ' @0x726
            If ((global_0114.prop_03.prop_39 <> (0))) Then  ' @0x73e
                Beep  ' @0x756
            Else
                global_0114.prop_03 = (0)  ' @0x764
                Call seg4_Proc3()  ' @0x776
                global_0114.prop_03 = (global_00aa * var_seg5_0116)  ' @0x77e
                global_0114.prop_01 = (0)  ' @0x79a
                global_0114.prop_03.method_4()  ' @0x7ac
                local_010e = Timer()  ' @0x7ce
                global_0114.prop_00 = ((local_010a & local_0100) & var_seg5_0118)  ' @0x7d8
                var_seg5_00a8 = global_0114.prop_03.prop_17  ' @0x7f2
                global_0114.prop_03 = ""  ' @0x806
                Err = 0  ' @0x820
                If ((Err <> 0)) Then  ' @0x82c
                    MsgBox Error$(Err), 0, -1  ' @0x838
                End If
            End If
        End If
    End If
End Sub

Sub seg5_Proc3()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0x8e4  ' @0x85a
    If ((global_011c.prop_06.prop_1b <= (global_011c.prop_06.prop_17 - 2))) Then  ' @0x860
        global_011c.prop_06 = (global_011c.prop_06.prop_1b + 1)  ' @0x888
        local_0120 = seg4_Proc5(global_011c.prop_06.prop_1b, global_011c.prop_06.prop_1c)  ' @0x8a8；間接呼叫 id2 模板命中 desc=0x640
    Else
        Beep  ' @0x8d8
    End If
    Err = 0  ' @0x8e0
    If ((Err <> 0)) Then  ' @0x8ec
        Beep  ' @0x8f8
    End If
End Sub

Sub seg5_Proc4()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x90e
    global_0114.prop_03 = 1  ' @0x914
    global_0114.prop_01 = (0)  ' @0x926
    Call seg4_Proc3()  ' @0x938
    global_0114.prop_03 = (global_00aa * var_seg5_0116)  ' @0x940
    global_0114.prop_03.method_4()  ' @0x95c
    global_0114.prop_03 = ""  ' @0x97e
    local_0124 = Timer()  ' @0x998
    global_0114.prop_00 = (global_0114.prop_03.prop_17 & var_seg5_0118)  ' @0x9a2
    ctl_4(5).prop_08 = -1  ' @0x9be
    var_seg5_00a8 = global_0114.prop_03.prop_17  ' @0x9d6
End Sub

Function seg5_Proc5(ByVal arg1 As Variant, ByVal arg2 As Variant, ByVal arg3 As Integer) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0134 = 99)) Then  ' @0x9f2
        If ((local_012c <> 0)) Then  ' @0xa02
            local_0134 = 8  ' @0xa0e
        Else
            local_0134 = 10  ' @0xa1c
        End If
    End If
    local_0130 = UCase$(local_0130)  ' @0xa2c
    If (((local_0130 = "LIKE") Or (local_0130 = "NOT LIKE"))) = False Then GoTo @0xc94  ' 保留標籤：target_mid_stmt；@0xa3e
    For var_seg5_0136 = 1 To global_002e.prop_00  ' @0xa76
        If (InStr((local_0136 - 1), (UCase$(var_seg5_0001.prop_04) & " "))) Then  ' @0xa8e
            local_013a = 1  ' @0xada
            GoTo Label_0afa  ' 保留標籤：user_goto_or_exit_unknown；@0xae4
        End If
    Next var_seg5_0136  ' @0xaee
    Label_0afa:  ' 保留標籤（結構化證據不足）
    If (((Right$(local_012c, 1) = "?") Or (Right$(local_012c, 1) = "#"))) = False Then GoTo @0xb68  ' 保留標籤：target_mid_stmt；@0xafa
    local_012c = (("'" & local_012c) & "'")  ' @0xb3e
    GoTo Label_0bf4  ' 保留標籤：branch_semantics_unverified；@0xb64
    If ((Right$(local_012c, 1) = "'")) = False Then GoTo @0xba8  ' 保留標籤：unreachable_part
    local_012c = ("'" & local_012c)  ' @0xb8c
    GoTo Label_0bf4  ' 保留標籤：branch_semantics_unverified；@0xba4
    If ((local_013a = 1)) = False Then GoTo Label_0bc8  ' 保留標籤：unreachable_part
    local_012c = local_012c  ' @0xbb8
    GoTo Label_0bf4  ' 保留標籤：user_goto_or_exit_unknown；@0xbc2
    Label_0bc8:  ' 保留標籤（結構化證據不足）
    local_012c = (("'" & local_012c) & "*'")  ' @0xbc8
    Label_0bf4:  ' 保留標籤（結構化證據不足）
    If ((Left$(local_012c, 2) = "''")) Then  ' @0xbf4
        local_012c = Mid$(local_012c, 2)  ' @0xc1a
    End If
    If ((Right$(local_012c, 3) = "'*'")) Then  ' @0xc34
        local_012c = (Left$(local_012c, (Len(local_012c) - 3)) & "*'")  ' @0xc5a
    End If
    GoTo Label_1592  ' 保留標籤：branch_semantics_unverified；@0xc90
    If (((((((local_0130 = "=   IS") Or (local_0130 = "<   LESS THAN")) Or (local_0130 = "<= LESS THAN")) Or (local_0130 = ">   MORE THAN")) Or (local_0130 = ">= MORE THAN")) Or (local_0130 = "<> IS NOT"))) = False Then GoTo @0xe76  ' 保留標籤：unreachable_part
    For var_seg5_0136 = 1 To global_002e.prop_00  ' @0xd4e
        If (InStr((local_0136 - 1), UCase$(var_seg5_0001.prop_04))) Then  ' @0xd66
            local_013a = 1  ' @0xd96
            GoTo Label_0db6  ' 保留標籤：user_goto_or_exit_unknown；@0xda0
        End If
    Next var_seg5_0136  ' @0xdaa
    Label_0db6:  ' 保留標籤（結構化證據不足）
    If ((local_013a = 1)) = False Then GoTo @0xdd4  ' 保留標籤：target_mid_stmt；@0xdb6
    local_012c = local_012c  ' @0xdc6
    GoTo Label_0e5c  ' 保留標籤：branch_semantics_unverified；@0xdd0
    If (((local_0134 = 8) And local_012c)) = False Then GoTo @0xe14  ' 保留標籤：unreachable_part
    local_012c = (("#" & local_012c) & "#")  ' @0xdea
    GoTo Label_0e5c  ' 保留標籤：branch_semantics_unverified；@0xe10
    If ((local_0134 <> 10)) = False Then GoTo Label_0e32  ' 保留標籤：unreachable_part
    local_012c = local_012c  ' @0xe22
    GoTo Label_0e5c  ' 保留標籤：user_goto_or_exit_unknown；@0xe2c
    Label_0e32:  ' 保留標籤（結構化證據不足）
    local_012c = (("'" & local_012c) & "'")  ' @0xe32
    Label_0e5c:  ' 保留標籤（結構化證據不足）
    local_0130 = Left$(local_0130, 2)  ' @0xe5c
    GoTo Label_1592  ' 保留標籤：branch_semantics_unverified；@0xe72
    If (((local_0130 = "BETWEEN") Or (local_0130 = "NOT BETWEEN"))) = False Then GoTo @0x1236  ' 保留標籤：unreachable_part
    local_013e = InStr(UCase$(local_012c), "AND")  ' @0xeb2
    If ((local_013e = (0))) = False Then GoTo Label_0f4e  ' 保留標籤：external_entry_into_body；@0xed4
    MsgBox "You must give two parameters, separated by the word 'and'", 0, -1  ' @0xee4
    local_0128 = "error"  ' @0xf2e
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xf44
    Label_0f4e:  ' 保留標籤（結構化證據不足）
    local_0142 = LTrim$(Left$(local_012c, (local_013e - 1)))  ' @0xf4e
    local_0146 = LTrim$(Mid$(local_012c, (InStr(UCase$(local_012c), "AND") + 3)))  ' @0xf74
    For var_seg5_0136 = 1 To global_002e.prop_00  ' @0xfb2
        If (InStr((local_0136 - 1), UCase$(var_seg5_0001.prop_04))) Then  ' @0xfca
            local_013a = 1  ' @0xffa
            GoTo Label_101a  ' 保留標籤：user_goto_or_exit_unknown；@0x1004
        End If
    Next var_seg5_0136  ' @0x100e
    Label_101a:  ' 保留標籤（結構化證據不足）
    If ((local_013a = 1)) = False Then GoTo @0x1038  ' 保留標籤：target_mid_stmt；@0x101a
    local_0142 = local_0142  ' @0x102a
    GoTo Label_10dc  ' 保留標籤：branch_semantics_unverified；@0x1034
    If (((local_0134 = 8) And local_0142)) = False Then GoTo @0x1078  ' 保留標籤：unreachable_part
    local_0142 = (("#" & local_0142) & "#")  ' @0x104e
    GoTo Label_10dc  ' 保留標籤：branch_semantics_unverified；@0x1074
    If ((local_0134 = 8)) = False Then GoTo @0x1094  ' 保留標籤：unreachable_part
    local_0142 = local_0142  ' @0x1086
    GoTo Label_10dc  ' 保留標籤：branch_semantics_unverified；@0x1090
    If ((local_0134 <> 10)) = False Then GoTo Label_10b2  ' 保留標籤：unreachable_part
    local_0142 = local_0142  ' @0x10a2
    GoTo Label_10dc  ' 保留標籤：user_goto_or_exit_unknown；@0x10ac
    Label_10b2:  ' 保留標籤（結構化證據不足）
    local_0142 = (("'" & local_0142) & "'")  ' @0x10b2
    Label_10dc:  ' 保留標籤（結構化證據不足）
    local_013a = (0)  ' @0x10dc
    For var_seg5_0136 = 1 To global_002e.prop_00  ' @0x10e6
        If (InStr((local_0136 - 1), UCase$(var_seg5_0001.prop_04))) Then  ' @0x10fe
            local_013a = 1  ' @0x112e
            GoTo Label_114e  ' 保留標籤：user_goto_or_exit_unknown；@0x1138
        End If
    Next var_seg5_0136  ' @0x1142
    Label_114e:  ' 保留標籤（結構化證據不足）
    If ((local_013a = 1)) = False Then GoTo @0x116c  ' 保留標籤：target_mid_stmt；@0x114e
    local_0146 = local_0146  ' @0x115e
    GoTo Label_1210  ' 保留標籤：branch_semantics_unverified；@0x1168
    If (((local_0134 = 8) And local_0146)) = False Then GoTo @0x11ac  ' 保留標籤：unreachable_part
    local_0146 = (("#" & local_0146) & "#")  ' @0x1182
    GoTo Label_1210  ' 保留標籤：branch_semantics_unverified；@0x11a8
    If ((local_0134 = 8)) = False Then GoTo @0x11c8  ' 保留標籤：unreachable_part
    local_0146 = local_0146  ' @0x11ba
    GoTo Label_1210  ' 保留標籤：branch_semantics_unverified；@0x11c4
    If ((local_0134 <> 10)) = False Then GoTo Label_11e6  ' 保留標籤：unreachable_part
    local_0146 = local_0146  ' @0x11d6
    GoTo Label_1210  ' 保留標籤：user_goto_or_exit_unknown；@0x11e0
    Label_11e6:  ' 保留標籤（結構化證據不足）
    local_0146 = (("'" & local_0146) & "'")  ' @0x11e6
    Label_1210:  ' 保留標籤（結構化證據不足）
    local_012c = ((local_0142 & " AND ") & local_0146)  ' @0x1210
    GoTo Label_1592  ' 保留標籤：branch_semantics_unverified；@0x1232
    If (((local_0130 = "IN") Or (local_0130 = "NOT IN"))) = False Then GoTo @0x14c4  ' 保留標籤：unreachable_part
    Do Until ((local_012c = ""))  ' @0x126a；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
        local_014a = InStr(local_012c, ",")  ' @0x1282
        If ((local_014a = (0))) Then  ' @0x129a
            local_014e = LTrim$(local_012c)  ' @0x12aa
            local_012c = ""  ' @0x12bc
        Else
            local_014e = LTrim$(Left$(local_012c, (local_014a - 1)))  ' @0x12d4
            local_012c = Mid$(local_012c, (local_014a + 1))  ' @0x12fa
        End If
        local_013a = (0)  ' @0x131c
        For var_seg5_0136 = 1 To global_002e.prop_00  ' @0x1326
            If (InStr((local_0136 - 1), UCase$(var_seg5_0001.prop_04))) Then  ' @0x133e
                local_013a = 1  ' @0x136e
                GoTo Label_138e  ' 保留標籤：user_goto_or_exit_unknown；@0x1378
            End If
        Next var_seg5_0136  ' @0x1382
        Label_138e:  ' 保留標籤（結構化證據不足）
        If ((local_013a = 1)) = False Then GoTo @0x13ac  ' 保留標籤：target_mid_stmt；@0x138e
        local_014e = local_014e  ' @0x139e
        GoTo Label_1450  ' 保留標籤：branch_semantics_unverified；@0x13a8
        If (((local_0134 = 8) And local_014e)) = False Then GoTo @0x13ec  ' 保留標籤：unreachable_part
        local_014e = (("#" & local_014e) & "#")  ' @0x13c2
        GoTo Label_1450  ' 保留標籤：branch_semantics_unverified；@0x13e8
        If ((local_0134 = 8)) = False Then GoTo @0x1408  ' 保留標籤：unreachable_part
        local_014e = local_014e  ' @0x13fa
        GoTo Label_1450  ' 保留標籤：branch_semantics_unverified；@0x1404
        If ((local_0134 <> 10)) = False Then GoTo Label_1426  ' 保留標籤：unreachable_part
        local_014e = local_014e  ' @0x1416
        GoTo Label_1450  ' 保留標籤：user_goto_or_exit_unknown；@0x1420
        Label_1426:  ' 保留標籤（結構化證據不足）
        local_014e = (("'" & local_014e) & "'")  ' @0x1426
        Label_1450:  ' 保留標籤（結構化證據不足）
        local_0152 = (local_0152 & local_014e)  ' @0x1450
        If ((local_012c <> "")) Then  ' @0x1460
            local_0152 = (local_0152 & ",")  ' @0x1478
        End If
    Loop  ' @0x1494
    local_012c = (("(" & local_0152) & ")")  ' @0x149a
    GoTo Label_1592  ' 保留標籤：branch_semantics_unverified；@0x14c0
    If (((local_0130 = "IS NULL") Or (local_0130 = "IS NOT NULL"))) = False Then GoTo Label_1592  ' 保留標籤：unreachable_part
    If ((LTrim$(local_012c) <> "")) = False Then GoTo Label_1592  ' 保留標籤：external_entry_into_body；@0x1500
    MsgBox "With the NULL operator, the filter expression must be blank.", 0, -1  ' @0x1520
    local_0128 = "error"  ' @0x156e
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1584
    Label_1592:  ' 保留標籤（結構化證據不足）
    local_0128 = ((local_0130 & " ") & local_012c)  ' @0x1592
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

