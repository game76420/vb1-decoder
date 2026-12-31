' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 4/None)

Declare Function CreateCompatibleDC Lib "GDI." (ByVal arg1 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）
Declare Function DeleteDC Lib "GDI." (ByVal arg1 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）
' [declare unresolved] Declare Function Escape Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByVal arg4 As Long, ByVal arg5 As Long) As Integer
Declare Function SelectObject Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 2 處、寬度唯一解 2 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）
Declare Function StretchBlt Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByVal arg4 As Integer, ByVal arg5 As Integer, ByVal arg6 As Integer, ByVal arg7 As Integer, ByVal arg8 As Integer, ByVal arg9 As Integer, ByVal arg10 As Integer, ByVal arg11 As Long) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；arg3=Integer[強推定]；arg4=Integer[強推定]；arg5=Integer[強推定]；arg6=Integer[強推定]；arg7=Integer[強推定]；arg8=Integer[強推定]；arg9=Integer[強推定]；arg10=Integer[強推定]；arg11=Long[證實]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）
Declare Function GetWindowsDirectory Lib "Kernel." (ByVal arg1 As String, ByVal arg2 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=String[推定]；arg2=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）

Sub seg4_Proc0()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_0008 = Space$(144)  ' @0x2
    If ((GetWindowsDirectory(global_0008, 144) = 0)) Then  ' @0x10；間接呼叫 id2 模板命中 desc=0x290
        global_0008 = ""
    Else
        global_0008 = LTrim$(global_0008)  ' @0x48
        local_000a = Asc(Right$(global_0008, 1))  ' @0x58
        local_000e = Len(global_0008)  ' @0x6c
        If ((local_000a = 0)) Then  ' @0x7a
            global_0008 = Left$(global_0008, (local_000e - 1))
        End If
        global_0008 = (global_0008 & "\")  ' @0xa0
    End If
End Sub

Sub seg4_Proc1()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_0016 = Val(global_0014.prop_12.prop_00)  ' @0xbe
    For local_001a = 3 To 7  ' @0xd6
        ctl_26(local_001a).prop_02 = ctl_26(1).prop_02  ' @0xea
    Next local_001a  ' @0x110
    If ((global_001e = 1)) Then  ' @0x11c
        ctl_26(local_0016).prop_02 = global_0014.prop_1b.prop_02
    End If
    Select Case local_0016  ' @0x148；DUP_SELECT Select Case 頭（第二十二輪 D）
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x152；Select dispatch 雙目標分支
    Select Case local_0016
    Case 3
        ctl_26(1).prop_03 = 1150  ' @0x164
        global_0020 = 1150  ' @0x17e
        global_0022 = 3000  ' @0x188
        For local_001a = 2 To 3  ' @0x192
            ctl_26(local_001a).prop_03 = (ctl_26(1).prop_03 + ((local_001a - 1) * 3000))  ' @0x1a6
        Next local_001a  ' @0x1e4
    Case 4
        ctl_26(1).prop_03 = 980  ' @0x202
        global_0020 = 980  ' @0x21c
        global_0022 = 2100  ' @0x226
        For local_001a = 2 To 4  ' @0x230
            ctl_26(local_001a).prop_03 = (ctl_26(1).prop_03 + ((local_001a - 1) * 2100))  ' @0x244
        Next local_001a  ' @0x282
    Case 5
        ctl_26(1).prop_03 = 665  ' @0x2a0
        global_0020 = 665  ' @0x2ba
        global_0022 = 1730  ' @0x2c4
        For local_001a = 2 To 5  ' @0x2ce
            ctl_26(local_001a).prop_03 = (ctl_26(1).prop_03 + ((local_001a - 1) * 1730))  ' @0x2e2
        Next local_001a  ' @0x320
    Case 6
        ctl_26(1).prop_03 = 300  ' @0x33e
        global_0020 = 300  ' @0x358
        global_0022 = 1530  ' @0x362
        For local_001a = 2 To 6  ' @0x36c
            ctl_26(local_001a).prop_03 = (ctl_26(1).prop_03 + ((local_001a - 1) * 1530))  ' @0x380
        Next local_001a  ' @0x3be
    Case 7
        ctl_26(1).prop_03 = 50  ' @0x3dc
        global_0020 = 50  ' @0x3f6
        global_0022 = 1362  ' @0x400
        For local_001a = 2 To 7  ' @0x40a
            ctl_26(local_001a).prop_03 = (ctl_26(1).prop_03 + ((local_001a - 1) * 1362))  ' @0x41e
        Next local_001a  ' @0x45c
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

