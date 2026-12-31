' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 4/None)

' [declare unresolved] Declare Function BitBlt Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByVal arg4 As Integer, ByVal arg5 As Integer, ByVal arg6 As Integer, ByVal arg7 As Integer, ByVal arg8 As Integer, ByVal arg9 As Long) As Integer
' [declare unresolved] Declare Function createcompatibleDC Lib "GDI." (ByVal arg1 As Integer) As Integer
' [declare unresolved] Declare Function Createfont Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByVal arg4 As Integer, ByVal arg5 As Integer, ByVal arg6 As Integer, ByVal arg7 As Integer, ByVal arg8 As Integer, ByVal arg9 As Integer, ByVal arg10 As Integer, ByVal arg11 As Integer, ByVal arg12 As Integer, ByVal arg13 As Integer, ByVal arg14 As String) As Integer
' [declare unresolved] Declare Function CreatePen Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Long) As Integer
Declare Function CreateRectRgn Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByVal arg4 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；arg3=Integer[強推定]；arg4=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=8B
Declare Function CreateSolidBrush Lib "GDI." (ByVal arg1 As Long) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Long[證實]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=4B
' [declare unresolved] Declare Function deletedc Lib "GDI." (ByVal arg1 As Integer) As Integer
Declare Function deleteobject Lib "GDI." (ByVal arg1 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 2 處、寬度唯一解 2 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=2B
' [declare unresolved] Declare Function frameRgn Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByVal arg4 As Integer, ByVal arg5 As Integer) As Integer
' [declare unresolved] Declare Function gettextmetrics Lib "GDI." (ByVal arg1 As Integer, ByRef arg2 As TEXTMETRIC) As Integer
' [declare unresolved] Declare Function Globalfree Lib "Kernel." (ByVal arg1 As Integer) As Integer
Declare Sub invertrect Lib "User." (ByVal arg1 As Integer, ByRef arg2 As Any)
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Any[推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；逐引數型別轉移推定（來源層 D、donor 0 支，本樣本未獨立證實）；frame=6B
' [declare unresolved] Declare Sub LineTo Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer)
' [declare unresolved] Declare Sub moveto Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer)
Declare Function paintRgn Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=4B
' [declare unresolved] Declare Function restoreDC Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer) As Integer
' [declare unresolved] Declare Function saveDC Lib "GDI." (ByVal arg1 As Integer) As Integer
Declare Function Selectobject Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 2 處、寬度唯一解 2 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=4B
' [declare unresolved] Declare Function setbkmode Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer) As Integer
' [declare unresolved] Declare Function textout Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByVal arg4 As String, ByVal arg5 As Integer) As Integer
Declare Function sendmessage Lib "User." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByVal arg4 As Long) As Long
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 4 處、寬度唯一解 4 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；arg3=Integer[強推定]；arg4=Long[證實]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=10B
Declare Sub SetMapMode Lib "gdi.exe" (ByVal arg1 As Integer, ByVal arg2 As Integer)
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=4B

Function seg4_Proc0(ByVal arg1 As String, ByVal arg2 As Integer) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；型別 tag/存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_0094 = InStr(var_seg4_0090, ".")  ' @0x2
    If ((local_0094 > (0))) Then  ' @0x1c
        local_0098 = Mid$(var_seg4_0090, (local_0094 + 1))  ' @0x2c
    Else
        MsgBox "Extension name is missing", 0, -1  ' @0x4c
        local_008c = "error"  ' @0x76
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x8c
    End If
    If ((Mid$(var_seg4_0090, 2, 2) <> ":\")) Then  ' @0x96
        MsgBox ((("Enter full path name, including drive and directory." & Chr$(13)) & Chr$(10)) & "Example: C:\MyDir\MyFile.tif"), 0, -1  ' @0xbc
        local_008c = "error"  ' @0x142
    Else
        For var_seg4_009c = (0) To 12  ' @0x162
            If ((LCase$(local_0098) = var_seg4_003e(local_009c))) Then  ' @0x178
                local_00a0 = "ok"  ' @0x198
                GoTo Label_01c2  ' 保留標籤：user_goto_or_exit_unknown；@0x1ac
            End If
        Next var_seg4_009c  ' @0x1b6
        Label_01c2:  ' 保留標籤（結構化證據不足）
        If ((local_00a0 <> "ok")) Then  ' @0x1c2
            MsgBox "Unsupported format", 0, -1  ' @0x1dc
            local_008c = "error"  ' @0x200
        ElseIf ((local_0092 = 2)) Then  ' @0x220
            local_00a4 = Left$(var_seg4_0090, (local_0094 - 1))  ' @0x22e
            For var_seg4_009c = 1 To Len(local_00a4)  ' @0x248
                If ((Asc(Right$(local_00a4, local_009c)) = 92)) Then  ' @0x260
                    local_009c = (local_009c - 1)  ' @0x282
                    GoTo Label_02a8  ' 保留標籤：user_goto_or_exit_unknown；@0x292
                End If
            Next var_seg4_009c  ' @0x29c
            Label_02a8:  ' 保留標籤（結構化證據不足）
            local_00a4 = Right$(local_00a4, local_009c)  ' @0x2a8
            If ((local_009c > 8)) = False Then GoTo @0x328  ' 保留標籤：target_mid_stmt；@0x2c0
            MsgBox "Filename must not exceed 8 characters.", 0, -1  ' @0x2d0
            local_008c = "error"  ' @0x308
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x31e
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x324
            If ((local_009c > 6)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
            local_00a8 = Mid$(local_00a4, 7)  ' @0x338
            If ((Not (local_00a8 <> 0))) Then  ' @0x34e
                MsgBox "Last 2 characters of file base name must be numerals (001).", 0, -1  ' @0x35c
                local_008c = "error"  ' @0x3a8
            End If
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function seg4_Proc1() As Integer  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_00b0 = UBound(var_seg4_004c)  ' @0x3d2
    If ((local_00b0 > 0)) Then  ' @0x3e0
        For local_00ae = 1 To local_00b0  ' @0x3ee
            If ((var_seg4_0044(local_00ae) = -1)) Then  ' @0x400
                local_00ac = local_00ae  ' @0x414
                var_seg4_0044(local_00ae) = 0  ' @0x41e
                GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x42c
            End If
        Next local_00ae  ' @0x436
    End If
    var_seg4_004c(current_flag, (local_00b0 + 1))  ' partial @0x446；bare_array_fragment，降 partial（第十三輪 E）；bare 殘留未出現在下句渲染，降 partial（第十二輪 E）
    var_seg4_0044(current_flag, (local_00b0 + 1))  ' partial @0x45a；bare_array_fragment，降 partial（第十三輪 E）；bare 殘留未出現在下句渲染，降 partial（第十二輪 E）
    local_00ac = UBound(var_seg4_004c)  ' @0x46e
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function seg4_Proc2(ByVal arg1 As String, ByVal arg2 As Integer) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；型別 tag/存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x6ae  ' @0x484
    If (((var_seg4_00b6 = "") Or (var_seg4_00b6 = "0"))) Then  ' @0x48a
        local_00b2 = "error"  ' @0x4b2
    Else
        If ((var_seg4_00b6 <> 0)) Then  ' @0x4d2
            local_00ba = (Val(var_seg4_00b6) + local_00b8)  ' @0x4e0
            If ((local_00ba < (0))) Then  ' @0x4f6
                local_00b2 = "error"  ' @0x506
                GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x51c
            End If
        Else
            For var_seg4_00be = 1 To Len(var_seg4_00b6)  ' @0x52c
                local_00c2 = Right$(var_seg4_00b6, local_00be)  ' @0x544
                If ((Not (local_00c2 <> 0))) Then  ' @0x558
                    If ((local_00be = 1)) Then  ' @0x566
                        local_00b2 = "error"  ' @0x576
                        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x58c
                    Else
                        GoTo Label_05b2  ' 保留標籤：user_goto_or_exit_unknown；@0x598
                    End If
                End If
            Next var_seg4_00be  ' @0x5a6
            Label_05b2:  ' 保留標籤（結構化證據不足）
            local_00c2 = Mid$(local_00c2, 2)  ' @0x5b2
            local_00c2 = Val(local_00c2)  ' @0x5c8
            local_00c6 = (local_00be - 1)  ' @0x5d8
            local_00c2 = (local_00c2 + local_00b8)  ' @0x5e8
            local_00ca = Len(local_00c2)  ' @0x5fa
            If ((local_00c2 < (0))) Then  ' @0x608
                local_00b2 = "error"  ' @0x618
                GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x62e
            End If
            For var_seg4_00be = 1 To (local_00c6 - local_00ca)  ' @0x638
                local_00c2 = ("0" & local_00c2)  ' @0x654
            Next var_seg4_00be  ' @0x66c
            local_00ba = (Left$(var_seg4_00b6, (Len(var_seg4_00b6) - local_00c6)) & local_00c2)  ' @0x678
        End If
        local_00b2 = local_00ba  ' @0x6a0
        Err = 0  ' @0x6aa
        If ((Err <> 0)) Then  ' @0x6b6
            local_00b2 = "error"  ' @0x6c2
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Sub seg4_Proc3()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x6ea
    global_0070 = ""  ' @0x6f0
    If ((global_0064.prop_03.prop_17 <> "")) Then  ' @0x702
        global_0068 = global_0064.prop_03.prop_17  ' @0x722
        local_00ce = UCase$(Right$(var_seg4_0068, 3))  ' @0x734
    Else
        global_0068 = ""  ' @0x758
        local_00ce = ""  ' @0x76a
    End If
    If (((UCase$(local_00ce) = "TIF") Or (local_00ce = "DCX"))) Then  ' @0x780
        If ((global_0064.prop_03.prop_43 > 1)) Then  ' @0x7b8
            global_0070 = (((" Page " & (global_0064.prop_03.prop_44 + 1)) & " of ") & global_0064.prop_03.prop_43)  ' @0x7d0
            If ((global_0064.prop_03.prop_44 = (0))) = False Then GoTo @0x89a  ' 保留標籤：target_mid_stmt；@0x81c
            ctl_4(8).prop_08 = (0)  ' @0x834
            ctl_4(9).prop_08 = (0)  ' @0x84c
            ctl_4(10).prop_08 = -1  ' @0x864
            ctl_4(11).prop_08 = -1  ' @0x87c
            GoTo @0x98e  ' 保留標籤：branch_semantics_unverified；@0x896
            If (((global_0064.prop_03.prop_44 + 1) = global_0064.prop_03.prop_43)) = False Then GoTo Label_092a  ' 保留標籤：unreachable_part
            ctl_4(8).prop_08 = -1  ' @0x8c2
            ctl_4(9).prop_08 = -1  ' @0x8da
            ctl_4(10).prop_08 = (0)  ' @0x8f2
            ctl_4(11).prop_08 = (0)  ' @0x90a
            GoTo @0x98e  ' 保留標籤：user_goto_or_exit_unknown；@0x924
            Label_092a:  ' 保留標籤（結構化證據不足）
            ctl_4(8).prop_08 = -1  ' @0x92a
            ctl_4(9).prop_08 = -1  ' @0x942
            ctl_4(10).prop_08 = -1  ' @0x95a
            ctl_4(11).prop_08 = -1  ' @0x972
        Else
            ctl_4(8).prop_08 = (0)  ' @0x996
            ctl_4(9).prop_08 = (0)  ' @0x9ae
            ctl_4(10).prop_08 = (0)  ' @0x9c6
            ctl_4(11).prop_08 = (0)  ' @0x9de
        End If
    End If
    local_00d6 = global_0064.prop_03.prop_30  ' @0xa00
    If (((local_00d6 > 100) And (local_00d6 < 500))) Then  ' @0xa12
        var_seg4_003c = ((1440 / global_00dc.prop_09) / local_00d6)  ' @0xa32
    Else
        var_seg4_003c = (((1440 / global_00dc.prop_09) / local_00d6) * 10)  ' @0xa5a
    End If
    global_0064.method_19()  ' @0xa86
End Sub

Function seg4_Proc4(arg1 As Variant) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；型別 tag/存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0xaac
    local_00e6 = 11  ' @0xab2
    If ((global_00d4.prop_06 <> "")) Then  ' @0xabe
        var_seg4_00e2 = (global_00d4.prop_06 & Mid$(var_seg4_00e2, 3))  ' @0xada
    End If
    For var_seg4_00ea = (0) To (global_00f0.prop_fd - 1)  ' @0xafc
        If ((Val(var_seg4_0001.prop_2f) <> 0#)) Then  ' @0xb1a
            If ((var_seg4_0001.prop_0a <> 1)) Then  ' @0xb38
                local_00f2 = 1  ' @0xb52
                GoTo Label_0b76  ' 保留標籤：user_goto_or_exit_unknown；@0xb5c
            End If
        End If
    Next var_seg4_00ea  ' @0xb6a
    Label_0b76:  ' 保留標籤（結構化證據不足）
    If ((local_00f2 <> 1)) Then  ' @0xb76
        local_00f6 = seg4_Proc1()  ' @0xb86；間接呼叫 id2 模板命中 desc=0x560
        Set var_seg4_0064 = var_seg4_004c(local_00f6)  ' @0xb96
        global_0064.prop_2f = local_00f6  ' @0xbaa
        Call seg4_Proc3()  ' @0xbb8
    End If
    If ((global_0064.prop_03.prop_17 = var_seg4_00e2)) Then  ' @0xbc4
        global_0064.method_15()  ' @0xbde；method_15 推定 Show（Tier B 名稱）
        local_00e6 = (0)  ' @0xc00
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xc0a
    Else
        global_0064.prop_03 = var_seg4_00e2  ' @0xc16
        global_0064.prop_03 = ""  ' @0xc2a
        If ((global_0064.prop_03.prop_39 <> (0))) Then  ' @0xc44
            If ((MsgBox((var_seg4_00e2 & " file not found. "), 53, "Insert Disk") = 2)) Then  ' @0xc5c
                local_00e6 = (0)  ' @0xca8
                GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xcb2
            End If
        End If
        Call seg4_Proc3()  ' @0xcc0
        global_0064.prop_03 = (global_00fa * var_seg4_003c)  ' @0xcc8
        global_0064.prop_01 = (0)  ' @0xce4
        global_0064.prop_03.method_4()  ' @0xcf6
        local_00fc = Timer()  ' @0xd18
        global_0064.prop_00 = (var_seg4_00e2 & var_seg4_0070)  ' @0xd22
        local_0100 = ""  ' @0xd38
        global_0064.method_19()  ' @0xd4a
    End If
    local_00e6 = (0)  ' @0xd6c
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function seg4_Proc5(ByVal arg1 As Integer, ByVal arg2 As Integer) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0xd7e
    local_010e = 11  ' @0xd84
    For var_seg4_0112 = (0) To (global_00f0.prop_fd - 1)  ' @0xd90
        If ((Val(var_seg4_0001.prop_2f) <> 0#)) Then  ' @0xdae
            If ((var_seg4_0001.prop_0a <> 1)) Then  ' @0xdcc
                local_0116 = 1  ' @0xde6
                GoTo Label_0e0a  ' 保留標籤：user_goto_or_exit_unknown；@0xdf0
            End If
        End If
    Next var_seg4_0112  ' @0xdfe
    Label_0e0a:  ' 保留標籤（結構化證據不足）
    If ((local_0116 <> 1)) Then  ' @0xe0a
        local_011a = seg4_Proc1()  ' @0xe1a；間接呼叫 id2 模板命中 desc=0x560
        Set var_seg4_0064 = var_seg4_004c(local_011a)  ' @0xe2a
        global_0064.prop_2f = local_011a  ' @0xe3e
        Call seg4_Proc3()  ' @0xe4c
    End If
    local_011e = local_0108  ' @0xe58
    local_0122 = local_010a  ' @0xe64
    local_012a = global_0128.prop_06  ' @0xe70
    global_0128.prop_06 = (0)  ' @0xe7e
    For var_seg4_0112 = (0) To (global_0128.prop_06.prop_18 - 1)  ' @0xe90
        global_0128.prop_06 = local_0112  ' @0xeb2
        If ((UCase$(global_0128.prop_06) = "IMAGEFILE")) Then  ' @0xec4
            global_0128.prop_06 = local_011e  ' @0xef0
            global_0068 = global_0128.prop_06  ' @0xf02
            local_010c = 1  ' @0xf10
            GoTo Label_0f2e  ' 保留標籤：user_goto_or_exit_unknown；@0xf18
        End If
    Next var_seg4_0112  ' @0xf22
    Label_0f2e:  ' 保留標籤（結構化證據不足）
    If ((local_010c <> 1)) Then  ' @0xf2e
        global_0128.method_22(1)  ' @0xf3c
        local_010e = (0)  ' @0xf5c
    Else
        global_0128.prop_06 = local_0122  ' @0xf70
        global_0128.prop_06 = local_012e  ' @0xf82
        If ((global_00d4.prop_06 <> "")) Then  ' @0xf94
            global_0068 = (global_00d4.prop_06 & Mid$(var_seg4_0068, 3))  ' @0xfb0
        End If
        If ((global_0064.prop_03.prop_17 = var_seg4_0068)) Then  ' @0xfd4
            global_0064.method_15()  ' @0xfec；method_15 推定 Show（Tier B 名稱）
            local_010e = (0)  ' @0x100e
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1018
        Else
            global_0064.prop_06 = -1  ' @0x1024
            Do
                global_0064.prop_03 = var_seg4_0068  ' @0x103a
                global_0064.prop_03 = ""  ' @0x104c
                If ((global_0064.prop_03.prop_39 <> (0))) Then  ' @0x1066
                    If ((MsgBox((var_seg4_0068 & " file not found"), 53, "Insert Disk") = 2)) Then  ' @0x107e
                        local_010e = (0)  ' @0x10c6
                        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x10d0
                    End If
                Else
                    Exit Do ' kind3c 落點迴圈出口  ' @0x10e0；Exit kind 0x3c（Exit For/Do 依目標推定）
                End If
            Loop  ' @0x10ea
            Call seg4_Proc3()  ' @0x10f0
            global_0064.prop_03 = (global_00fa * var_seg4_003c)  ' @0x10f8
            global_0064.prop_01 = (0)  ' @0x1114
            global_0064.prop_03.method_4()  ' @0x1126
            local_0132 = Timer()  ' @0x1148
            global_0064.prop_00 = (local_012a & var_seg4_0070)  ' @0x1152
            local_012a = ""  ' @0x1166
            global_0064.method_19()  ' @0x1178
        End If
        local_010e = (0)  ' @0x119a
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

