' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 4/None)

Declare Function WinHelp Lib "User." (ByVal arg1 As Integer, ByVal arg2 As String, ByVal arg3 As Integer, ByRef arg4 As Any) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 4 處、寬度唯一解 4 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=String[推定]；arg3=Integer[強推定]；arg4=Any[推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；逐引數型別轉移推定（來源層 D、donor 0 支，本樣本未獨立證實）

Function seg4_Proc0() As Integer  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    If ((Not global_0012)) Then  ' @0x2
        local_0010 = -1  ' @0xe
    Else
        local_0010 = 0  ' @0x1c
        global_0012 = 0  ' @0x24
    End If
End Function

Function seg4_Proc1(arg1 As Integer, arg2 As Integer) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0018 < local_001a)) = False Then GoTo @0x54  ' 保留標籤：target_mid_stmt；@0x38
    local_0014 = local_0018
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown
    local_0014 = local_001a
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function seg4_Proc2(ByVal arg1 As String) As Variant  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If (((Len(local_001e) Mod 2) = 1)) = False Then GoTo @0x9a  ' 保留標籤：target_mid_stmt；@0x68
    var_seg4_001c = (local_001e & String$(1, 0))  ' @0x82
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x96
    var_seg4_001c = local_001e
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Sub seg4_Proc3(arg1 As Object)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_0026 = local_0022.prop_01  ' @0xb0
    local_0022 = 0  ' @0xbe
    For local_0024 = 1 To local_0022.prop_02  ' @0xcc
        local_0022.method_3(0)  ' @0xe4；method_3 推定 RemoveItem（Tier B 名稱）
    Next local_0024  ' @0x104
    local_0022 = local_0026  ' @0x110
End Sub

Sub seg4_Proc4(arg1 As Object)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_002c = 0  ' @0x126
    local_002c = Len(local_002c.prop_04)  ' @0x134
End Sub

Sub seg4_Proc5(arg1() As Variant, arg2 As Integer, arg3 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；部分型別未分類，Variant 推定明標）；標準事件形狀型別推定（未綁定事件、存取形判別一致，推定明標，不計證實）；合併證據型別推定（tile/partial slot/呼叫端標記/事件形狀逐位置合併，衝突不採，推定明標，不計證實）
    If ((local_0034 < 2)) Then  ' @0x154
        local_0034 = 2
    End If
    For local_0038 = local_0034 To local_0036  ' @0x168
        var_seg4_002e((local_0038 - 1)) = var_seg4_002e(local_0038)  ' @0x17c
    Next local_0038  ' @0x196
End Sub

Sub seg4_Proc6(arg1() As Variant, arg2 As Integer, arg3 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；部分型別未分類，Variant 推定明標）；標準事件形狀型別推定（未綁定事件、存取形判別一致，推定明標，不計證實）；合併證據型別推定（tile/partial slot/呼叫端標記/事件形狀逐位置合併，衝突不採，推定明標，不計證實）
    For local_0044 = local_0042 To local_0040 Step (-1)  ' @0x1aa
        var_seg4_003a((local_0044 + 1)) = var_seg4_003a(local_0044)  ' @0x1c2
    Next local_0044  ' @0x1dc
End Sub

Function seg4_Proc7(ByVal arg1 As String, ByVal arg2 As String) As Variant  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_004c = Len(local_0048)  ' @0x1f0
    local_004e = Len(local_004a)  ' @0x200
    var_seg4_0050 = UCase$(local_0048)  ' @0x210
    var_seg4_0052 = UCase$(local_004a)  ' @0x21c
    local_0054 = seg4_Proc1(local_004c, local_004e)  ' @0x228；間接呼叫 id2 模板命中 desc=0x1e8
    For local_0056 = 1 To local_0054  ' @0x240
        local_005a = Asc(Mid$(global_0050, local_0056, 1))  ' @0x252
        local_005e = Asc(Mid$(global_0052, local_0056, 1))  ' @0x26c
        If ((local_005a < local_005e)) = False Then GoTo @0x2ba  ' 保留標籤：target_mid_stmt；@0x284
        global_0046 = "<"  ' @0x298
        local_0058 = 1  ' @0x2a8
        Exit For ' kind3c 落點迴圈出口  ' @0x2b0；Exit kind 0x3c（Exit For/Do 依目標推定）
        GoTo Label_02f0  ' 保留標籤：user_goto_or_exit_unknown；@0x2b6
        If ((local_005a > local_005e)) = False Then GoTo Label_02f0  ' 保留標籤：unreachable_part
        global_0046 = ">"  ' @0x2ce
        local_0058 = 1  ' @0x2de
        Exit For ' kind3c 落點迴圈出口  ' @0x2e6；Exit kind 0x3c（Exit For/Do 依目標推定）
    Next local_0056  ' @0x2f0
    If ((local_0058 = 0)) Then  ' @0x2fc
        If ((local_004c = local_004e)) = False Then GoTo @0x332  ' 保留標籤：target_mid_stmt；@0x30c
        global_0046 = "="  ' @0x31e
        GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x32e
        If ((local_004c > local_004e)) = False Then GoTo @0x358  ' 保留標籤：unreachable_part
        global_0046 = ">"  ' @0x344
        GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x354
        global_0046 = "<"
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function seg4_Proc8(ByVal arg1 As String) As Variant  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    var_seg4_0064 = String$(1, 0)  ' @0x378
    local_0066 = InStr(local_0062, global_0064)  ' @0x386
    If ((local_0066 = 0)) Then  ' @0x39c
        var_seg4_0060 = local_0062  ' @0x3aa
    Else
        var_seg4_0060 = Left$(local_0062, (local_0066 - 1))  ' @0x3ba
    End If
End Function

