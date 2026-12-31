' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 5/None)

Sub seg5_Proc0(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    For local_0008 = 1 To 8  ' @0x2
        ctl_18(local_0008).prop_08 = (0)  ' @0x12
    Next local_0008  ' @0x2c
    ctl_17(local_0006).prop_0c = var_seg5_000e(local_0006)  ' @0x38
    global_000c.prop_01 = (0)  ' @0x5a
    global_000c.prop_51 = (0)  ' @0x6c
End Sub

Sub seg5_Proc1(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    ctl_17(local_0014).prop_0c = var_seg5_000e(local_0014)  ' @0x86
    Call seg5_Proc15(var_seg5_0014)  ' @0xa8
    For local_0016 = 1 To 8  ' @0xb4
        ctl_18(local_0016).prop_08 = (0)  ' @0xc4
        If (local_0016) = False Then GoTo @0xec  ' 保留標籤：target_mid_stmt；@0xde
        GoTo Label_0614  ' 保留標籤：branch_semantics_unverified；@0xe8；Select dispatch 雙目標分支
        Select Case local_0016
        Case 1
            ctl_18(local_0016).prop_04 = (ctl_17(local_0014).prop_06 - ctl_18(local_0016).prop_05)  ' @0xf8
            ctl_18(local_0016).prop_03 = (ctl_17(local_0014).prop_05 - ctl_18(local_0016).prop_05)  ' @0x13a
        Case 2
            ctl_18(local_0016).prop_04 = (ctl_17(local_0014).prop_06 - ctl_18(local_0016).prop_05)  ' @0x18c
            ctl_18(local_0016).prop_03 = ((ctl_17(local_0014).prop_05 + (ctl_17(local_0014).prop_07 / 2)) - (ctl_18(local_0016).prop_05 / 2))  ' @0x1ce
        Case 3
            ctl_18(local_0016).prop_04 = (ctl_17(local_0014).prop_06 - ctl_18(local_0016).prop_05)  ' @0x244
            ctl_18(local_0016).prop_03 = (ctl_17(local_0014).prop_05 + ctl_17(local_0014).prop_07)  ' @0x286
        Case 4
            ctl_18(local_0016).prop_04 = ((ctl_17(local_0014).prop_06 + (ctl_17(local_0014).prop_08 / 2)) - (ctl_18(local_0016).prop_05 / 2))  ' @0x2d6
            ctl_18(local_0016).prop_03 = (ctl_17(local_0014).prop_05 + ctl_17(local_0014).prop_07)  ' @0x33c
        Case 5
            ctl_18(local_0016).prop_04 = (ctl_17(local_0014).prop_06 + ctl_17(local_0014).prop_08)  ' @0x38c
            ctl_18(local_0016).prop_03 = (ctl_17(local_0014).prop_05 + ctl_17(local_0014).prop_07)  ' @0x3cc
        Case 6
            ctl_18(local_0016).prop_04 = (ctl_17(local_0014).prop_06 + ctl_17(local_0014).prop_08)  ' @0x41c
            ctl_18(local_0016).prop_03 = ((ctl_17(local_0014).prop_05 + (ctl_17(local_0014).prop_07 / 2)) - (ctl_18(local_0016).prop_05 / 2))  ' @0x45c
        Case 7
            ctl_18(local_0016).prop_04 = (ctl_17(local_0014).prop_06 + ctl_17(local_0014).prop_08)  ' @0x4d2
            ctl_18(local_0016).prop_03 = (ctl_17(local_0014).prop_05 - ctl_18(local_0016).prop_05)  ' @0x512
        Case 8
            ctl_18(local_0016).prop_04 = ((ctl_17(local_0014).prop_06 + (ctl_17(local_0014).prop_08 / 2)) - (ctl_18(local_0016).prop_05 / 2))  ' @0x564
            ctl_18(local_0016).prop_03 = (ctl_17(local_0014).prop_05 - ctl_18(local_0016).prop_05)  ' @0x5ca
        End Select
        Label_0614:  ' 保留標籤（結構化證據不足）
        ctl_18(local_0016).prop_09 = 1  ' @0x614
        ctl_18(local_0016).prop_08 = (-1)  ' @0x62e
    Next local_0016  ' @0x64a
    global_0018 = 1  ' @0x656
    global_000c.prop_01 = ctl_17(local_0014).prop_17  ' @0x65e
    global_0018 = 0  ' @0x680
    global_000c.prop_51 = LTrim$(ctl_17(local_0014).prop_17)  ' @0x688
    global_000c.prop_01 = (-1)  ' @0x6b0
    global_000c.prop_51 = (-1)  ' @0x6c4
End Sub

Sub seg5_Proc2(arg1 As Integer, ByVal arg2 As String, ByVal arg3 As Single, ByVal arg4 As Single, ByVal arg5 As Single, arg6 As Integer, arg7 As Integer, arg8 As Integer, ByVal arg9 As String, arg10 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；型別 tag/存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_001a = 0)) Then  ' @0x6e0
        local_003e = global_003c.prop_12  ' @0x6ee
        global_003c.prop_05 = var_seg5_002a  ' @0x6fe
        global_003c.prop_06 = local_0022  ' @0x70e
        global_003c.prop_05 = var_seg5_002a  ' @0x71e
        local_0042 = getdevicecaps(global_003c.prop_0b, 34)  ' @0x72e；間接呼叫 id2 模板命中 desc=0x6f0
        local_0048 = GetTextMetrics(global_003c.prop_0b, local_0038)  ' @0x750；間接呼叫 id2 模板命中 desc=0x760
        local_0034.field_183c = (-(local_0022 * 4.15#))  ' @0x770
        local_0034.field_1844 = local_0038.field_1914  ' @0x790
        local_0034.field_184c = (local_002c * 10)  ' @0x7a2
        local_0034.field_1854 = (local_002c * 10)  ' @0x7b6
        If ((local_0024 = 0)) Then  ' @0x7ca
            local_0034.field_185c = 400  ' @0x7d8
        Else
            local_0034.field_185c = 700  ' @0x7ec
        End If
        local_0034.field_string_1866 = Chr$(Abs(local_0026))  ' @0x7fe
        local_0034.field_string_1870 = Chr$(Abs(local_0028))  ' @0x810
        local_0034.field_string_187a = Chr$(0)  ' @0x822
        local_0034.field_string_1884 = local_0038.field_string_197e  ' @0x830
        local_0034.field_string_188e = Chr$(7)  ' @0x842
        local_0034.field_string_1898 = Chr$(0)  ' @0x850
        local_0034.field_string_18a2 = Chr$(2)  ' @0x85e
        local_0034.field_string_18ac = local_0038.field_string_1974  ' @0x86c
        local_0034.field_string_18b6 = (var_seg5_002a & Chr$(0))  ' @0x87e
        local_002e = createfontindirect(local_0034)  ' @0x892；間接呼叫 id2 模板命中 desc=0x648
        local_0030 = selectobject(global_003c.prop_0b, local_002e)  ' @0x8a8；間接呼叫 id2 模板命中 desc=0x258
        local_0050 = Len(var_seg5_004e)  ' @0x8c8
        global_003c.prop_0c = local_001e  ' @0x8d6
        global_003c.prop_0d = local_0020  ' @0x8e6
        global_003c.Print RTrim$(var_seg5_001c)  ' @0x8f6
        global_003c.prop_06 = local_0022  ' @0x908
        global_003c.prop_05 = var_seg5_002a  ' @0x918
        global_003c.prop_06 = local_0022  ' @0x928
        global_003c.prop_0c = 0.2#  ' @0x938
        global_003c.prop_0d = 2.7#  ' @0x94e
        global_003c.Print " "  ' @0x964
        global_003c.Print
    Else
        global_0056.prop_01 = var_seg5_002a  ' @0x982
        global_0056.prop_01 = local_0022  ' @0x996
        global_0056.prop_01.Print " "  ' @0x9aa
        global_0056.prop_01.Print
        local_0042 = getdevicecaps(global_0056.prop_01.prop_13, 34)  ' @0x9c6；間接呼叫 id2 模板命中 desc=0x6f0
        local_0048 = GetTextMetrics(global_0056.prop_01.prop_13, local_0038)  ' @0x9ec；間接呼叫 id2 模板命中 desc=0x760
        local_0034.field_183c = local_0038.field_18ec  ' @0xa10
        local_0034.field_1844 = 0  ' @0xa22
        local_0034.field_184c = (local_002c * 10)  ' @0xa2e
        local_0034.field_1854 = (local_002c * 10)  ' @0xa42
        local_0034.field_185c = 400  ' @0xa56
        local_0034.field_string_1866 = Chr$(0)  ' @0xa64
        local_0034.field_string_1870 = Chr$(0)  ' @0xa72
        local_0034.field_string_187a = Chr$(0)  ' @0xa80
        local_0034.field_string_1884 = Chr$(0)  ' @0xa8e
        local_0034.field_string_188e = Chr$(0)  ' @0xa9c
        local_0034.field_string_1898 = Chr$(0)  ' @0xaaa
        local_0034.field_string_18a2 = Chr$(2)  ' @0xab8
        local_0034.field_string_18ac = Chr$(0)  ' @0xac6
        local_0034.field_string_18b6 = (var_seg5_002a & Chr$(0))  ' @0xad4
        local_002e = createfontindirect(local_0034)  ' @0xae8；間接呼叫 id2 模板命中 desc=0x648
        local_0030 = selectobject(global_0056.prop_01.prop_13, local_002e)  ' @0xafe；間接呼叫 id2 模板命中 desc=0x258
        local_0050 = Len(var_seg5_004e)  ' @0xb22
        global_0056.prop_01 = local_001e  ' @0xb30
        global_0056.prop_01 = local_0020  ' @0xb44
        global_0056.prop_01.Print RTrim$(var_seg5_001c)  ' @0xb58
        global_0056.prop_01 = local_0022  ' @0xb6e
        global_0056.prop_01 = var_seg5_002a  ' @0xb82
        global_0056.prop_01 = local_0022  ' @0xb96
    End If
End Sub

Sub seg5_Proc3(arg1 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7（kind/回傳/參數數證實；參數型別/ByVal-ByRef 未解，Variant 推定）；合併證據型別推定（tile/partial slot/呼叫端標記/事件形狀逐位置合併，衝突不採，推定明標，不計證實）
    For local_005a = 1 To 8  ' @0xbb6
        ctl_18(local_005a).prop_08 = (0)  ' @0xbc6
    Next local_005a  ' @0xbe0
End Sub

Sub seg5_Proc4(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    global_000c.prop_01 = (0)  ' @0xbf4
    global_000c.prop_51 = (0)  ' @0xc06
    For local_005e = 1 To 8  ' @0xc18
        ctl_18(local_005e).prop_08 = (0)  ' @0xc28
        If (local_005e) = False Then GoTo @0xc50  ' 保留標籤：target_mid_stmt；@0xc42
        GoTo Label_1178  ' 保留標籤：branch_semantics_unverified；@0xc4c；Select dispatch 雙目標分支
        Select Case local_005e
        Case 1
            ctl_18(local_005e).prop_04 = (ctl_19(local_005c).prop_06 - ctl_18(local_005e).prop_05)  ' @0xc5c
            ctl_18(local_005e).prop_03 = (ctl_19(local_005c).prop_05 - ctl_18(local_005e).prop_05)  ' @0xc9e
        Case 2
            ctl_18(local_005e).prop_04 = (ctl_19(local_005c).prop_06 - ctl_18(local_005e).prop_05)  ' @0xcf0
            ctl_18(local_005e).prop_03 = ((ctl_19(local_005c).prop_05 + (ctl_19(local_005c).prop_07 / 2)) - (ctl_18(local_005e).prop_05 / 2))  ' @0xd32
        Case 3
            ctl_18(local_005e).prop_04 = (ctl_19(local_005c).prop_06 - ctl_18(local_005e).prop_05)  ' @0xda8
            ctl_18(local_005e).prop_03 = (ctl_19(local_005c).prop_05 + ctl_19(local_005c).prop_07)  ' @0xdea
        Case 4
            ctl_18(local_005e).prop_04 = ((ctl_19(local_005c).prop_06 + (ctl_19(local_005c).prop_08 / 2)) - (ctl_18(local_005e).prop_05 / 2))  ' @0xe3a
            ctl_18(local_005e).prop_03 = (ctl_19(local_005c).prop_05 + ctl_19(local_005c).prop_07)  ' @0xea0
        Case 5
            ctl_18(local_005e).prop_04 = (ctl_19(local_005c).prop_06 + ctl_19(local_005c).prop_08)  ' @0xef0
            ctl_18(local_005e).prop_03 = (ctl_19(local_005c).prop_05 + ctl_19(local_005c).prop_07)  ' @0xf30
        Case 6
            ctl_18(local_005e).prop_04 = (ctl_19(local_005c).prop_06 + ctl_19(local_005c).prop_08)  ' @0xf80
            ctl_18(local_005e).prop_03 = ((ctl_19(local_005c).prop_05 + (ctl_19(local_005c).prop_07 / 2)) - (ctl_18(local_005e).prop_05 / 2))  ' @0xfc0
        Case 7
            ctl_18(local_005e).prop_04 = (ctl_19(local_005c).prop_06 + ctl_19(local_005c).prop_08)  ' @0x1036
            ctl_18(local_005e).prop_03 = (ctl_19(local_005c).prop_05 - ctl_18(local_005e).prop_05)  ' @0x1076
        Case 8
            ctl_18(local_005e).prop_04 = ((ctl_19(local_005c).prop_06 + (ctl_19(local_005c).prop_08 / 2)) - (ctl_18(local_005e).prop_05 / 2))  ' @0x10c8
            ctl_18(local_005e).prop_03 = (ctl_19(local_005c).prop_05 - ctl_18(local_005e).prop_05)  ' @0x112e
        End Select
        Label_1178:  ' 保留標籤（結構化證據不足）
        If (local_005e) = False Then GoTo @0x1186  ' 保留標籤：target_mid_stmt；@0x1178
        GoTo Label_125a  ' 保留標籤：branch_semantics_unverified；@0x1182；Select dispatch 雙目標分支；Select dispatch 雙目標分支
        Select Case local_005e
        Case 1, 5
            ctl_18(local_005e).prop_09 = 8  ' @0x119c
        Case 2, 6
            ctl_18(local_005e).prop_09 = 7  ' @0x11d0
        Case 3, 7
            ctl_18(local_005e).prop_09 = 6  ' @0x1204
        Case 4, 8
            ctl_18(local_005e).prop_09 = 9  ' @0x1238
        End Select
        Label_125a:  ' 保留標籤（結構化證據不足）
        ctl_18(local_005e).prop_08 = (-1)  ' @0x125a
    Next local_005e  ' @0x1276
End Sub

Sub seg5_Proc5()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_000c.prop_0e = (0)  ' @0x128a
    global_000c.prop_0e = (0)  ' @0x129c
    global_000c.prop_4c = (0)  ' @0x12ae
    global_000c.prop_4f = (0)  ' @0x12c0
    global_000c.prop_2c = (0)  ' @0x12d2
    global_000c.prop_08 = (0)  ' @0x12e4
    global_000c.prop_0e = var_seg5_0060  ' @0x12f6
    If ((var_seg5_0060 <= var_seg5_0062)) Then  ' @0x130a
        global_000c.prop_0d = var_seg5_0060  ' @0x131a
        global_000c.prop_2c = (0)  ' @0x132e
        If ((global_000c.prop_08.prop_07 = (-1))) Then  ' @0x1340
            global_000c.prop_08 = ((global_000c.prop_0d.prop_06 + global_000c.prop_0d.prop_08) + 0.04#)  ' @0x135a
        End If
    Else
        global_000c.prop_0d = var_seg5_0062  ' @0x139a
        global_000c.prop_2c = global_000c.prop_0d.prop_06  ' @0x13ae
        global_000c.prop_2c = ((global_000c.prop_0d.prop_05 + global_000c.prop_0d.prop_07) + 0.05#)  ' @0x13c8
        global_000c.prop_2c = global_000c.prop_0d.prop_08  ' @0x13fe
        global_000c.prop_2c = (0)  ' @0x1418
        global_000c.prop_2c = (0)  ' @0x142a
        global_000c.prop_0e = 3  ' @0x143c
        global_000c.prop_2c = global_000c.prop_0e.prop_19  ' @0x144e
        global_000c.prop_0e = 5  ' @0x1468
        global_000c.prop_2c = 165  ' @0x147a
        global_000c.prop_2c = 10  ' @0x148e
        global_000c.prop_2c = (-1)  ' @0x14a0
        If ((global_000c.prop_08.prop_07 = (-1))) Then  ' @0x14b4
            global_000c.prop_08 = ((global_000c.prop_0d.prop_06 + global_000c.prop_0d.prop_08) + 0.04#)  ' @0x14ce
        End If
    End If
    global_0064 = 1  ' @0x150c
    Call seg5_Proc14()  ' @0x1514
End Sub

Sub seg5_Proc6()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_000c.prop_0e = (0)  ' @0x1524
    global_000c.prop_0e = (0)  ' @0x1536
    global_000c.prop_4c = (0)  ' @0x1548
    global_000c.prop_4f = (0)  ' @0x155a
    global_000c.prop_0e = var_seg5_0066  ' @0x156c
    If ((var_seg5_0066 <= var_seg5_0068)) Then  ' @0x1580
        global_000c.prop_0d = var_seg5_0066  ' @0x1590
        global_000c.prop_08 = (0)  ' @0x15a4
    Else
        global_000c.prop_0d = var_seg5_0068  ' @0x15bc
        global_000c.prop_08 = ((global_000c.prop_0d.prop_06 + global_000c.prop_0d.prop_08) + 0.04#)  ' @0x15d0
        global_000c.prop_08 = global_000c.prop_0d.prop_05  ' @0x1606
        global_000c.prop_08 = global_000c.prop_0d.prop_07  ' @0x1620
        global_000c.prop_08 = (0)  ' @0x163a
        global_000c.prop_08 = (0)  ' @0x164c
        global_000c.prop_0e = 3  ' @0x165e
        global_000c.prop_08 = global_000c.prop_0e.prop_18  ' @0x1670
        global_000c.prop_0e = 5  ' @0x168a
        global_000c.prop_08 = 165  ' @0x169c
        global_000c.prop_08 = 10  ' @0x16b0
        global_000c.prop_08 = (-1)  ' @0x16c2
    End If
    global_000c.prop_0e = var_seg5_0066  ' @0x16da
    If ((var_seg5_0060 > var_seg5_0062)) Then  ' @0x16ee
        global_000c.prop_2c = ((global_000c.prop_0d.prop_05 + global_000c.prop_0d.prop_07) + 0.05#)  ' @0x16fe
    End If
    global_0064 = 1  ' @0x1738
    Call seg5_Proc14()  ' @0x1740
End Sub

Sub seg5_Proc7(ByVal arg1 As String, arg2 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；型別 tag/存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_006c = 0  ' @0x1750
    var_seg5_006a = LTrim$(RTrim$(var_seg5_006a))  ' @0x1758
    If ((var_seg5_006a = "")) Then  ' @0x1766
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    ElseIf ((Val(var_seg5_006a) < 0.01#)) Then  ' @0x1780
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        local_006e = InStr(var_seg5_006a, ".")  ' @0x179e
        If ((local_006e < 1)) Then  ' @0x17ba
            If ((Len(var_seg5_006a) > 2)) Then  ' @0x17c8
                var_seg5_006a = Right$(var_seg5_006a, 2)  ' @0x17dc
            End If
        End If
        If ((local_006e > 3)) Then  ' @0x17f4
            var_seg5_006a = Mid$(var_seg5_006a, (local_006e - 2), (Len(var_seg5_006a) - (local_006e - 3)))  ' @0x1802
        End If
        If (((Len(var_seg5_006a) - local_006e) > 2)) Then  ' @0x1834
            var_seg5_006a = Mid$(var_seg5_006a, 1, (local_006e + 2))  ' @0x1850
        End If
        local_006c = 1  ' @0x186e
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub seg5_Proc8(ByVal arg1 As String, arg2 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；型別 tag/存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_0072 = 0  ' @0x187e
    var_seg5_0070 = LTrim$(RTrim$(var_seg5_0070))  ' @0x1886
    If ((var_seg5_0070 = "")) Then  ' @0x1894
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    ElseIf ((Val(var_seg5_0070) < 0.01#)) Then  ' @0x18ae
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        local_0074 = InStr(var_seg5_0070, ".")  ' @0x18cc
        If ((local_0074 < 1)) Then  ' @0x18e8
            If ((Len(var_seg5_0070) > 2)) Then  ' @0x18f6
                var_seg5_0070 = Right$(var_seg5_0070, 2)  ' @0x190a
            End If
        End If
        If ((local_0074 > 4)) Then  ' @0x1922
            var_seg5_0070 = Mid$(var_seg5_0070, (local_0074 - 3), (Len(var_seg5_0070) - (local_0074 - 4)))  ' @0x1930
        End If
        If (((Len(var_seg5_0070) - local_0074) > 3)) Then  ' @0x1962
            var_seg5_0070 = Mid$(var_seg5_0070, 1, (local_0074 + 3))  ' @0x197e
        End If
        local_0072 = 1  ' @0x199c
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub seg5_Proc9()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg5_0076 = 11  ' @0x19ac
    var_seg5_0078 = 8.5#  ' @0x19b8
    If (global_007a) = False Then GoTo @0x19d6  ' 保留標籤：target_mid_stmt；@0x19c8
    GoTo Label_2a50  ' 保留標籤：branch_semantics_unverified；@0x19d2；Select dispatch 雙目標分支
    Select Case global_007a
    Case 0
        var_seg5_0060 = 1#  ' @0x19e2
        var_seg5_0066 = 3.75#  ' @0x19ea
        global_007c = 2  ' @0x19fa
        var_seg5_007e = 0.5#  ' @0x1a02
        var_seg5_0080 = 0.5#  ' @0x1a12
        var_seg5_0082 = 0.5#  ' @0x1a22
        var_seg5_0084 = 0.5#  ' @0x1a32
        var_seg5_0086 = 0#  ' @0x1a42
        var_seg5_0088 = 0#  ' @0x1a4a
        global_008a = 0  ' @0x1a52
    Case 1
        var_seg5_0060 = 10#  ' @0x1a6a
        var_seg5_0066 = 7.5#  ' @0x1a72
        global_007c = 1  ' @0x1a82
        var_seg5_007e = 0.5#  ' @0x1a8a
        var_seg5_0080 = 0.5#  ' @0x1a9a
        var_seg5_0082 = 0.5#  ' @0x1aaa
        var_seg5_0084 = 0.5#  ' @0x1aba
        var_seg5_0086 = 0#  ' @0x1aca
        var_seg5_0088 = 0#  ' @0x1ad2
        global_008a = 0  ' @0x1ada
    Case 2
        var_seg5_0060 = 1.5#  ' @0x1af2
        var_seg5_0066 = 4#  ' @0x1b02
        global_007c = 2  ' @0x1b0a
        var_seg5_007e = 1#  ' @0x1b12
        var_seg5_0080 = 1#  ' @0x1b1a
        var_seg5_0084 = 0.156#  ' @0x1b22
        var_seg5_0082 = 0.156#  ' @0x1b32
        var_seg5_0086 = 0#  ' @0x1b42
        var_seg5_0088 = 0.188#  ' @0x1b4a
        global_008a = 0  ' @0x1b5a
    Case 3
        var_seg5_0060 = 2.75#  ' @0x1b72
        var_seg5_0066 = 2.75#  ' @0x1b82
        global_007c = 3  ' @0x1b92
        var_seg5_007e = 0.5#  ' @0x1b9a
        var_seg5_0080 = 0.5#  ' @0x1baa
        var_seg5_0084 = 0.125#  ' @0x1bba
        var_seg5_0082 = 0.125#  ' @0x1bca
        var_seg5_0086 = 0.25#  ' @0x1bda
        var_seg5_0088 = 0#  ' @0x1bea
        global_008a = 0  ' @0x1bf2
    Case 4
        var_seg5_0060 = 0.5#  ' @0x1c0a
        var_seg5_0066 = 1.75#  ' @0x1c1a
        global_007c = 4  ' @0x1c2a
        var_seg5_007e = 0.5#  ' @0x1c32
        var_seg5_0080 = 0.5#  ' @0x1c42
        var_seg5_0084 = 0.281#  ' @0x1c52
        var_seg5_0082 = 0.281#  ' @0x1c62
        var_seg5_0086 = 0#  ' @0x1c72
        var_seg5_0088 = 0.313#  ' @0x1c7a
        global_008a = 0  ' @0x1c8a
    Case 5
        var_seg5_0060 = 1#  ' @0x1ca2
        var_seg5_0066 = 2.625#  ' @0x1caa
        global_007c = 3  ' @0x1cba
        var_seg5_007e = 0.5#  ' @0x1cc2
        var_seg5_0080 = 0.5#  ' @0x1cd2
        var_seg5_0084 = 0.188#  ' @0x1ce2
        var_seg5_0082 = 0.188#  ' @0x1cf2
        var_seg5_0086 = 0#  ' @0x1d02
        var_seg5_0088 = 0.125#  ' @0x1d0a
        global_008a = 0  ' @0x1d1a
    Case 6
        var_seg5_0060 = 1#  ' @0x1d32
        var_seg5_0066 = 4#  ' @0x1d3a
        global_007c = 2  ' @0x1d42
        var_seg5_007e = 0.5#  ' @0x1d4a
        var_seg5_0080 = 0.5#  ' @0x1d5a
        var_seg5_0084 = 0.156#  ' @0x1d6a
        var_seg5_0082 = 0.156#  ' @0x1d7a
        var_seg5_0086 = 0#  ' @0x1d8a
        var_seg5_0088 = 0.188#  ' @0x1d92
        global_008a = 0  ' @0x1da2
    Case 7
        var_seg5_0060 = 1.333#  ' @0x1dba
        var_seg5_0066 = 4#  ' @0x1dca
        global_007c = 2  ' @0x1dd2
        var_seg5_007e = 0.833#  ' @0x1dda
        var_seg5_0080 = 0.833#  ' @0x1dea
        var_seg5_0084 = 0.156#  ' @0x1dfa
        var_seg5_0082 = 0.156#  ' @0x1e0a
        var_seg5_0086 = 0#  ' @0x1e1a
        var_seg5_0088 = 0.188#  ' @0x1e22
        global_008a = 0  ' @0x1e32
    Case 8
        var_seg5_0060 = 2#  ' @0x1e4a
        var_seg5_0066 = 4#  ' @0x1e52
        global_007c = 2  ' @0x1e5a
        var_seg5_007e = 0.5#  ' @0x1e62
        var_seg5_0080 = 0.5#  ' @0x1e72
        var_seg5_0084 = 0.156#  ' @0x1e82
        var_seg5_0082 = 0.156#  ' @0x1e92
        var_seg5_0086 = 0#  ' @0x1ea2
        var_seg5_0088 = 0.188#  ' @0x1eaa
        global_008a = 0  ' @0x1eba
    Case 9
        var_seg5_0060 = 3.333#  ' @0x1ed2
        var_seg5_0066 = 4#  ' @0x1ee2
        global_007c = 2  ' @0x1eea
        var_seg5_007e = 0.5#  ' @0x1ef2
        var_seg5_0080 = 0.5#  ' @0x1f02
        var_seg5_0084 = 0.156#  ' @0x1f12
        var_seg5_0082 = 0.156#  ' @0x1f22
        var_seg5_0086 = 0#  ' @0x1f32
        var_seg5_0088 = 0.188#  ' @0x1f3a
        global_008a = 0  ' @0x1f4a
    Case 10
        var_seg5_0060 = 0.5#  ' @0x1f62
        var_seg5_0066 = 1.75#  ' @0x1f72
        global_007c = 4  ' @0x1f82
        var_seg5_007e = 0.5#  ' @0x1f8a
        var_seg5_0080 = 0.5#  ' @0x1f9a
        var_seg5_0084 = 0.3#  ' @0x1faa
        var_seg5_0082 = 0.3#  ' @0x1fba
        var_seg5_0086 = 0#  ' @0x1fca
        var_seg5_0088 = 0.3#  ' @0x1fd2
        global_008a = 0  ' @0x1fe2
    Case 11
        var_seg5_0060 = 1#  ' @0x1ffc
        var_seg5_0066 = 2.833#  ' @0x2004
        global_007c = 3  ' @0x2014
        var_seg5_007e = 0.5#  ' @0x201c
        var_seg5_0080 = 0.5#  ' @0x202c
        var_seg5_0084 = 0#  ' @0x203c
        var_seg5_0082 = 0#  ' @0x2044
        var_seg5_0086 = 0#  ' @0x204c
        var_seg5_0088 = 0#  ' @0x2054
        global_008a = 0  ' @0x205c
    Case 12
        var_seg5_0060 = 1#  ' @0x2076
        var_seg5_0066 = 4.25#  ' @0x207e
        global_007c = 2  ' @0x208e
        var_seg5_007e = 0.5#  ' @0x2096
        var_seg5_0080 = 0.5#  ' @0x20a6
        var_seg5_0084 = 0#  ' @0x20b6
        var_seg5_0082 = 0#  ' @0x20be
        var_seg5_0086 = 0#  ' @0x20c6
        var_seg5_0088 = 0#  ' @0x20ce
        global_008a = 0  ' @0x20d6
    Case 13
        var_seg5_0060 = 1.333#  ' @0x20f0
        var_seg5_0066 = 4.25#  ' @0x2100
        global_007c = 2  ' @0x2110
        var_seg5_007e = 0.833#  ' @0x2118
        var_seg5_0080 = 0.833#  ' @0x2128
        var_seg5_0084 = 0#  ' @0x2138
        var_seg5_0082 = 0#  ' @0x2140
        var_seg5_0086 = 0#  ' @0x2148
        var_seg5_0088 = 0#  ' @0x2150
        global_008a = 0  ' @0x2158
    Case 14
        var_seg5_0060 = 2#  ' @0x2172
        var_seg5_0066 = 4.25#  ' @0x217a
        global_007c = 2  ' @0x218a
        var_seg5_007e = 0.5#  ' @0x2192
        var_seg5_0080 = 0.5#  ' @0x21a2
        var_seg5_0084 = 0#  ' @0x21b2
        var_seg5_0082 = 0#  ' @0x21ba
        var_seg5_0086 = 0#  ' @0x21c2
        var_seg5_0088 = 0#  ' @0x21ca
        global_008a = 0  ' @0x21d2
    Case 15
        var_seg5_0060 = 3.333#  ' @0x21ec
        var_seg5_0066 = 4.25#  ' @0x21fc
        global_007c = 2  ' @0x220c
        var_seg5_007e = 0.5#  ' @0x2214
        var_seg5_0080 = 0.5#  ' @0x2224
        var_seg5_0084 = 0#  ' @0x2234
        var_seg5_0082 = 0#  ' @0x223c
        var_seg5_0086 = 0#  ' @0x2244
        var_seg5_0088 = 0#  ' @0x224c
        global_008a = 0  ' @0x2254
    Case 16
        var_seg5_0060 = 0.667#  ' @0x226e
        var_seg5_0066 = 3.438#  ' @0x227e
        global_007c = 2  ' @0x228e
        var_seg5_007e = 0.5#  ' @0x2296
        var_seg5_0080 = 0.4#  ' @0x22a6
        var_seg5_0084 = 0.531#  ' @0x22b6
        var_seg5_0082 = 0.531#  ' @0x22c6
        var_seg5_0086 = 0#  ' @0x22d6
        var_seg5_0088 = 0.562#  ' @0x22de
        global_008a = 0  ' @0x22ee
    Case 17
        var_seg5_0060 = 1.625#  ' @0x2308
        var_seg5_0066 = 1.625#  ' @0x2318
        global_007c = 4  ' @0x2328
        var_seg5_007e = 0.5#  ' @0x2330
        var_seg5_0080 = 0.5#  ' @0x2340
        var_seg5_0084 = 0.438#  ' @0x2350
        var_seg5_0082 = 0.438#  ' @0x2360
        var_seg5_0086 = 0.042#  ' @0x2370
        var_seg5_0088 = 0.375#  ' @0x2380
        global_008a = 1  ' @0x2390
    Case 18
        var_seg5_0060 = 2.5#  ' @0x23aa
        var_seg5_0066 = 2.5#  ' @0x23ba
        global_007c = 3  ' @0x23ca
        var_seg5_007e = 0.5#  ' @0x23d2
        var_seg5_0080 = 0.5#  ' @0x23e2
        var_seg5_0084 = 0.25#  ' @0x23f2
        var_seg5_0082 = 0.25#  ' @0x2402
        var_seg5_0086 = 0#  ' @0x2412
        var_seg5_0088 = 0.25#  ' @0x241a
        global_008a = 1  ' @0x242a
    Case 19
        var_seg5_0060 = 3.333#  ' @0x2444
        var_seg5_0066 = 3.333#  ' @0x2454
        global_007c = 2  ' @0x2464
        var_seg5_007e = 0.5#  ' @0x246c
        var_seg5_0080 = 0.5#  ' @0x247c
        var_seg5_0084 = 0.625#  ' @0x248c
        var_seg5_0082 = 0.625#  ' @0x249c
        var_seg5_0086 = 0#  ' @0x24ac
        var_seg5_0088 = 0.604#  ' @0x24b4
        global_008a = 1  ' @0x24c4
    Case 20
        var_seg5_0060 = 1.667#  ' @0x24de
        var_seg5_0066 = 3.5#  ' @0x24ee
        global_007c = 2  ' @0x24fe
        var_seg5_007e = 0.5#  ' @0x2506
        var_seg5_0080 = 0.4#  ' @0x2516
        var_seg5_0084 = 0.5#  ' @0x2526
        var_seg5_0082 = 0.5#  ' @0x2536
        var_seg5_0086 = 0#  ' @0x2546
        var_seg5_0088 = 0.5#  ' @0x254e
        global_008a = 0  ' @0x255e
    Case 21
        var_seg5_0060 = 1.833#  ' @0x2578
        var_seg5_0066 = 3.063#  ' @0x2588
        global_007c = 2  ' @0x2598
        var_seg5_007e = 0.917#  ' @0x25a0
        var_seg5_0080 = 0.917#  ' @0x25b0
        var_seg5_0084 = 1.069#  ' @0x25c0
        var_seg5_0082 = 1.069#  ' @0x25d0
        var_seg5_0086 = 0#  ' @0x25e0
        var_seg5_0088 = 0.237#  ' @0x25e8
        global_008a = 0  ' @0x25f8
    Case 22
        var_seg5_0060 = 0.667#  ' @0x2612
        var_seg5_0066 = 5.813#  ' @0x2622
        global_007c = 1  ' @0x2632
        var_seg5_007e = 0.5#  ' @0x263a
        var_seg5_0080 = 0.4#  ' @0x264a
        var_seg5_0084 = 1.344#  ' @0x265a
        var_seg5_0082 = 1.344#  ' @0x266a
        var_seg5_0086 = 0#  ' @0x267a
        var_seg5_0088 = 0#  ' @0x2682
        global_008a = 0  ' @0x268a
    Case 23
        var_seg5_0060 = 2.333#  ' @0x26a4
        var_seg5_0066 = 3.375#  ' @0x26b4
        global_007c = 2  ' @0x26c4
        var_seg5_007e = 0.583#  ' @0x26cc
        var_seg5_0080 = 0.583#  ' @0x26dc
        var_seg5_0084 = 0.688#  ' @0x26ec
        var_seg5_0082 = 0.688#  ' @0x26fc
        var_seg5_0086 = 0.167#  ' @0x270c
        var_seg5_0088 = 0.375#  ' @0x271c
        global_008a = 0  ' @0x272c
    Case 24
        var_seg5_0060 = 2#  ' @0x2746
        var_seg5_0066 = 3.5#  ' @0x274e
        global_007c = 2  ' @0x275e
        var_seg5_007e = 0.5#  ' @0x2766
        var_seg5_0080 = 0.5#  ' @0x2776
        var_seg5_0084 = 0.75#  ' @0x2786
        var_seg5_0082 = 0.75#  ' @0x2796
        var_seg5_0086 = 0#  ' @0x27a6
        var_seg5_0088 = 0#  ' @0x27ae
        global_008a = 0  ' @0x27b6
    Case 25
        var_seg5_0060 = 2.167#  ' @0x27d0
        var_seg5_0066 = 3.5#  ' @0x27e0
        global_007c = 2  ' @0x27f0
        var_seg5_007e = 1.167#  ' @0x27f8
        var_seg5_0080 = 1.067#  ' @0x2808
        var_seg5_0084 = 0.75#  ' @0x2818
        var_seg5_0082 = 0.75#  ' @0x2828
        var_seg5_0086 = 0#  ' @0x2838
        var_seg5_0088 = 0#  ' @0x2840
        global_008a = 0  ' @0x2848
    Case 26
        var_seg5_0060 = 3#  ' @0x2862
        var_seg5_0066 = 4#  ' @0x286a
        global_007c = 2  ' @0x2872
        var_seg5_007e = 1.125#  ' @0x287a
        var_seg5_0080 = 0#  ' @0x288a
        var_seg5_0084 = 0.25#  ' @0x2892
        var_seg5_0082 = 0.25#  ' @0x28a2
        var_seg5_0086 = 0#  ' @0x28b2
        var_seg5_0088 = 0#  ' @0x28ba
        global_008a = 0  ' @0x28c2
    Case 27
        var_seg5_0060 = 2.167#  ' @0x28dc
        var_seg5_0066 = 4#  ' @0x28ec
        global_007c = 2  ' @0x28f4
        var_seg5_007e = 1.167#  ' @0x28fc
        var_seg5_0080 = 0#  ' @0x290c
        var_seg5_0084 = 0.25#  ' @0x2914
        var_seg5_0082 = 0.25#  ' @0x2924
        var_seg5_0086 = 0#  ' @0x2934
        var_seg5_0088 = 0#  ' @0x293c
        global_008a = 0  ' @0x2944
    Case 28
        var_seg5_0060 = 3#  ' @0x295e
        var_seg5_0066 = 5#  ' @0x2966
        global_007c = 1  ' @0x296e
        var_seg5_007e = 1#  ' @0x2976
        var_seg5_0080 = 1#  ' @0x297e
        var_seg5_0084 = 1.75#  ' @0x2986
        var_seg5_0082 = 1.75#  ' @0x2996
        var_seg5_0086 = 0#  ' @0x29a6
        var_seg5_0088 = 0#  ' @0x29ae
        global_008a = 0  ' @0x29b6
    Case 29
        var_seg5_0060 = 4#  ' @0x29d0
        var_seg5_0066 = 6#  ' @0x29d8
        global_007c = 1  ' @0x29e0
        var_seg5_007e = 1.5#  ' @0x29e8
        var_seg5_0080 = 1.5#  ' @0x29f8
        var_seg5_0084 = 1.25#  ' @0x2a08
        var_seg5_0082 = 1.25#  ' @0x2a18
        var_seg5_0086 = 0#  ' @0x2a28
        var_seg5_0088 = 0#  ' @0x2a30
        global_008a = 0  ' @0x2a38
    Case Else
        GoTo Label_2a50  ' 保留標籤：branch_semantics_unverified；@0x2a40
    End Select
    Label_2a50:  ' 保留標籤（結構化證據不足）
    global_000c.prop_33 = LTrim$(Str$(var_seg5_0060))  ' @0x2a50；Str$（dispatch id45）
    global_000c.prop_34 = LTrim$(Str$(var_seg5_0066))  ' @0x2a68；Str$（dispatch id45）
End Sub

Sub seg5_Proc10(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    For local_008e = 1 To 8  ' @0x2a88
        ctl_18(local_008e).prop_08 = (0)  ' @0x2a98
    Next local_008e  ' @0x2ab2
    ctl_20(local_008c).prop_00 = var_seg5_0090(local_008c)  ' @0x2abe
End Sub

Sub seg5_Proc11(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    global_000c.prop_01 = (0)  ' @0x2ae8
    global_000c.prop_51 = (0)  ' @0x2afa
    ctl_20(local_0096).prop_00 = var_seg5_0090(local_0096)  ' @0x2b0c
    For local_0098 = 1 To 8  ' @0x2b2e
        ctl_18(local_0098).prop_08 = (0)  ' @0x2b3e
        If (local_0098) = False Then GoTo @0x2b66  ' 保留標籤：target_mid_stmt；@0x2b58
        GoTo Label_308e  ' 保留標籤：branch_semantics_unverified；@0x2b62；Select dispatch 雙目標分支
        Select Case local_0098
        Case 1
            ctl_18(local_0098).prop_04 = (ctl_20(local_0096).prop_06 - ctl_18(local_0098).prop_05)  ' @0x2b72
            ctl_18(local_0098).prop_03 = (ctl_20(local_0096).prop_05 - ctl_18(local_0098).prop_05)  ' @0x2bb4
        Case 2
            ctl_18(local_0098).prop_04 = (ctl_20(local_0096).prop_06 - ctl_18(local_0098).prop_05)  ' @0x2c06
            ctl_18(local_0098).prop_03 = ((ctl_20(local_0096).prop_05 + (ctl_20(local_0096).prop_07 / 2)) - (ctl_18(local_0098).prop_05 / 2))  ' @0x2c48
        Case 3
            ctl_18(local_0098).prop_04 = (ctl_20(local_0096).prop_06 - ctl_18(local_0098).prop_05)  ' @0x2cbe
            ctl_18(local_0098).prop_03 = (ctl_20(local_0096).prop_05 + ctl_20(local_0096).prop_07)  ' @0x2d00
        Case 4
            ctl_18(local_0098).prop_04 = ((ctl_20(local_0096).prop_06 + (ctl_20(local_0096).prop_08 / 2)) - (ctl_18(local_0098).prop_05 / 2))  ' @0x2d50
            ctl_18(local_0098).prop_03 = (ctl_20(local_0096).prop_05 + ctl_20(local_0096).prop_07)  ' @0x2db6
        Case 5
            ctl_18(local_0098).prop_04 = (ctl_20(local_0096).prop_06 + ctl_20(local_0096).prop_08)  ' @0x2e06
            ctl_18(local_0098).prop_03 = (ctl_20(local_0096).prop_05 + ctl_20(local_0096).prop_07)  ' @0x2e46
        Case 6
            ctl_18(local_0098).prop_04 = (ctl_20(local_0096).prop_06 + ctl_20(local_0096).prop_08)  ' @0x2e96
            ctl_18(local_0098).prop_03 = ((ctl_20(local_0096).prop_05 + (ctl_20(local_0096).prop_07 / 2)) - (ctl_18(local_0098).prop_05 / 2))  ' @0x2ed6
        Case 7
            ctl_18(local_0098).prop_04 = (ctl_20(local_0096).prop_06 + ctl_20(local_0096).prop_08)  ' @0x2f4c
            ctl_18(local_0098).prop_03 = (ctl_20(local_0096).prop_05 - ctl_18(local_0098).prop_05)  ' @0x2f8c
        Case 8
            ctl_18(local_0098).prop_04 = ((ctl_20(local_0096).prop_06 + (ctl_20(local_0096).prop_08 / 2)) - (ctl_18(local_0098).prop_05 / 2))  ' @0x2fde
            ctl_18(local_0098).prop_03 = (ctl_20(local_0096).prop_05 - ctl_18(local_0098).prop_05)  ' @0x3044
        End Select
        Label_308e:  ' 保留標籤（結構化證據不足）
        ctl_18(local_0098).prop_09 = (0)  ' @0x308e
        ctl_18(local_0098).prop_08 = (-1)  ' @0x30a8
    Next local_0098  ' @0x30c4
End Sub

Sub seg5_Proc12(arg1 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7（kind/回傳/參數數證實；參數型別/ByVal-ByRef 未解，Variant 推定）；合併證據型別推定（tile/partial slot/呼叫端標記/事件形狀逐位置合併，衝突不採，推定明標，不計證實）
    For local_009c = 1 To 8  ' @0x30d8
        ctl_18(local_009c).prop_08 = (0)  ' @0x30e8
    Next local_009c  ' @0x3102
End Sub

Sub seg5_Proc13(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    global_000c.prop_01 = (0)  ' @0x3116
    global_000c.prop_51 = (0)  ' @0x3128
    For local_00a0 = 1 To 8  ' @0x313a
        ctl_18(local_00a0).prop_08 = (0)  ' @0x314a
        If (local_00a0) = False Then GoTo @0x3172  ' 保留標籤：target_mid_stmt；@0x3164
        GoTo Label_369a  ' 保留標籤：branch_semantics_unverified；@0x316e；Select dispatch 雙目標分支
        Select Case local_00a0
        Case 1
            ctl_18(local_00a0).prop_04 = (ctl_16(local_009e).prop_06 - ctl_18(local_00a0).prop_05)  ' @0x317e
            ctl_18(local_00a0).prop_03 = (ctl_16(local_009e).prop_05 - ctl_18(local_00a0).prop_05)  ' @0x31c0
        Case 2
            ctl_18(local_00a0).prop_04 = (ctl_16(local_009e).prop_06 - ctl_18(local_00a0).prop_05)  ' @0x3212
            ctl_18(local_00a0).prop_03 = ((ctl_16(local_009e).prop_05 + (ctl_16(local_009e).prop_07 / 2)) - (ctl_18(local_00a0).prop_05 / 2))  ' @0x3254
        Case 3
            ctl_18(local_00a0).prop_04 = (ctl_16(local_009e).prop_06 - ctl_18(local_00a0).prop_05)  ' @0x32ca
            ctl_18(local_00a0).prop_03 = (ctl_16(local_009e).prop_05 + ctl_16(local_009e).prop_07)  ' @0x330c
        Case 4
            ctl_18(local_00a0).prop_04 = ((ctl_16(local_009e).prop_06 + (ctl_16(local_009e).prop_08 / 2)) - (ctl_18(local_00a0).prop_05 / 2))  ' @0x335c
            ctl_18(local_00a0).prop_03 = (ctl_16(local_009e).prop_05 + ctl_16(local_009e).prop_07)  ' @0x33c2
        Case 5
            ctl_18(local_00a0).prop_04 = (ctl_16(local_009e).prop_06 + ctl_16(local_009e).prop_08)  ' @0x3412
            ctl_18(local_00a0).prop_03 = (ctl_16(local_009e).prop_05 + ctl_16(local_009e).prop_07)  ' @0x3452
        Case 6
            ctl_18(local_00a0).prop_04 = (ctl_16(local_009e).prop_06 + ctl_16(local_009e).prop_08)  ' @0x34a2
            ctl_18(local_00a0).prop_03 = ((ctl_16(local_009e).prop_05 + (ctl_16(local_009e).prop_07 / 2)) - (ctl_18(local_00a0).prop_05 / 2))  ' @0x34e2
        Case 7
            ctl_18(local_00a0).prop_04 = (ctl_16(local_009e).prop_06 + ctl_16(local_009e).prop_08)  ' @0x3558
            ctl_18(local_00a0).prop_03 = (ctl_16(local_009e).prop_05 - ctl_18(local_00a0).prop_05)  ' @0x3598
        Case 8
            ctl_18(local_00a0).prop_04 = ((ctl_16(local_009e).prop_06 + (ctl_16(local_009e).prop_08 / 2)) - (ctl_18(local_00a0).prop_05 / 2))  ' @0x35ea
            ctl_18(local_00a0).prop_03 = (ctl_16(local_009e).prop_05 - ctl_18(local_00a0).prop_05)  ' @0x3650
        End Select
        Label_369a:  ' 保留標籤（結構化證據不足）
        If (local_00a0) = False Then GoTo @0x36a8  ' 保留標籤：target_mid_stmt；@0x369a
        GoTo Label_377c  ' 保留標籤：branch_semantics_unverified；@0x36a4；Select dispatch 雙目標分支；Select dispatch 雙目標分支
        Select Case local_00a0
        Case 1, 5
            ctl_18(local_00a0).prop_09 = 8  ' @0x36be
        Case 2, 6
            ctl_18(local_00a0).prop_09 = 7  ' @0x36f2
        Case 3, 7
            ctl_18(local_00a0).prop_09 = 6  ' @0x3726
        Case 4, 8
            ctl_18(local_00a0).prop_09 = 9  ' @0x375a
        End Select
        Label_377c:  ' 保留標籤（結構化證據不足）
        ctl_18(local_00a0).prop_08 = (-1)  ' @0x377c
    Next local_00a0  ' @0x3798
End Sub

Sub seg5_Proc14()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_00a4.prop_08 = 11  ' @0x37ac
    For local_00a6 = 1 To 60  ' @0x37bc
        ctl_20(local_00a6).prop_0a = (0)  ' @0x37ce
        ctl_19(local_00a6).prop_0a = (0)  ' @0x37e8
        If ((local_00a6 <= 10)) Then  ' @0x3802
            ctl_16(local_00a6).prop_0a = (0)  ' @0x3810
            ctl_17(local_00a6).prop_0a = (0)  ' @0x382a
        End If
    Next local_00a6  ' @0x3848
    global_000c.prop_0e.method_vt28()  ' @0x3854
    If (((global_00a8 = 1) And (var_seg5_00aa >= 0.05#))) Then  ' @0x3862
        For local_00ac = 0# To global_000c.prop_0e.prop_07 Step var_seg5_00aa  ' @0x3884
            For local_00ae = 0# To global_000c.prop_0e.prop_08 Step var_seg5_00aa  ' @0x38a4
                global_000c.prop_0e = QBColor(1)  ' @0x38c4
                global_000c.prop_0e.PSet ((local_00ac, local_00ae)), QBColor(1)  ' @0x38d8
            Next local_00ae  ' @0x38f6
        Next local_00ac  ' @0x3902
    End If
    If ((global_008a = 1)) Then  ' @0x3912
        local_00ac = ((global_000c.prop_0e.prop_05 + (global_000c.prop_0e.prop_08 / 2)) - 0.01#)  ' @0x3920
        local_00ae = ((global_000c.prop_0e.prop_06 + (global_000c.prop_0e.prop_08 / 2)) - 0.01#)  ' @0x3958
        global_000c.prop_0e.Circle ((local_00ac, local_00ae)), ((global_000c.prop_0e.prop_08 / 2) - 0.01#), QBColor(1)  ' @0x3990
    End If
    If ((global_00b0 > 0)) Then  ' @0x39d8
        global_000c.prop_0e.Line (var_seg5_00b2, var_seg5_00b4), ((global_000c.prop_0e.prop_07 - var_seg5_00b6), (global_000c.prop_0e.prop_08 - var_seg5_00b8)), 0 B
    End If
    If ((global_00b0 > 1)) Then  ' @0x3a32
        global_000c.prop_0e.Line (var_seg5_00ba, var_seg5_00bc), ((global_000c.prop_0e.prop_07 - var_seg5_00be), (global_000c.prop_0e.prop_08 - var_seg5_00c0)), 0 B
    End If
    For local_00a6 = 1 To global_00c2  ' @0x3a8c
        ctl_16(local_00a6).prop_0a = (-1)  ' @0x3a9e
    Next local_00a6  ' @0x3aba
    For local_00a6 = 1 To global_00c4  ' @0x3ac6
        ctl_17(local_00a6).prop_0a = (-1)  ' @0x3ad8
    Next local_00a6  ' @0x3af4
    For local_00a6 = 1 To global_00c6  ' @0x3b00
        ctl_19(local_00a6).prop_0a = (-1)  ' @0x3b12
    Next local_00a6  ' @0x3b2e
    global_00c8 = 0  ' @0x3b3a
    global_000c.prop_49 = var_seg5_0090(global_00ca)  ' @0x3b42
    Call seg5_Proc18()  ' @0x3b5c
    Call seg5_Proc11(var_seg5_00ca)  ' @0x3b64
    global_00a4.prop_08 = (0)  ' @0x3b70
End Sub

Sub seg5_Proc15(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    global_000c.prop_02 = ctl_17(local_00cc).prop_0d  ' @0x3b86
    global_000c.prop_02 = ctl_17(local_00cc).prop_12  ' @0x3ba8
    global_000c.prop_02 = ctl_17(local_00cc).prop_0f  ' @0x3bca
    global_000c.prop_02 = ctl_17(local_00cc).prop_0e  ' @0x3bec
    global_000c.prop_02 = ctl_17(local_00cc).prop_11  ' @0x3c0e
    If ((ctl_17(local_00cc).prop_0a = (0))) Then  ' @0x3c30
        local_00ce = 1
    End If
    ctl_17(local_00cc).prop_0a = (0)  ' @0x3c56
    If ((var_seg5_000e(local_00cc) = "")) Then  ' @0x3c70
        var_seg5_00d0 = " "  ' @0x3c8c
    Else
        var_seg5_00d0 = var_seg5_000e(local_00cc)  ' @0x3ca2
    End If
    ctl_17(local_00cc).prop_07 = global_000c.prop_02.TextWidth(var_seg5_00d0)  ' @0x3cb6
    ctl_17(local_00cc).prop_08 = global_000c.prop_02.TextWidth(var_seg5_00d0)  ' @0x3ce2
    If ((local_00ce = 0)) Then  ' @0x3d0e
        ctl_17(local_00cc).prop_0a = (-1)
    End If
End Sub

Sub seg5_Proc16(ByVal arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If (local_00d2) = False Then GoTo @0x3d4c  ' 保留標籤：target_mid_stmt；@0x3d3e
    GoTo Label_3e92  ' 保留標籤：branch_semantics_unverified；@0x3d48；Select dispatch 雙目標分支
    Select Case local_00d2
    Case 1
        var_seg5_00d6 = "fonts.wri"  ' @0x3d58
    Case 2
        var_seg5_00d6 = "mice.wri"  ' @0x3d80
    Case 3
        var_seg5_00d6 = "vendor.wri"  ' @0x3da8
    Case 4
        var_seg5_00d6 = "ui.wri"  ' @0x3dd2
    Case 5
        var_seg5_00d6 = "flix.wri"  ' @0x3df8
    Case 6
        var_seg5_00d6 = "party.wri"  ' @0x3e20
    Case 7
        var_seg5_00d6 = "fuzzy.wri"  ' @0x3e48
    Case 8
        var_seg5_00d6 = "editor.wri"  ' @0x3e70
    End Select
    Label_3e92:  ' 保留標籤（結構化證據不足）
    var_seg5_00d4 = (local_00da + var_seg5_00d6)  ' @0x3e92
    local_00d8 = Shell("write.exe", 1)  ' @0x3ea6
    SendKeys ("%F" & "O"), 1  ' @0x3ec4
    SendKeys (var_seg5_00d4 & "{enter}"), 1  ' @0x3ee2
    SendKeys ("% " & "x"), 1  ' @0x3efe
End Sub

Sub seg5_Proc17()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_00a4.prop_08 = 11  ' @0x3f24
    var_seg5_00e0 = "via.wri"  ' @0x3f34
    var_seg5_00de = ((var_seg5_00e4 & "\") & var_seg5_00e0)  ' @0x3f4a
    local_00e2 = Shell("write.exe", 1)  ' @0x3f66
    SendKeys ("%F" & "O"), 1  ' @0x3f84
    SendKeys (var_seg5_00de & "{enter}"), 1  ' @0x3fa2
    SendKeys ("% " & "x"), 1  ' @0x3fbe
    global_00a4.prop_08 = (0)  ' @0x3fdc
End Sub

Sub seg5_Proc18()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    For local_00e6 = 1 To global_00e8  ' @0x3ff2
        ctl_20(local_00e6).prop_0a = (-1)  ' @0x4004
    Next local_00e6  ' @0x4020
End Sub

Sub seg5_Proc19(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    global_00a4.prop_08 = 11  ' @0x4034
    Call seg5_Proc0(var_seg5_00ea)  ' @0x4044
    For local_00ec = 1 To global_00c4  ' @0x4050
        ctl_17(local_00ec).prop_0a = (0)  ' @0x4062
    Next local_00ec  ' @0x407c
    ctl_17(11).prop_0d = ctl_17(local_00ea).prop_0d  ' @0x4088
    ctl_17(11).prop_12 = ctl_17(local_00ea).prop_12  ' @0x40b2
    ctl_17(11).prop_11 = ctl_17(local_00ea).prop_11  ' @0x40dc
    ctl_17(11).prop_0e = ctl_17(local_00ea).prop_0e  ' @0x4106
    ctl_17(11).prop_0f = ctl_17(local_00ea).prop_0f  ' @0x4130
    ctl_17(11).prop_04 = ctl_17(local_00ea).prop_04  ' @0x415a
    ctl_17(11).prop_06 = ctl_17(local_00ea).prop_06  ' @0x4184
    ctl_17(11).prop_05 = ctl_17(local_00ea).prop_05  ' @0x41ae
    ctl_17(11).prop_08 = ctl_17(local_00ea).prop_08  ' @0x41d8
    ctl_17(11).prop_07 = ctl_17(local_00ea).prop_07  ' @0x4202
    ctl_17(11).prop_17 = ctl_17(local_00ea).prop_17  ' @0x422c
    ctl_17(11).prop_0c = ctl_17(local_00ea).prop_0c  ' @0x4256
    var_seg5_000e(11) = var_seg5_000e(local_00ea)  ' @0x4280
    For local_00ec = (local_00ea + 1) To global_00c4  ' @0x4296
        ctl_17((local_00ec - 1)).prop_0d = ctl_17(local_00ec).prop_0d  ' @0x42ae
        ctl_17((local_00ec - 1)).prop_12 = ctl_17(local_00ec).prop_12  ' @0x42dc
        ctl_17((local_00ec - 1)).prop_11 = ctl_17(local_00ec).prop_11  ' @0x430a
        ctl_17((local_00ec - 1)).prop_0e = ctl_17(local_00ec).prop_0e  ' @0x4338
        ctl_17((local_00ec - 1)).prop_0f = ctl_17(local_00ec).prop_0f  ' @0x4366
        ctl_17((local_00ec - 1)).prop_04 = ctl_17(local_00ec).prop_04  ' @0x4394
        ctl_17((local_00ec - 1)).prop_06 = ctl_17(local_00ec).prop_06  ' @0x43c2
        ctl_17((local_00ec - 1)).prop_05 = ctl_17(local_00ec).prop_05  ' @0x43f0
        ctl_17((local_00ec - 1)).prop_08 = ctl_17(local_00ec).prop_08  ' @0x441e
        ctl_17((local_00ec - 1)).prop_07 = ctl_17(local_00ec).prop_07  ' @0x444c
        ctl_17((local_00ec - 1)).prop_17 = ctl_17(local_00ec).prop_17  ' @0x447a
        ctl_17((local_00ec - 1)).prop_0c = ctl_17(local_00ec).prop_0c  ' @0x44a8
        var_seg5_000e((local_00ec - 1)) = var_seg5_000e(local_00ec)  ' @0x44d6
    Next local_00ec  ' @0x44f0
    ctl_17(global_00c4).prop_0d = ctl_17(11).prop_0d  ' @0x44fc
    ctl_17(global_00c4).prop_12 = ctl_17(11).prop_12  ' @0x4526
    ctl_17(global_00c4).prop_11 = ctl_17(11).prop_11  ' @0x4550
    ctl_17(global_00c4).prop_0e = ctl_17(11).prop_0e  ' @0x457a
    ctl_17(global_00c4).prop_0f = ctl_17(11).prop_0f  ' @0x45a4
    ctl_17(global_00c4).prop_04 = ctl_17(11).prop_04  ' @0x45ce
    ctl_17(global_00c4).prop_06 = ctl_17(11).prop_06  ' @0x45f8
    ctl_17(global_00c4).prop_05 = ctl_17(11).prop_05  ' @0x4622
    ctl_17(global_00c4).prop_08 = ctl_17(11).prop_08  ' @0x464c
    ctl_17(global_00c4).prop_07 = ctl_17(11).prop_07  ' @0x4676
    ctl_17(global_00c4).prop_17 = ctl_17(11).prop_17  ' @0x46a0
    ctl_17(global_00c4).prop_0c = ctl_17(11).prop_0c  ' @0x46ca
    var_seg5_000e(global_00c4) = var_seg5_000e(11)  ' @0x46f4
    local_00ea = global_00c4  ' @0x470a
    global_000c.prop_49 = var_seg5_000e(local_00ea)  ' @0x4714
    global_000c.method_4()  ' @0x472e
    Call seg5_Proc1(var_seg5_00ea)  ' @0x474c
    For local_00ec = 1 To global_00c4  ' @0x4758
        ctl_17(local_00ec).prop_0a = (-1)  ' @0x476a
    Next local_00ec  ' @0x4786
    If (global_000c.prop_49.prop_08) Then  ' @0x4792
    End If
    global_00a4.prop_08 = (0)  ' @0x47c4
End Sub

Sub seg5_Proc20(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    global_00a4.prop_08 = 11  ' @0x47da
    Call seg5_Proc0(var_seg5_00ee)  ' @0x47ea
    For local_00f0 = 1 To global_00c4  ' @0x47f6
        ctl_17(local_00f0).prop_0a = (0)  ' @0x4808
    Next local_00f0  ' @0x4822
    ctl_17(11).prop_0d = ctl_17(local_00ee).prop_0d  ' @0x482e
    ctl_17(11).prop_12 = ctl_17(local_00ee).prop_12  ' @0x4858
    ctl_17(11).prop_11 = ctl_17(local_00ee).prop_11  ' @0x4882
    ctl_17(11).prop_0e = ctl_17(local_00ee).prop_0e  ' @0x48ac
    ctl_17(11).prop_0f = ctl_17(local_00ee).prop_0f  ' @0x48d6
    ctl_17(11).prop_04 = ctl_17(local_00ee).prop_04  ' @0x4900
    ctl_17(11).prop_06 = ctl_17(local_00ee).prop_06  ' @0x492a
    ctl_17(11).prop_05 = ctl_17(local_00ee).prop_05  ' @0x4954
    ctl_17(11).prop_07 = ctl_17(local_00ee).prop_07  ' @0x497e
    ctl_17(11).prop_08 = ctl_17(local_00ee).prop_08  ' @0x49a8
    ctl_17(11).prop_17 = ctl_17(local_00ee).prop_17  ' @0x49d2
    var_seg5_000e(11) = var_seg5_000e(local_00ee)  ' @0x49fc
    ctl_17(11).prop_0c = ctl_17(local_00ee).prop_0c  ' @0x4a12
    For local_00f0 = (local_00ee - 1) To 1 Step (-1)  ' @0x4a3c
        ctl_17((local_00f0 + 1)).prop_0d = ctl_17(local_00f0).prop_0d  ' @0x4a56
        ctl_17((local_00f0 + 1)).prop_12 = ctl_17(local_00f0).prop_12  ' @0x4a84
        ctl_17((local_00f0 + 1)).prop_11 = ctl_17(local_00f0).prop_11  ' @0x4ab2
        ctl_17((local_00f0 + 1)).prop_0e = ctl_17(local_00f0).prop_0e  ' @0x4ae0
        ctl_17((local_00f0 + 1)).prop_0f = ctl_17(local_00f0).prop_0f  ' @0x4b0e
        ctl_17((local_00f0 + 1)).prop_04 = ctl_17(local_00f0).prop_04  ' @0x4b3c
        ctl_17((local_00f0 + 1)).prop_06 = ctl_17(local_00f0).prop_06  ' @0x4b6a
        ctl_17((local_00f0 + 1)).prop_05 = ctl_17(local_00f0).prop_05  ' @0x4b98
        ctl_17((local_00f0 + 1)).prop_07 = ctl_17(local_00f0).prop_07  ' @0x4bc6
        ctl_17((local_00f0 + 1)).prop_08 = ctl_17(local_00f0).prop_08  ' @0x4bf4
        ctl_17((local_00f0 + 1)).prop_17 = ctl_17(local_00f0).prop_17  ' @0x4c22
        ctl_17((local_00f0 + 1)).prop_0c = ctl_17(local_00f0).prop_0c  ' @0x4c50
        var_seg5_000e((local_00f0 + 1)) = var_seg5_000e(local_00f0)  ' @0x4c7e
    Next local_00f0  ' @0x4c98
    ctl_17(1).prop_0d = ctl_17(11).prop_0d  ' @0x4ca4
    ctl_17(1).prop_12 = ctl_17(11).prop_12  ' @0x4ccc
    ctl_17(1).prop_11 = ctl_17(11).prop_11  ' @0x4cf4
    ctl_17(1).prop_0e = ctl_17(11).prop_0e  ' @0x4d1c
    ctl_17(1).prop_0f = ctl_17(11).prop_0f  ' @0x4d44
    ctl_17(1).prop_04 = ctl_17(11).prop_04  ' @0x4d6c
    ctl_17(1).prop_06 = ctl_17(11).prop_06  ' @0x4d94
    ctl_17(1).prop_05 = ctl_17(11).prop_05  ' @0x4dbc
    ctl_17(1).prop_07 = ctl_17(11).prop_07  ' @0x4de4
    ctl_17(1).prop_08 = ctl_17(11).prop_08  ' @0x4e0c
    ctl_17(1).prop_17 = ctl_17(11).prop_17  ' @0x4e34
    ctl_17(1).prop_0c = ctl_17(11).prop_0c  ' @0x4e5c
    var_seg5_000e(1) = var_seg5_000e(11)  ' @0x4e84
    local_00ee = 1  ' @0x4e98
    global_000c.prop_49 = var_seg5_000e(local_00ee)  ' @0x4ea0
    global_000c.method_4()  ' @0x4eba
    Call seg5_Proc1(var_seg5_00ee)  ' @0x4ed8
    For local_00f0 = 1 To global_00c4  ' @0x4ee4
        ctl_17(local_00f0).prop_0a = (-1)  ' @0x4ef6
    Next local_00f0  ' @0x4f12
    If (global_000c.prop_49.prop_08) Then  ' @0x4f1e
    End If
    global_00a4.prop_08 = (0)  ' @0x4f50
End Sub

Sub seg5_Proc21(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    global_00a4.prop_08 = 11  ' @0x4f66
    Call seg5_Proc3(var_seg5_00f2)  ' @0x4f76
    For local_00f4 = 1 To global_00c6  ' @0x4f82
        ctl_19(local_00f4).prop_0a = (0)  ' @0x4f94
    Next local_00f4  ' @0x4fae
    ctl_19(61).prop_06 = ctl_19(local_00f2).prop_06  ' @0x4fba
    ctl_19(61).prop_05 = ctl_19(local_00f2).prop_05  ' @0x4fe4
    ctl_19(61).prop_07 = ctl_19(local_00f2).prop_07  ' @0x500e
    ctl_19(61).prop_08 = ctl_19(local_00f2).prop_08  ' @0x5038
    ctl_19(61).prop_03 = ctl_19(local_00f2).prop_03  ' @0x5062
    ctl_19(61).prop_1f = ctl_19(local_00f2).prop_1f  ' @0x508c
    For local_00f4 = (local_00f2 + 1) To global_00c6  ' @0x50b6
        ctl_19((local_00f4 - 1)).prop_06 = ctl_19(local_00f4).prop_06  ' @0x50ce
        ctl_19((local_00f4 - 1)).prop_05 = ctl_19(local_00f4).prop_05  ' @0x50fc
        ctl_19((local_00f4 - 1)).prop_07 = ctl_19(local_00f4).prop_07  ' @0x512a
        ctl_19((local_00f4 - 1)).prop_08 = ctl_19(local_00f4).prop_08  ' @0x5158
        ctl_19((local_00f4 - 1)).prop_03 = ctl_19(local_00f4).prop_03  ' @0x5186
        ctl_19((local_00f4 - 1)).prop_1f = ctl_19(local_00f4).prop_1f  ' @0x51b4
    Next local_00f4  ' @0x51e2
    ctl_19(global_00c6).prop_06 = ctl_19(61).prop_06  ' @0x51ee
    ctl_19(global_00c6).prop_05 = ctl_19(61).prop_05  ' @0x5218
    ctl_19(global_00c6).prop_07 = ctl_19(61).prop_07  ' @0x5242
    ctl_19(global_00c6).prop_08 = ctl_19(61).prop_08  ' @0x526c
    ctl_19(global_00c6).prop_03 = ctl_19(61).prop_03  ' @0x5296
    ctl_19(global_00c6).prop_1f = ctl_19(61).prop_1f  ' @0x52c0
    For local_00f4 = 1 To global_00c6  ' @0x52ea
        ctl_19(local_00f4).prop_0a = (-1)  ' @0x52fc
    Next local_00f4  ' @0x5318
    local_00f2 = global_00c6  ' @0x5324
    Call seg5_Proc4(var_seg5_00f2)  ' @0x532e
    If (global_000c.prop_49.prop_08) Then  ' @0x533a
    End If
    global_00a4.prop_08 = (0)  ' @0x536c
End Sub

Sub seg5_Proc22(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    global_00a4.prop_08 = 11  ' @0x5382
    Call seg5_Proc3(var_seg5_00f6)  ' @0x5392
    For local_00f8 = 1 To global_00c6  ' @0x539e
        ctl_19(local_00f8).prop_0a = (0)  ' @0x53b0
    Next local_00f8  ' @0x53ca
    ctl_19(61).prop_06 = ctl_19(local_00f6).prop_06  ' @0x53d6
    ctl_19(61).prop_05 = ctl_19(local_00f6).prop_05  ' @0x5400
    ctl_19(61).prop_07 = ctl_19(local_00f6).prop_07  ' @0x542a
    ctl_19(61).prop_08 = ctl_19(local_00f6).prop_08  ' @0x5454
    ctl_19(61).prop_03 = ctl_19(local_00f6).prop_03  ' @0x547e
    ctl_19(61).prop_1f = ctl_19(local_00f6).prop_1f  ' @0x54a8
    For local_00f8 = (local_00f6 - 1) To 1 Step (-1)  ' @0x54d2
        ctl_19((local_00f8 + 1)).prop_06 = ctl_19(local_00f8).prop_06  ' @0x54ec
        ctl_19((local_00f8 + 1)).prop_05 = ctl_19(local_00f8).prop_05  ' @0x551a
        ctl_19((local_00f8 + 1)).prop_07 = ctl_19(local_00f8).prop_07  ' @0x5548
        ctl_19((local_00f8 + 1)).prop_08 = ctl_19(local_00f8).prop_08  ' @0x5576
        ctl_19((local_00f8 + 1)).prop_03 = ctl_19(local_00f8).prop_03  ' @0x55a4
        ctl_19((local_00f8 + 1)).prop_1f = ctl_19(local_00f8).prop_1f  ' @0x55d2
    Next local_00f8  ' @0x5600
    ctl_19(1).prop_06 = ctl_19(61).prop_06  ' @0x560c
    ctl_19(1).prop_05 = ctl_19(61).prop_05  ' @0x5634
    ctl_19(1).prop_07 = ctl_19(61).prop_07  ' @0x565c
    ctl_19(1).prop_08 = ctl_19(61).prop_08  ' @0x5684
    ctl_19(1).prop_03 = ctl_19(61).prop_03  ' @0x56ac
    ctl_19(1).prop_1f = ctl_19(61).prop_1f  ' @0x56d4
    For local_00f8 = 1 To global_00c6  ' @0x56fc
        ctl_19(local_00f8).prop_0a = (-1)  ' @0x570e
    Next local_00f8  ' @0x572a
    local_00f6 = 1  ' @0x5736
    Call seg5_Proc4(var_seg5_00f6)  ' @0x573e
    If (global_000c.prop_49.prop_08) Then  ' @0x574a
    End If
    global_00a4.prop_08 = (0)  ' @0x577c
End Sub

Sub seg5_Proc23(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    global_00a4.prop_08 = 11  ' @0x5792
    Call seg5_Proc10(var_seg5_00fa)  ' @0x57a2
    For local_00fc = 1 To global_00e8  ' @0x57ae
        ctl_20(local_00fc).prop_0a = (0)  ' @0x57c0
    Next local_00fc  ' @0x57da
    ctl_20(61).prop_0c = ctl_20(local_00fa).prop_0c  ' @0x57e6
    ctl_20(61).prop_0d = ctl_20(local_00fa).prop_0d  ' @0x5810
    ctl_20(61).prop_11 = ctl_20(local_00fa).prop_11  ' @0x583a
    ctl_20(61).prop_0e = ctl_20(local_00fa).prop_0e  ' @0x5864
    ctl_20(61).prop_0f = ctl_20(local_00fa).prop_0f  ' @0x588e
    ctl_20(61).prop_04 = ctl_20(local_00fa).prop_04  ' @0x58b8
    ctl_20(61).prop_06 = ctl_20(local_00fa).prop_06  ' @0x58e2
    ctl_20(61).prop_05 = ctl_20(local_00fa).prop_05  ' @0x590c
    ctl_20(61).prop_00 = ctl_20(local_00fa).prop_00  ' @0x5936
    var_seg5_0090(61) = var_seg5_0090(local_00fa)  ' @0x5960
    For local_00fc = (local_00fa + 1) To global_00e8  ' @0x5976
        ctl_20((local_00fc - 1)).prop_0c = ctl_20(local_00fc).prop_0c  ' @0x598e
        ctl_20((local_00fc - 1)).prop_0d = ctl_20(local_00fc).prop_0d  ' @0x59bc
        ctl_20((local_00fc - 1)).prop_11 = ctl_20(local_00fc).prop_11  ' @0x59ea
        ctl_20((local_00fc - 1)).prop_0e = ctl_20(local_00fc).prop_0e  ' @0x5a18
        ctl_20((local_00fc - 1)).prop_0f = ctl_20(local_00fc).prop_0f  ' @0x5a46
        ctl_20((local_00fc - 1)).prop_04 = ctl_20(local_00fc).prop_04  ' @0x5a74
        ctl_20((local_00fc - 1)).prop_06 = ctl_20(local_00fc).prop_06  ' @0x5aa2
        ctl_20((local_00fc - 1)).prop_05 = ctl_20(local_00fc).prop_05  ' @0x5ad0
        ctl_20((local_00fc - 1)).prop_00 = ctl_20(local_00fc).prop_00  ' @0x5afe
        var_seg5_0090((local_00fc - 1)) = var_seg5_0090(local_00fc)  ' @0x5b2c
    Next local_00fc  ' @0x5b46
    ctl_20(global_00e8).prop_0c = ctl_20(61).prop_0c  ' @0x5b52
    ctl_20(global_00e8).prop_0d = ctl_20(61).prop_0d  ' @0x5b7c
    ctl_20(global_00e8).prop_11 = ctl_20(61).prop_11  ' @0x5ba6
    ctl_20(global_00e8).prop_0e = ctl_20(61).prop_0e  ' @0x5bd0
    ctl_20(global_00e8).prop_0f = ctl_20(61).prop_0f  ' @0x5bfa
    ctl_20(global_00e8).prop_04 = ctl_20(61).prop_04  ' @0x5c24
    ctl_20(global_00e8).prop_06 = ctl_20(61).prop_06  ' @0x5c4e
    ctl_20(global_00e8).prop_05 = ctl_20(61).prop_05  ' @0x5c78
    ctl_20(global_00e8).prop_00 = ctl_20(61).prop_00  ' @0x5ca2
    var_seg5_0090(global_00e8) = var_seg5_0090(61)  ' @0x5ccc
    local_00fa = global_00e8  ' @0x5ce2
    global_000c.method_4()  ' @0x5cec
    Call seg5_Proc11(var_seg5_00fa)  ' @0x5d0a
    global_000c.prop_49 = var_seg5_0090(local_00fa)  ' @0x5d16
    For local_00fc = 1 To global_00e8  ' @0x5d30
        ctl_20(local_00fc).prop_0a = (-1)  ' @0x5d42
    Next local_00fc  ' @0x5d5e
    If (global_000c.prop_49.prop_08) Then  ' @0x5d6a
    End If
    global_00a4.prop_08 = (0)  ' @0x5d9c
End Sub

Sub seg5_Proc24(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    global_00a4.prop_08 = 11  ' @0x5db2
    Call seg5_Proc10(var_seg5_00fe)  ' @0x5dc2
    For local_0100 = 1 To global_00e8  ' @0x5dce
        ctl_20(local_0100).prop_0a = (0)  ' @0x5de0
    Next local_0100  ' @0x5dfa
    ctl_20(61).prop_0c = ctl_20(local_00fe).prop_0c  ' @0x5e06
    ctl_20(61).prop_0d = ctl_20(local_00fe).prop_0d  ' @0x5e30
    ctl_20(61).prop_11 = ctl_20(local_00fe).prop_11  ' @0x5e5a
    ctl_20(61).prop_0e = ctl_20(local_00fe).prop_0e  ' @0x5e84
    ctl_20(61).prop_0f = ctl_20(local_00fe).prop_0f  ' @0x5eae
    ctl_20(61).prop_04 = ctl_20(local_00fe).prop_04  ' @0x5ed8
    ctl_20(61).prop_06 = ctl_20(local_00fe).prop_06  ' @0x5f02
    ctl_20(61).prop_05 = ctl_20(local_00fe).prop_05  ' @0x5f2c
    var_seg5_0090(61) = var_seg5_0090(local_00fe)  ' @0x5f56
    ctl_20(61).prop_00 = ctl_20(local_00fe).prop_00  ' @0x5f6c
    For local_0100 = (local_00fe - 1) To 1 Step (-1)  ' @0x5f96
        ctl_20((local_0100 + 1)).prop_0c = ctl_20(local_0100).prop_0c  ' @0x5fb0
        ctl_20((local_0100 + 1)).prop_0d = ctl_20(local_0100).prop_0d  ' @0x5fde
        ctl_20((local_0100 + 1)).prop_11 = ctl_20(local_0100).prop_11  ' @0x600c
        ctl_20((local_0100 + 1)).prop_0e = ctl_20(local_0100).prop_0e  ' @0x603a
        ctl_20((local_0100 + 1)).prop_0f = ctl_20(local_0100).prop_0f  ' @0x6068
        ctl_20((local_0100 + 1)).prop_04 = ctl_20(local_0100).prop_04  ' @0x6096
        ctl_20((local_0100 + 1)).prop_06 = ctl_20(local_0100).prop_06  ' @0x60c4
        ctl_20((local_0100 + 1)).prop_05 = ctl_20(local_0100).prop_05  ' @0x60f2
        ctl_20((local_0100 + 1)).prop_00 = ctl_20(local_0100).prop_00  ' @0x6120
        var_seg5_0090((local_0100 + 1)) = var_seg5_0090(local_0100)  ' @0x614e
    Next local_0100  ' @0x6168
    ctl_20(1).prop_0c = ctl_20(61).prop_0c  ' @0x6174
    ctl_20(1).prop_0d = ctl_20(61).prop_0d  ' @0x619c
    ctl_20(1).prop_11 = ctl_20(61).prop_11  ' @0x61c4
    ctl_20(1).prop_0e = ctl_20(61).prop_0e  ' @0x61ec
    ctl_20(1).prop_0f = ctl_20(61).prop_0f  ' @0x6214
    ctl_20(1).prop_04 = ctl_20(61).prop_04  ' @0x623c
    ctl_20(1).prop_06 = ctl_20(61).prop_06  ' @0x6264
    ctl_20(1).prop_05 = ctl_20(61).prop_05  ' @0x628c
    ctl_20(1).prop_00 = ctl_20(61).prop_00  ' @0x62b4
    var_seg5_0090(1) = var_seg5_0090(61)  ' @0x62dc
    local_00fe = 1  ' @0x62f0
    Call seg5_Proc11(var_seg5_00fe)  ' @0x62f8
    global_000c.prop_49 = var_seg5_0090(local_00fe)  ' @0x6304
    global_000c.method_4()  ' @0x631e
    For local_0100 = 1 To global_00e8  ' @0x633c
        ctl_20(local_0100).prop_0a = (-1)  ' @0x634e
    Next local_0100  ' @0x636a
    If (global_000c.prop_49.prop_08) Then  ' @0x6376
    End If
    global_00a4.prop_08 = (0)  ' @0x63a8
End Sub

Sub seg5_Proc25(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    Beep  ' @0x63be
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x63c2
    global_00a4.prop_08 = 11  ' @0x63c8
    Call seg5_Proc12(var_seg5_0102)  ' @0x63d8
    For local_0104 = 1 To global_00c2  ' @0x63e4
        ctl_16(local_0104).prop_0a = (0)  ' @0x63f6
    Next local_0104  ' @0x6410
    ctl_16(11).prop_03 = ctl_16(local_0102).prop_03  ' @0x641c
    var_seg5_0106(11) = var_seg5_0106(local_0102)  ' @0x6446
    ctl_16(11).prop_06 = ctl_16(local_0102).prop_06  ' @0x645c
    ctl_16(11).prop_05 = ctl_16(local_0102).prop_05  ' @0x6486
    ctl_16(11).prop_08 = ctl_16(local_0102).prop_08  ' @0x64b0
    ctl_16(11).prop_07 = ctl_16(local_0102).prop_07  ' @0x64da
    For local_0104 = (local_0102 + 1) To global_00c2  ' @0x6504
        ctl_16((local_0104 - 1)).prop_03 = ctl_16(local_0104).prop_03  ' @0x651c
        var_seg5_0106((local_0104 - 1)) = var_seg5_0106(local_0104)  ' @0x654a
        ctl_16((local_0104 - 1)).prop_06 = ctl_16(local_0104).prop_06  ' @0x6564
        ctl_16((local_0104 - 1)).prop_05 = ctl_16(local_0104).prop_05  ' @0x6592
        ctl_16((local_0104 - 1)).prop_08 = ctl_16(local_0104).prop_08  ' @0x65c0
        ctl_16((local_0104 - 1)).prop_07 = ctl_16(local_0104).prop_07  ' @0x65ee
    Next local_0104  ' @0x661c
    ctl_16(global_00c2).prop_03 = ctl_16(11).prop_03  ' @0x6628
    var_seg5_0106(global_00c2) = var_seg5_0106(11)  ' @0x6652
    ctl_16(global_00c2).prop_06 = ctl_16(11).prop_06  ' @0x6668
    ctl_16(global_00c2).prop_05 = ctl_16(11).prop_05  ' @0x6692
    ctl_16(global_00c2).prop_08 = ctl_16(11).prop_08  ' @0x66bc
    ctl_16(global_00c2).prop_07 = ctl_16(11).prop_07  ' @0x66e6
    For local_0104 = 1 To global_00c2  ' @0x6710
        ctl_16(local_0104).prop_0a = (-1)  ' @0x6722
    Next local_0104  ' @0x673e
    local_0102 = global_00c2  ' @0x674a
    Call seg5_Proc13(var_seg5_0102)  ' @0x6754
    If (global_000c.prop_49.prop_08) Then  ' @0x6760
    End If
    global_00a4.prop_08 = (0)  ' @0x6792
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub seg5_Proc26(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    Beep  ' @0x67a8
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x67ac
    global_00a4.prop_08 = 11  ' @0x67b2
    Call seg5_Proc12(var_seg5_010c)  ' @0x67c2
    For local_010e = 1 To global_00c2  ' @0x67ce
        ctl_16(local_010e).prop_0a = (0)  ' @0x67e0
    Next local_010e  ' @0x67fa
    ctl_16(11).prop_03 = ctl_16(local_010c).prop_03  ' @0x6806
    var_seg5_0106(11) = var_seg5_0106(local_010c)  ' @0x6830
    ctl_16(11).prop_06 = ctl_16(local_010c).prop_06  ' @0x6846
    ctl_16(11).prop_05 = ctl_16(local_010c).prop_05  ' @0x6870
    ctl_16(11).prop_08 = ctl_16(local_010c).prop_08  ' @0x689a
    ctl_16(11).prop_07 = ctl_16(local_010c).prop_07  ' @0x68c4
    For local_010e = (local_010c - 1) To 1 Step (-1)  ' @0x68ee
        ctl_16((local_010e + 1)).prop_03 = ctl_16(local_010e).prop_03  ' @0x6908
        var_seg5_0106((local_010e + 1)) = var_seg5_0106(local_010e)  ' @0x6936
        ctl_16((local_010e + 1)).prop_06 = ctl_16(local_010e).prop_06  ' @0x6950
        ctl_16((local_010e + 1)).prop_05 = ctl_16(local_010e).prop_05  ' @0x697e
        ctl_16((local_010e + 1)).prop_08 = ctl_16(local_010e).prop_08  ' @0x69ac
        ctl_16((local_010e + 1)).prop_07 = ctl_16(local_010e).prop_07  ' @0x69da
    Next local_010e  ' @0x6a08
    ctl_16(1).prop_03 = ctl_16(11).prop_03  ' @0x6a14
    var_seg5_0106(1) = var_seg5_0106(11)  ' @0x6a3c
    ctl_16(1).prop_06 = ctl_16(11).prop_06  ' @0x6a50
    ctl_16(1).prop_05 = ctl_16(11).prop_05  ' @0x6a78
    ctl_16(1).prop_08 = ctl_16(11).prop_08  ' @0x6aa0
    ctl_16(1).prop_07 = ctl_16(11).prop_07  ' @0x6ac8
    For local_010e = 1 To global_00c2  ' @0x6af0
        ctl_16(local_010e).prop_0a = (-1)  ' @0x6b02
    Next local_010e  ' @0x6b1e
    local_010c = 1  ' @0x6b2a
    Call seg5_Proc13(var_seg5_010c)  ' @0x6b32
    If (global_000c.prop_49.prop_08) Then  ' @0x6b3e
    End If
    global_00a4.prop_08 = (0)  ' @0x6b70
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

