' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 5/None)

Sub seg5_Proc0(arg1 As Variant, arg2 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7（kind/回傳/參數數證實；參數型別/ByVal-ByRef 未解，Variant 推定）
    local_000e = global_0014.prop_09  ' @0x2
    If ((local_000e > var_seg5_000c.field_0552)) Then  ' @0x12
        var_seg5_000c.field_0552 = local_000e
    End If
    For local_0010 = local_000e To var_seg5_000c.field_0552 Step local_000e  ' @0x36
        local_0008.Line ((var_seg5_000c.field_0532 - local_0010), (var_seg5_000c.field_053a - local_0010)), ((var_seg5_000c.field_0532 - local_0010), (var_seg5_000c.field_054a + local_0010)), var_seg5_000c.field_0562  ' @0x54
        local_0008.Line ((var_seg5_000c.field_0542 + local_0010), (var_seg5_000c.field_053a - local_0010)), ((var_seg5_000c.field_0542 + local_0010), (var_seg5_000c.field_054a + local_0010)), var_seg5_000c.field_056a  ' @0xb6
    Next local_0010  ' @0x118
    local_000e = global_0014.prop_0a  ' @0x124
    If ((local_000e > var_seg5_000c.field_055a)) Then  ' @0x134
        var_seg5_000c.field_055a = local_000e
    End If
    For local_0010 = local_000e To var_seg5_000c.field_055a Step local_000e  ' @0x158
        local_0008.Line ((var_seg5_000c.field_0532 - local_0010), (var_seg5_000c.field_053a - local_0010)), ((var_seg5_000c.field_0542 + local_0010), (var_seg5_000c.field_053a - local_0010)), var_seg5_000c.field_0562  ' @0x176
        local_0008.Line ((var_seg5_000c.field_0532 - local_0010), (var_seg5_000c.field_054a + local_0010)), ((var_seg5_000c.field_0542 + local_0010), (var_seg5_000c.field_054a + local_0010)), var_seg5_000c.field_056a  ' @0x1d8
    Next local_0010  ' @0x23a
End Sub

Sub seg5_Proc1(arg1 As Object, arg2 As Object, arg3 As Integer, arg4 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_0022 = RGB(128, 128, 128)  ' @0x24e
    local_0024 = RGB(255, 255, 255)  ' @0x262
    If (local_0020) = False Then GoTo @0x284  ' 保留標籤：target_mid_stmt；@0x276
    GoTo Label_02de  ' 保留標籤：branch_semantics_unverified；@0x280；Select dispatch 雙目標分支
    Select Case local_0020
    Case -1
        local_0030 = var_seg5_0024  ' @0x290
        local_0032 = var_seg5_0022  ' @0x29a
    Case 0
        local_0032 = var_seg5_0024  ' @0x2b4
        local_0030 = var_seg5_0022  ' @0x2be
    Case Else
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2d0
    End Select
    Label_02de:  ' 保留標籤（結構化證據不足）
    local_002c = global_0014.prop_09  ' @0x2de
    local_002e = global_0014.prop_0a  ' @0x2ee
    local_001e = (local_001e - 1)  ' @0x2fe
    For local_0026 = 0 To local_001e Step 1  ' @0x30c
        local_0028 = (local_002c * local_0026)  ' @0x320
        local_002a = (local_002e * local_0026)  ' @0x330
        local_0034 = (local_001c.prop_01 - global_0014.prop_0a)  ' @0x340
        local_0036 = (local_001c.prop_02 - global_0014.prop_09)  ' @0x35a
        local_0038 = (local_001c.prop_02 + local_001c.prop_03)  ' @0x374
        local_003a = (local_001c.prop_01 + local_001c.prop_04)  ' @0x38e
        local_0018.Line ((local_0036 - local_0028), (local_003a + local_002a)), ((local_0038 + local_0028), (local_003a + local_002a)), var_seg5_0030  ' @0x3a8
        local_0018.Line ((local_0038 + local_0028), (local_0034 - local_002a)), ((local_0038 + local_0028), (local_003a + local_002a)), var_seg5_0030  ' @0x3e6
        local_0018.Line ((local_0036 - local_0028), (local_0034 - local_002a)), ((local_0038 + local_0028), (local_0034 - local_002a)), var_seg5_0032  ' @0x424
        local_0018.Line ((local_0036 - local_0028), (local_0034 - local_002a)), ((local_0036 - local_0028), (local_003a + local_002a)), var_seg5_0032  ' @0x462
    Next local_0026  ' @0x4a0
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub seg5_Proc2(arg1 As Object, arg2 As Object, arg3 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If (local_0044) = False Then GoTo @0x4c2  ' 保留標籤：target_mid_stmt；@0x4b4
    GoTo Label_0526  ' 保留標籤：branch_semantics_unverified；@0x4be；Select dispatch 雙目標分支
    Select Case local_0044
    Case 0
        local_0048.field_0562 = 8421504  ' @0x4ce
        local_0048.field_056a = 16777215  ' @0x4de
    Case 1
        local_0048.field_0562 = 16777215  ' @0x4fe
        local_0048.field_056a = 8421504  ' @0x50e
    End Select
    Label_0526:  ' 保留標籤（結構化證據不足）
    local_0048.field_0532 = local_0042.prop_02  ' @0x526
    local_0048.field_053a = local_0042.prop_01  ' @0x53a
    local_0048.field_0542 = (local_0048.field_0532 + local_0042.prop_03)  ' @0x54e
    local_0048.field_054a = (local_0048.field_053a + local_0042.prop_04)  ' @0x56e
    local_0048.field_0552 = 15  ' @0x58e
    local_0048.field_055a = 15  ' @0x59e
    Call seg5_Proc0(local_003e, local_0048)  ' @0x5ae
End Sub

