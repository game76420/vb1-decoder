' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 7/None)

Sub seg7_Proc0()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    If (seg7_Proc10()) Then  ' @0x2；間接呼叫 id2 模板命中 desc=0xc48
        global_0038.method_15(global_003a)  ' @0x10；method_15 推定 Show（Tier B 名稱）
        global_003e.method_15(global_003a)  ' @0x32；method_15 推定 Show（Tier B 名稱）
    End If
End Sub

Sub seg7_Proc1()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    For local_0040 = 0 To (global_0016 - 1)  ' @0x60
        var_seg7_001e(local_0040).field_001c = 0  ' @0x76
        var_seg7_001e(local_0040).field_string_0014 = ""  ' @0x88
        var_seg7_001e(local_0040).field_0024 = (-1.0#)  ' @0xa2
        var_seg7_001e(local_0040).field_002c = 0  ' @0xbe
    Next local_0040  ' @0xd0
End Sub

Function seg7_Proc2(arg1 As Variant, arg2 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；部分型別未分類，Variant 推定明標）
    If ((local_0046.field_001c > local_004a.field_001c)) = False Then GoTo @0x108  ' 保留標籤：target_mid_stmt；@0xe4
    local_0042 = 1  ' @0xfc
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x104
    If ((local_0046.field_001c < local_004a.field_001c)) = False Then GoTo Label_0130  ' 保留標籤：unreachable_part
    local_0042 = (-1)  ' @0x120
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x12a
    Label_0130:  ' 保留標籤（結構化證據不足）
    If ((local_0046 < local_004a)) = False Then GoTo @0x154  ' 保留標籤：target_mid_stmt；@0x130
    local_0042 = 1  ' @0x148
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x150
    If ((local_0046 > local_004a)) = False Then GoTo Label_017c  ' 保留標籤：unreachable_part
    local_0042 = (-1)  ' @0x16c
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x176
    Label_017c:  ' 保留標籤（結構化證據不足）
    If ((local_0046.field_002c < local_004a.field_002c)) = False Then GoTo @0x1a0  ' 保留標籤：target_mid_stmt；@0x17c
    local_0042 = 1  ' @0x194
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x19c
    If ((local_0046.field_002c > local_004a.field_002c)) = False Then GoTo Label_01c8  ' 保留標籤：unreachable_part
    local_0042 = (-1)  ' @0x1b8
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x1c2
    Label_01c8:  ' 保留標籤（結構化證據不足）
    local_0042 = 0  ' @0x1c8
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Sub seg7_Proc3(arg1 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；部分型別未分類，Variant 推定明標）
    local_0054.field_string_0014 = local_004c  ' @0x1e4
    local_0054.field_001c = seg5_Proc1()  ' @0x1f2；間接呼叫 id2 模板命中 desc=0x848
    local_0054.field_0024 = seg8_Proc0()  ' @0x204；間接呼叫 id2 模板命中 desc=0xcf8
    local_0054.field_002c = seg4_Proc13()  ' @0x216；間接呼叫 id2 模板命中 desc=0x410
    Call seg7_Proc11()  ' @0x228
    For local_004e = 0 To (global_0016 - 1)  ' @0x230
        If ((seg7_Proc2(local_0054, var_seg7_001e(local_004e)) >= 0)) Then  ' @0x246；間接呼叫 id2 模板命中 desc=0xa18
            For local_0050 = (global_0016 - 2) To local_004e Step (-1)  ' @0x266
                var_seg7_001e((local_0050 + 1)) = var_seg7_001e(local_0050)  ' @0x282
            Next local_0050  ' @0x29c
            var_seg7_001e(local_004e) = local_0054  ' @0x2a8
            Call seg7_Proc13()  ' @0x2b8
            var_seg7_0034 = local_004e  ' @0x2c0
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2ca
        End If
    Next local_004e  ' @0x2d4
    var_seg7_0034 = (-1)  ' @0x2e0
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Function seg7_Proc4(ByVal arg1 As String)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    Open local_005e For mode_4 As #1  ' @0x2f2
    local_0060 = (LOF(1) <> 0)  ' @0x300
    Close #1  ' @0x310
    If ((Not local_0060)) Then  ' @0x31a
        Kill local_005e  ' @0x326
    End If
    local_005c = local_0060  ' @0x332
End Function

Function seg7_Proc5(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_0062 = var_seg7_001e(local_0064).field_002c  ' @0x344
End Function

Function seg7_Proc6(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_0066 = var_seg7_001e(local_0068).field_string_0014  ' @0x360
End Function

Function seg7_Proc7(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_006a = var_seg7_001e(local_006c).field_001c  ' @0x37c
End Function

Function seg7_Proc8(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_006e = var_seg7_001e(local_0070)  ' @0x398
End Function

Function seg7_Proc9()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_0072 = global_0034  ' @0x3b4
End Function

Function seg7_Proc10()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_007e.field_string_0014 = ""  ' @0x3c8
    local_007e.field_001c = seg5_Proc1()  ' @0x3dc；間接呼叫 id2 模板命中 desc=0x848
    local_007e.field_0024 = seg8_Proc0()  ' @0x3ee；間接呼叫 id2 模板命中 desc=0xcf8
    local_007e.field_002c = seg4_Proc13()  ' @0x400；間接呼叫 id2 模板命中 desc=0x410
    Call seg7_Proc11()  ' @0x412
    For local_007a = 0 To (global_0016 - 1)  ' @0x41a
        If ((seg7_Proc2(local_007e, var_seg7_001e(local_007a)) >= 0)) Then  ' @0x430；間接呼叫 id2 模板命中 desc=0xa18
            local_0076 = -1  ' @0x450
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x45a
        End If
    Next local_007a  ' @0x464
    local_0076 = 0  ' @0x470
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Sub seg7_Proc11()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_variant_1 = seg7_Proc4(var_seg7_0018)  ' @0x482；間接呼叫 id2 模板命中 desc=0xaf8
    If (seg7_Proc4(var_seg7_0018)) Then
        Open var_seg7_0018 For mode_4 As #1  ' @0x49e
        For local_0080 = 0 To (global_0016 - 1)  ' @0x4ac
            local_0084.field_0020 = 1  ' @0x4c2
            var_seg7_001e(local_0080) = local_0084  ' @0x4d0
        Next local_0080  ' @0x4e0
        Close #1  ' @0x4ec
    Else
        Call seg7_Proc1()  ' @0x4fc
    End If
End Sub

Sub seg7_Proc12()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg7_0034 = (-1)  ' @0x510
End Sub

Sub seg7_Proc13()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    Open var_seg7_0018 For mode_4 As #1  ' @0x522
    For local_0086 = 0 To (global_0016 - 1)  ' @0x530
        var_seg7_008a = var_seg7_001e(local_0086)  ' @0x546
        local_008a.field_0020 = 1  ' @0x556
    Next local_0086  ' @0x564
    Close #1  ' @0x570
End Sub

