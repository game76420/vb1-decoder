' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 4/None)

Function seg4_Proc0(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_0094 = var_seg4_0052(local_0096).field_003c  ' @0x2
End Function

Function seg4_Proc1(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_0098 = var_seg4_0052(local_009a).field_004c  ' @0x22
End Function

Function seg4_Proc2(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_009c = var_seg4_0052(local_009e).field_0054  ' @0x42
End Function

Function seg4_Proc3(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_00a0 = var_seg4_0052(local_00a2).field_0044  ' @0x62
End Function

Function seg4_Proc4(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_00a4 = var_seg4_0052(local_00a6).field_0084  ' @0x82
End Function

Function seg4_Proc5()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg4_00ae(0, 2)  ' partial @0x9e；bare_array_fragment，降 partial（第十三輪 E）；bare 殘留未出現在下句渲染，降 partial（第十二輪 E）
    If ((seg4_Proc7() <> 3)) Then  ' @0xb2；間接呼叫 id2 模板命中 desc=0x250
        local_00a8 = 0  ' @0xc4
    Else
        local_00ac = 0  ' @0xd6
        For local_00aa = 0 To (global_002c - 1)  ' @0xde
            If (var_seg4_0052(local_00aa).field_0084) Then  ' @0xf4
                var_seg4_00ae(local_00ac) = local_00aa  ' @0x108
                local_00ac = (local_00ac + 1)  ' @0x118
            End If
        Next local_00aa  ' @0x12a
        For local_00aa = 0 To (global_008e - 1)  ' @0x136
            If ((((var_seg4_0078(local_00aa).field_009c = var_seg4_00ae(0)) And (var_seg4_0078(local_00aa).field_00a4 = var_seg4_00ae(1))) And (var_seg4_0078(local_00aa).field_00ac = var_seg4_00ae(2)))) Then  ' @0x14c
                local_00a8 = -1  ' @0x19e
                GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1a6
            End If
        Next local_00aa  ' @0x1b0
        local_00a8 = 0  ' @0x1bc
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function seg4_Proc6(arg1 As Integer, arg2 As Integer, arg3 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；部分型別未分類，Variant 推定明標）；呼叫端標記嚴格升級 3 槽（1 處可分段呼叫點標記唯一+plain 描述子+槽寬/存取一致，證實）；參數名/ByVal-ByRef 為標準慣例推定
    If (((seg4_Proc0(local_00b6) = seg4_Proc0(local_00b8)) And (seg4_Proc0(local_00b8) = seg4_Proc0(local_00ba)))) = False Then GoTo @0x216  ' 保留標籤：target_mid_stmt；@0x1cc；間接呼叫 id2 模板命中 desc=0xc8；間接呼叫 id2 模板命中 desc=0xc8；間接呼叫 id2 模板命中 desc=0xc8；間接呼叫 id2 模板命中 desc=0xc8
    local_00b4 = global_0034  ' @0x208
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x212；間接呼叫 id2 模板命中 desc=0xc8；間接呼叫 id2 模板命中 desc=0xc8；間接呼叫 id2 模板命中 desc=0xc8；間接呼叫 id2 模板命中 desc=0xc8；間接呼叫 id2 模板命中 desc=0xc8；間接呼叫 id2 模板命中 desc=0xc8
    If ((((seg4_Proc0(local_00b6) <> seg4_Proc0(local_00b8)) And (seg4_Proc0(local_00b8) <> seg4_Proc0(local_00ba))) And (seg4_Proc0(local_00b6) <> seg4_Proc0(local_00ba)))) = False Then GoTo Label_027e  ' 保留標籤：unreachable_part
    local_00b4 = global_0036  ' @0x26e
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x278
    Label_027e:  ' 保留標籤（結構化證據不足）
    local_00b4 = global_0032  ' @0x27e
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function seg4_Proc7()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_00c0 = 0  ' @0x294
    For local_00be = 0 To (global_002c - 1)  ' @0x29c
        If (var_seg4_0052(local_00be).field_0084) Then  ' @0x2b2
            local_00c0 = (local_00c0 + 1)  ' @0x2c6
        End If
    Next local_00be  ' @0x2d8
    local_00bc = local_00c0  ' @0x2e4
End Function

Sub seg4_Proc8()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg4_006c = var_seg4_003a(0)  ' @0x2f6
    For local_00c2 = 0 To (global_0068 - 2)  ' @0x304
        var_seg4_003a(local_00c2) = var_seg4_003a((local_00c2 + 1))  ' @0x31a
    Next local_00c2  ' @0x334
    var_seg4_0068 = (global_0068 - 1)  ' @0x340
End Sub

Sub seg4_Proc9()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    Call seg4_Proc23()  ' @0x356
    Do
        For local_00c4 = 0 To (global_002c - 1)  ' @0x362
            If (var_seg4_0052(local_00c4).field_0084) Then  ' @0x378
                Call seg4_Proc8()  ' @0x38c
                var_seg4_0052(local_00c4) = var_seg4_006c  ' @0x394
            End If
        Next local_00c4  ' @0x3ac
        Call seg4_Proc11()  ' @0x3b8
    Loop While (((seg4_Proc14() = 0) And (global_0068 >= 0)))  ' @0x3c0；間接呼叫 id2 模板命中 desc=0x448；Loop While 尾條件 kind48 真跳回頭
End Sub

Sub seg4_Proc10()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    For local_00c6 = 0 To (global_002c - 1)  ' @0x3e4
        var_seg4_0052(local_00c6).field_0084 = 0  ' @0x3fa
        Call seg4_Proc16(local_00c6)  ' @0x40c
    Next local_00c6  ' @0x418
End Sub

Sub seg4_Proc11()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg4_008e = 0  ' @0x42c
    For local_00c8 = 0 To (global_002c - 1)  ' @0x434
        For local_00ca = (local_00c8 + 1) To (global_002c - 1)  ' @0x44a
            For local_00cc = (local_00ca + 1) To (global_002c - 1)  ' @0x466
                If ((global_008e < (global_0030 - 1))) Then  ' @0x482
                    If ((seg4_Proc18(var_seg4_0052(local_00c8), var_seg4_0052(local_00ca), var_seg4_0052(local_00cc)) = -1)) Then  ' @0x496；間接呼叫 id2 模板命中 desc=0x4f0
                        var_seg4_0078(global_008e).field_009c = local_00c8  ' @0x4d2
                        var_seg4_0078(global_008e).field_00a4 = local_00ca  ' @0x4e6
                        var_seg4_0078(global_008e).field_00ac = local_00cc  ' @0x4fa
                        var_seg4_008e = (global_008e + 1)  ' @0x50e
                    End If
                End If
            Next local_00cc  ' @0x524
        Next local_00ca  ' @0x530
    Next local_00c8  ' @0x53c
End Sub

Function seg4_Proc12()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_00ce = global_0068  ' @0x550
End Function

Function seg4_Proc13()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_00d2 = global_0092  ' @0x564
End Function

Function seg4_Proc14()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_00d4 = global_008e  ' @0x576
End Function

Sub seg4_Proc15()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_00d8 = seg4_Proc22(0, seg4_Proc14())  ' @0x588；間接呼叫 id2 模板命中 desc=0x448；間接呼叫 id2 模板命中 desc=0x5d0
    If (global_0090) = False Then GoTo @0x5b6  ' 保留標籤：target_mid_stmt；@0x5a8
    GoTo Label_0ae6  ' 保留標籤：user_goto_or_exit_unknown；@0x5b2；Select dispatch 雙目標分支
    Select Case global_0090
    Case 0
        If ((seg4_Proc14() = 1)) Then  ' @0x5c2；間接呼叫 id2 模板命中 desc=0x448
            var_seg4_00d6 = "There is one trio right now."  ' @0x5d4
        Else
            var_seg4_00d6 = (("There are " & seg4_Proc20(seg4_Proc14())) & " trios right now.")  ' @0x606；間接呼叫 id2 模板命中 desc=0x448；間接呼叫 id2 模板命中 desc=0x560
        End If
        var_seg4_0092 = (global_0092 + 1)  ' @0x656
    Case 1
        If ((seg4_Proc6(var_seg4_0078(local_00d8), var_seg4_0078(local_00d8), var_seg4_0078(local_00d8)) = global_0036)) = False Then GoTo @0x6ea  ' 保留標籤：target_mid_stmt；@0x674；間接呼叫 id2 模板命中 desc=0x218
        var_seg4_00d6 = "One trio has three different colors."  ' @0x6b2
        GoTo Label_087c  ' 保留標籤：user_goto_or_exit_unknown；@0x6e6；間接呼叫 id2 模板命中 desc=0x678
        If ((seg4_Proc26(var_seg4_0078(local_00d8), var_seg4_0078(local_00d8), var_seg4_0078(local_00d8)) = global_0036)) = False Then GoTo @0x760  ' 保留標籤：unreachable_part
        var_seg4_00d6 = "One trio has three different shapes."  ' @0x728
        GoTo Label_087c  ' 保留標籤：user_goto_or_exit_unknown；@0x75c；間接呼叫 id2 模板命中 desc=0x640
        If ((seg4_Proc25(var_seg4_0078(local_00d8), var_seg4_0078(local_00d8), var_seg4_0078(local_00d8)) = global_0036)) = False Then GoTo @0x7d6  ' 保留標籤：unreachable_part
        var_seg4_00d6 = "One trio has three different shades."  ' @0x79e
        GoTo Label_087c  ' 保留標籤：user_goto_or_exit_unknown；@0x7d2；間接呼叫 id2 模板命中 desc=0x598
        If ((seg4_Proc21(var_seg4_0078(local_00d8), var_seg4_0078(local_00d8), var_seg4_0078(local_00d8)) = global_0036)) = False Then GoTo Label_084e  ' 保留標籤：unreachable_part
        var_seg4_00d6 = "One trio has three different shapes."  ' @0x814
        GoTo Label_087c  ' 保留標籤：user_goto_or_exit_unknown；@0x848
        Label_084e:  ' 保留標籤（結構化證據不足）
        var_seg4_00d6 = "Try later for another hint."  ' @0x84e
        Label_087c:  ' 保留標籤（結構化證據不足）
        var_seg4_0092 = (global_0092 + 1)  ' @0x87c
    Case 2
        If ((seg4_Proc6(var_seg4_0078(local_00d8), var_seg4_0078(local_00d8), var_seg4_0078(local_00d8)) = global_0034)) = False Then GoTo @0x90c  ' 保留標籤：target_mid_stmt；@0x89a；間接呼叫 id2 模板命中 desc=0x218
        var_seg4_00d6 = "One trio has all the same color."  ' @0x8d8
        GoTo Label_0aaa  ' 保留標籤：user_goto_or_exit_unknown；@0x908；間接呼叫 id2 模板命中 desc=0x678
        If ((seg4_Proc26(var_seg4_0078(local_00d8), var_seg4_0078(local_00d8), var_seg4_0078(local_00d8)) = global_0034)) = False Then GoTo @0x97e  ' 保留標籤：unreachable_part
        var_seg4_00d6 = "One trio has all the same shape."  ' @0x94a
        GoTo Label_0aaa  ' 保留標籤：user_goto_or_exit_unknown；@0x97a；間接呼叫 id2 模板命中 desc=0x640
        If ((seg4_Proc25(var_seg4_0078(local_00d8), var_seg4_0078(local_00d8), var_seg4_0078(local_00d8)) = global_0034)) = False Then GoTo @0x9f2  ' 保留標籤：unreachable_part
        var_seg4_00d6 = "One trio has all the same shading."  ' @0x9bc
        GoTo Label_0aaa  ' 保留標籤：user_goto_or_exit_unknown；@0x9ee；間接呼叫 id2 模板命中 desc=0x598
        If ((seg4_Proc21(var_seg4_0078(local_00d8), var_seg4_0078(local_00d8), var_seg4_0078(local_00d8)) = global_0034)) = False Then GoTo Label_0a70  ' 保留標籤：unreachable_part
        var_seg4_00d6 = "One trio has all the same number of shapes."  ' @0xa30
        GoTo Label_0aaa  ' 保留標籤：user_goto_or_exit_unknown；@0xa6a
        Label_0a70:  ' 保留標籤（結構化證據不足）
        var_seg4_00d6 = "One trio has all attributes different."  ' @0xa70
        Label_0aaa:  ' 保留標籤（結構化證據不足）
        var_seg4_0092 = (global_0092 + 1)  ' @0xaaa
    Case Else
        var_seg4_00d6 = "No more hints."  ' @0xac0
    End Select
    Label_0ae6:  ' 保留標籤（結構化證據不足）
    MsgBox global_00d6, (global_00da + global_00dc), "Hint"  ' @0xae6
    var_seg4_0090 = (global_0090 + 1)  ' @0xb06
End Sub

Sub seg4_Proc16(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    global_00e4.prop_1d = global_00e0  ' @0xb1c
    If ((var_seg4_0052(local_00de).field_0084 = -1)) Then  ' @0xb2c
        global_00e4.prop_1e = var_seg4_00e6  ' @0xb46
        global_00e4.prop_04 = var_seg4_00e6  ' @0xb56
    Else
        global_00e4.prop_1e = global_00e4.prop_03  ' @0xb6c
        global_00e4.prop_04 = global_00e4.prop_03  ' @0xb7e
    End If
    global_00e4.Circle ((var_seg4_0052(local_00de).field_0064, var_seg4_0052(local_00de).field_006c)), global_0074  ' @0xb94
End Sub

Sub seg4_Proc17()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    For local_00ea = 0 To (global_002c - 1)  ' @0xbd4
        Call seg4_Proc8()  ' @0xbea
        var_seg4_0052(local_00ea) = var_seg4_006c  ' @0xbf2
        var_seg4_0052(local_00ea).field_0084 = 0  ' @0xc06
        Call seg4_Proc16(local_00ea)  ' @0xc18
    Next local_00ea  ' @0xc24
    Call seg4_Proc23()  ' @0xc30
    var_seg4_0092 = 0  ' @0xc38
End Sub

Function seg4_Proc18(arg1 As Variant, arg2 As Variant, arg3 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；部分型別未分類，Variant 推定明標）
    If (((local_00f0.field_0044 = local_00f4.field_0044) And (local_00f4.field_0044 = local_00f8.field_0044))) = False Then GoTo @0xc82  ' 保留標籤：target_mid_stmt；@0xc48
    local_00fa = global_0034  ' @0xc74
    GoTo Label_0ce0  ' 保留標籤：user_goto_or_exit_unknown；@0xc7e
    If ((((local_00f0.field_0044 <> local_00f4.field_0044) And (local_00f4.field_0044 <> local_00f8.field_0044)) And (local_00f0.field_0044 <> local_00f8.field_0044))) = False Then GoTo Label_0cd2  ' 保留標籤：unreachable_part
    local_00fa = global_0036  ' @0xcc2
    GoTo Label_0ce0  ' 保留標籤：user_goto_or_exit_unknown；@0xccc
    Label_0cd2:  ' 保留標籤（結構化證據不足）
    local_00fa = global_0032  ' @0xcd2
    Label_0ce0:  ' 保留標籤（結構化證據不足）
    If (((local_00f0.field_003c = local_00f4.field_003c) And (local_00f4.field_003c = local_00f8.field_003c))) = False Then GoTo @0xd1a  ' 保留標籤：target_mid_stmt；@0xce0
    local_00fc = global_0034  ' @0xd0c
    GoTo Label_0d78  ' 保留標籤：user_goto_or_exit_unknown；@0xd16
    If ((((local_00f0.field_003c <> local_00f4.field_003c) And (local_00f4.field_003c <> local_00f8.field_003c)) And (local_00f0.field_003c <> local_00f8.field_003c))) = False Then GoTo Label_0d6a  ' 保留標籤：unreachable_part
    local_00fc = global_0036  ' @0xd5a
    GoTo Label_0d78  ' 保留標籤：user_goto_or_exit_unknown；@0xd64
    Label_0d6a:  ' 保留標籤（結構化證據不足）
    local_00fc = global_0032  ' @0xd6a
    Label_0d78:  ' 保留標籤（結構化證據不足）
    If (((local_00f0.field_004c = local_00f4.field_004c) And (local_00f4.field_004c = local_00f8.field_004c))) = False Then GoTo @0xdb2  ' 保留標籤：target_mid_stmt；@0xd78
    local_00fe = global_0034  ' @0xda4
    GoTo Label_0e10  ' 保留標籤：user_goto_or_exit_unknown；@0xdae
    If ((((local_00f0.field_004c <> local_00f4.field_004c) And (local_00f4.field_004c <> local_00f8.field_004c)) And (local_00f0.field_004c <> local_00f8.field_004c))) = False Then GoTo Label_0e02  ' 保留標籤：unreachable_part
    local_00fe = global_0036  ' @0xdf2
    GoTo Label_0e10  ' 保留標籤：user_goto_or_exit_unknown；@0xdfc
    Label_0e02:  ' 保留標籤（結構化證據不足）
    local_00fe = global_0032  ' @0xe02
    Label_0e10:  ' 保留標籤（結構化證據不足）
    If (((local_00f0.field_0054 = local_00f4.field_0054) And (local_00f4.field_0054 = local_00f8.field_0054))) = False Then GoTo @0xe4a  ' 保留標籤：target_mid_stmt；@0xe10
    local_0100 = global_0034  ' @0xe3c
    GoTo Label_0ea8  ' 保留標籤：user_goto_or_exit_unknown；@0xe46
    If ((((local_00f0.field_0054 <> local_00f4.field_0054) And (local_00f4.field_0054 <> local_00f8.field_0054)) And (local_00f0.field_0054 <> local_00f8.field_0054))) = False Then GoTo Label_0e9a  ' 保留標籤：unreachable_part
    local_0100 = global_0036  ' @0xe8a
    GoTo Label_0ea8  ' 保留標籤：user_goto_or_exit_unknown；@0xe94
    Label_0e9a:  ' 保留標籤（結構化證據不足）
    local_0100 = global_0032  ' @0xe9a
    Label_0ea8:  ' 保留標籤（結構化證據不足）
    local_00ec = ((((local_00fa <> global_0032) And (local_00fc <> global_0032)) And (local_00fe <> global_0032)) And (local_0100 <> global_0032))  ' @0xea8
End Function

Function seg4_Proc19()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg4_0108(0, 2)  ' partial @0xee4；bare_array_fragment，降 partial（第十三輪 E）；bare 殘留未出現在下句渲染，降 partial（第十二輪 E）
    If ((seg4_Proc7() <> 3)) Then  ' @0xef8；間接呼叫 id2 模板命中 desc=0x250
        var_seg4_0102 = ""  ' @0xf0a
    Else
        local_0106 = 0  ' @0xf24
        For local_0104 = 0 To (global_002c - 1)  ' @0xf2c
            If (var_seg4_0052(local_0104).field_0084) Then  ' @0xf42
                var_seg4_0108(local_0106) = local_0104  ' @0xf56
                local_0106 = (local_0106 + 1)  ' @0xf66
            End If
        Next local_0104  ' @0xf78
        If ((seg4_Proc6(var_seg4_0108(0), var_seg4_0108(1), var_seg4_0108(2)) = global_0032)) = False Then GoTo @0xfe0  ' 保留標籤：target_mid_stmt；@0xf84；間接呼叫 id2 模板命中 desc=0x218
        var_seg4_0102 = "Two cards are the same color."  ' @0xfb0
        GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0xfdc；間接呼叫 id2 模板命中 desc=0x678
        If ((seg4_Proc26(var_seg4_0108(0), var_seg4_0108(1), var_seg4_0108(2)) = global_0032)) = False Then GoTo @0x103c  ' 保留標籤：unreachable_part
        var_seg4_0102 = "Two cards are the same shape."  ' @0x100c
        GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x1038；間接呼叫 id2 模板命中 desc=0x640
        If ((seg4_Proc25(var_seg4_0108(0), var_seg4_0108(1), var_seg4_0108(2)) = global_0032)) = False Then GoTo Label_109e  ' 保留標籤：unreachable_part
        var_seg4_0102 = "Two cards have the same shading."  ' @0x1068
        GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x1098
        Label_109e:  ' 保留標籤（結構化證據不足）
        var_seg4_0102 = "Two cards have the same number of shapes."  ' @0x109e
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function seg4_Proc20(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If (local_0110) = False Then GoTo @0x10f0  ' 保留標籤：target_mid_stmt；@0x10e2
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x10ec；Select dispatch 雙目標分支
    Select Case local_0110
    Case 1
        var_seg4_010e = "one"  ' @0x10fc
    Case 2
        var_seg4_010e = "two"  ' @0x111e
    Case 3
        var_seg4_010e = "three"  ' @0x1140
    Case 4
        var_seg4_010e = "four"  ' @0x1164
    Case 5
        var_seg4_010e = "five"  ' @0x1188
    Case 6
        var_seg4_010e = "six"  ' @0x11ac
    Case 7
        var_seg4_010e = "seven"  ' @0x11ce
    Case 8
        var_seg4_010e = "eight"  ' @0x11f2
    Case 9
        var_seg4_010e = "nine"  ' @0x1216
    Case 10
        var_seg4_010e = "ten"  ' @0x123a
    Case Else
        var_seg4_010e = Str$(local_0110)  ' @0x1254；Str$（dispatch id45）
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function seg4_Proc21(arg1 As Variant, arg2 As Variant, arg3 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；部分型別未分類，Variant 推定明標）
    If (((seg4_Proc1(local_0114) = seg4_Proc1(local_0116)) And (seg4_Proc1(local_0116) = seg4_Proc1(local_0118)))) = False Then GoTo @0x12ba  ' 保留標籤：target_mid_stmt；@0x1270；間接呼叫 id2 模板命中 desc=0x100；間接呼叫 id2 模板命中 desc=0x100；間接呼叫 id2 模板命中 desc=0x100；間接呼叫 id2 模板命中 desc=0x100
    local_0112 = global_0034  ' @0x12ac
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x12b6；間接呼叫 id2 模板命中 desc=0x100；間接呼叫 id2 模板命中 desc=0x100；間接呼叫 id2 模板命中 desc=0x100；間接呼叫 id2 模板命中 desc=0x100；間接呼叫 id2 模板命中 desc=0x100；間接呼叫 id2 模板命中 desc=0x100
    If ((((seg4_Proc1(local_0114) <> seg4_Proc1(local_0116)) And (seg4_Proc1(local_0116) <> seg4_Proc1(local_0118))) And (seg4_Proc1(local_0114) <> seg4_Proc1(local_0118)))) = False Then GoTo Label_1322  ' 保留標籤：unreachable_part
    local_0112 = global_0036  ' @0x1312
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x131c
    Label_1322:  ' 保留標籤（結構化證據不足）
    local_0112 = global_0032  ' @0x1322
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function seg4_Proc22(arg1 As Integer, arg2 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_011e < local_011c)) Then  ' @0x1338
        local_0120 = local_011c  ' @0x1348
        local_011c = local_011e  ' @0x1352
        local_011e = local_0120  ' @0x135c
    End If
    local_011a = Int((((local_011e - local_011c) * Rnd()) + local_011c))  ' @0x136a
End Function

Sub seg4_Proc23()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg4_0090 = 0  ' @0x1396
End Sub

Sub seg4_Proc24(arg1 As Integer, arg2 As Integer, arg3 As Integer, arg4 As Integer, arg5 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    var_seg4_0074 = (local_012a / 25)  ' @0x13a6
    local_012c = (global_0074 / 5#)  ' @0x13bc
    var_seg4_0052(local_0122).field_0064 = (local_0124 + (local_0128 / 2#))  ' @0x13ce
    var_seg4_0052(local_0122).field_006c = (((local_0126 + local_012a) + global_0074) + local_012c)  ' @0x13f6
End Sub

Function seg4_Proc25(arg1 As Integer, arg2 As Integer, arg3 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；部分型別未分類，Variant 推定明標）；呼叫端標記嚴格升級 3 槽（1 處可分段呼叫點標記唯一+plain 描述子+槽寬/存取一致，證實）；參數名/ByVal-ByRef 為標準慣例推定
    If (((seg4_Proc2(local_0130) = seg4_Proc2(local_0132)) And (seg4_Proc2(local_0132) = seg4_Proc2(local_0134)))) = False Then GoTo @0x1472  ' 保留標籤：target_mid_stmt；@0x1428；間接呼叫 id2 模板命中 desc=0x138；間接呼叫 id2 模板命中 desc=0x138；間接呼叫 id2 模板命中 desc=0x138；間接呼叫 id2 模板命中 desc=0x138
    local_012e = global_0034  ' @0x1464
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x146e；間接呼叫 id2 模板命中 desc=0x138；間接呼叫 id2 模板命中 desc=0x138；間接呼叫 id2 模板命中 desc=0x138；間接呼叫 id2 模板命中 desc=0x138；間接呼叫 id2 模板命中 desc=0x138；間接呼叫 id2 模板命中 desc=0x138
    If ((((seg4_Proc2(local_0130) <> seg4_Proc2(local_0132)) And (seg4_Proc2(local_0132) <> seg4_Proc2(local_0134))) And (seg4_Proc2(local_0130) <> seg4_Proc2(local_0134)))) = False Then GoTo Label_14da  ' 保留標籤：unreachable_part
    local_012e = global_0036  ' @0x14ca
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x14d4
    Label_14da:  ' 保留標籤（結構化證據不足）
    local_012e = global_0032  ' @0x14da
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function seg4_Proc26(arg1 As Integer, arg2 As Integer, arg3 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；部分型別未分類，Variant 推定明標）；呼叫端標記嚴格升級 3 槽（1 處可分段呼叫點標記唯一+plain 描述子+槽寬/存取一致，證實）；參數名/ByVal-ByRef 為標準慣例推定
    If (((seg4_Proc3(local_0138) = seg4_Proc3(local_013a)) And (seg4_Proc3(local_013a) = seg4_Proc3(local_013c)))) = False Then GoTo @0x153a  ' 保留標籤：target_mid_stmt；@0x14f0；間接呼叫 id2 模板命中 desc=0x170；間接呼叫 id2 模板命中 desc=0x170；間接呼叫 id2 模板命中 desc=0x170；間接呼叫 id2 模板命中 desc=0x170
    local_0136 = global_0034  ' @0x152c
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x1536；間接呼叫 id2 模板命中 desc=0x170；間接呼叫 id2 模板命中 desc=0x170；間接呼叫 id2 模板命中 desc=0x170；間接呼叫 id2 模板命中 desc=0x170；間接呼叫 id2 模板命中 desc=0x170；間接呼叫 id2 模板命中 desc=0x170
    If ((((seg4_Proc3(local_0138) <> seg4_Proc3(local_013a)) And (seg4_Proc3(local_013a) <> seg4_Proc3(local_013c))) And (seg4_Proc3(local_0138) <> seg4_Proc3(local_013c)))) = False Then GoTo Label_15a2  ' 保留標籤：unreachable_part
    local_0136 = global_0036  ' @0x1592
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x159c
    Label_15a2:  ' 保留標籤（結構化證據不足）
    local_0136 = global_0032  ' @0x15a2
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Sub seg4_Proc27(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_013e < global_008e)) Then  ' @0x15b8
        Call seg4_Proc10()  ' @0x15c8
        Call seg4_Proc30(var_seg4_0078(local_013e))  ' @0x15d0
        Call seg4_Proc30(var_seg4_0078(local_013e))  ' @0x15e6
        Call seg4_Proc30(var_seg4_0078(local_013e))  ' @0x15fc
        Call seg4_Proc16(var_seg4_0078(local_013e))  ' @0x1612
        Call seg4_Proc16(var_seg4_0078(local_013e))  ' @0x1628
        Call seg4_Proc16(var_seg4_0078(local_013e))  ' @0x163e
    End If
End Sub

Sub seg4_Proc28()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg4_0068 = global_002e  ' @0x1660
    local_014c = 0  ' @0x166a
    For local_0144 = global_014e To global_0150  ' @0x1672
        For local_0146 = global_0152 To global_0154  ' @0x1686
            For local_0148 = global_0156 To global_0158  ' @0x169a
                For local_014a = 1 To 3  ' @0x16ae
                    var_seg4_003a(local_014c).field_003c = local_0144  ' @0x16be
                    var_seg4_003a(local_014c).field_0044 = local_0148  ' @0x16d2
                    var_seg4_003a(local_014c).field_0054 = local_0146  ' @0x16e6
                    var_seg4_003a(local_014c).field_004c = local_014a  ' @0x16fa
                    local_014c = (local_014c + 1)  ' @0x170e
                Next local_014a  ' @0x171c
            Next local_0148  ' @0x1728
        Next local_0146  ' @0x1734
    Next local_0144  ' @0x1740
    For local_0144 = 0 To (global_002e - 1)  ' @0x174c
        local_0146 = seg4_Proc22(0, (global_002e - 1))  ' @0x1762；間接呼叫 id2 模板命中 desc=0x5d0
        var_seg4_0142 = var_seg4_003a(local_0144)  ' @0x1782
        var_seg4_003a(local_0144) = var_seg4_003a(local_0146)  ' @0x1792
        var_seg4_003a(local_0146) = local_0142  ' @0x17a8
    Next local_0144  ' @0x17b8
End Sub

Function seg4_Proc29(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_015c < global_008e)) Then  ' @0x17cc
        var_seg4_015e = (Str$((local_015c + 1)) + ": ")  ' @0x17dc；Str$（dispatch id45）
        If (call:seg4_Proc21(var_seg4_0078(local_015c), var_seg4_0078(local_015c), var_seg4_0078(local_015c))) = False Then GoTo @0x183e  ' 保留標籤：target_mid_stmt；@0x1800；間接呼叫 id2 模板命中 desc=0x598
        GoTo Label_1956  ' 保留標籤：user_goto_or_exit_unknown；@0x183a；Select dispatch 雙目標分支
        Select Case seg4_Proc21(var_seg4_0078(local_015c), var_seg4_0078(local_015c), var_seg4_0078(local_015c))
        Case global_0034
            If (call:seg4_Proc1(var_seg4_0078(local_015c))) = False Then GoTo @0x186e  ' 保留標籤：target_mid_stmt；@0x184c；間接呼叫 id2 模板命中 desc=0x100
            GoTo Label_190a  ' 保留標籤：user_goto_or_exit_unknown；@0x186a；Select dispatch 雙目標分支
            Select Case seg4_Proc1(var_seg4_0078(local_015c))
            Case 1
                var_seg4_015e = (global_015e & "One object, ")  ' @0x187a
            Case 2
                var_seg4_015e = (global_015e & "Two objects, ")  ' @0x18ac
            Case 3
                var_seg4_015e = (global_015e & "Three objects, ")  ' @0x18de
            End Select
        Case Else
            Select Case seg4_Proc1(var_seg4_0078(local_015c))
            Case global_0036
                var_seg4_015e = (global_015e & "Different number of objects, ")  ' @0x191c
            End Select
        End Select
        Label_1956:  ' 保留標籤（結構化證據不足）
        If (call:seg4_Proc26(var_seg4_0078(local_015c), var_seg4_0078(local_015c), var_seg4_0078(local_015c))) = False Then GoTo @0x1994  ' 保留標籤：target_mid_stmt；@0x1956；間接呼叫 id2 模板命中 desc=0x678
        GoTo Label_1aa4  ' 保留標籤：user_goto_or_exit_unknown；@0x1990；Select dispatch 雙目標分支
        Select Case seg4_Proc26(var_seg4_0078(local_015c), var_seg4_0078(local_015c), var_seg4_0078(local_015c))
        Case global_0034
            If (call:seg4_Proc3(var_seg4_0078(local_015c))) = False Then GoTo @0x19c4  ' 保留標籤：target_mid_stmt；@0x19a2；間接呼叫 id2 模板命中 desc=0x170
            GoTo Label_1a62  ' 保留標籤：user_goto_or_exit_unknown；@0x19c0；Select dispatch 雙目標分支
            Select Case seg4_Proc3(var_seg4_0078(local_015c))
            Case global_0156
                var_seg4_015e = (global_015e & "all circles, ")  ' @0x19d2
            Case global_0160
                var_seg4_015e = (global_015e & "all ovals, ")  ' @0x1a06
            Case global_0158
                var_seg4_015e = (global_015e & "all squares, ")  ' @0x1a38
            End Select
        Case Else
            Select Case seg4_Proc3(var_seg4_0078(local_015c))
            Case global_0036
                var_seg4_015e = (global_015e & "different shapes, ")  ' @0x1a74
            End Select
        End Select
        Label_1aa4:  ' 保留標籤（結構化證據不足）
        If (call:seg4_Proc6(var_seg4_0078(local_015c), var_seg4_0078(local_015c), var_seg4_0078(local_015c))) = False Then GoTo @0x1ae2  ' 保留標籤：target_mid_stmt；@0x1aa4；間接呼叫 id2 模板命中 desc=0x218
        GoTo Label_1bec  ' 保留標籤：user_goto_or_exit_unknown；@0x1ade；Select dispatch 雙目標分支
        Select Case seg4_Proc6(var_seg4_0078(local_015c), var_seg4_0078(local_015c), var_seg4_0078(local_015c))
        Case global_0034
            If (call:seg4_Proc0(var_seg4_0078(local_015c))) = False Then GoTo @0x1b12  ' 保留標籤：target_mid_stmt；@0x1af0；間接呼叫 id2 模板命中 desc=0xc8
            GoTo Label_1baa  ' 保留標籤：user_goto_or_exit_unknown；@0x1b0e；Select dispatch 雙目標分支
            Select Case seg4_Proc0(var_seg4_0078(local_015c))
            Case global_014e
                var_seg4_015e = (global_015e & "all red, ")  ' @0x1b20
            Case global_0162
                var_seg4_015e = (global_015e & "all blue, ")  ' @0x1b50
            Case global_0150
                var_seg4_015e = (global_015e & "all green, ")  ' @0x1b82
            End Select
        Case Else
            Select Case seg4_Proc0(var_seg4_0078(local_015c))
            Case global_0036
                var_seg4_015e = (global_015e & "different colors, ")  ' @0x1bbc
            End Select
        End Select
        Label_1bec:  ' 保留標籤（結構化證據不足）
        If (call:seg4_Proc25(var_seg4_0078(local_015c), var_seg4_0078(local_015c), var_seg4_0078(local_015c))) = False Then GoTo @0x1c2a  ' 保留標籤：target_mid_stmt；@0x1bec；間接呼叫 id2 模板命中 desc=0x640
        GoTo Label_1d38  ' 保留標籤：user_goto_or_exit_unknown；@0x1c26；Select dispatch 雙目標分支
        Select Case seg4_Proc25(var_seg4_0078(local_015c), var_seg4_0078(local_015c), var_seg4_0078(local_015c))
        Case global_0034
            If (call:seg4_Proc2(var_seg4_0078(local_015c))) = False Then GoTo @0x1c5a  ' 保留標籤：target_mid_stmt；@0x1c38；間接呼叫 id2 模板命中 desc=0x138
            GoTo Label_1cf6  ' 保留標籤：user_goto_or_exit_unknown；@0x1c56；Select dispatch 雙目標分支
            Select Case seg4_Proc2(var_seg4_0078(local_015c))
            Case global_0152
                var_seg4_015e = (global_015e & "all solid.")  ' @0x1c68
            Case global_0164
                var_seg4_015e = (global_015e & "all hollow.")  ' @0x1c9a
            Case global_0154
                var_seg4_015e = (global_015e & "all striped.")  ' @0x1ccc
            End Select
        Case Else
            Select Case seg4_Proc2(var_seg4_0078(local_015c))
            Case global_0036
                var_seg4_015e = (global_015e & "different shadings.")  ' @0x1d08
            End Select
        End Select
        Label_1d38:  ' 保留標籤（結構化證據不足）
        var_seg4_015a = global_015e  ' @0x1d38
    End If
End Function

Sub seg4_Proc30(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If ((var_seg4_0052(local_0166).field_0084 = -1)) Then  ' @0x1d4e
        var_seg4_0052(local_0166).field_0084 = 0  ' @0x1d66
    Else
        var_seg4_0052(local_0166).field_0084 = -1  ' @0x1d7e
    End If
End Sub

