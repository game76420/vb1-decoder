VERSION 2.00
Begin Form CopyFrom
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Copy From Diskette "
   ClientHeight    =   3690
   ClientLeft      =   2205
   ClientTop       =   2625
   ClientWidth     =   7230
   Height          =   3690
   Icon            =   CopyFrom.FRX:0000
   Left            =   2205
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2625
   Width           =   7230
   Begin CheckBox Check1
      BackColor       =   &H00C0C0C0&
      Caption         =   "No Expand"
      Height          =   255
      Left            =   3720
      TabIndex        =   10
      Top             =   120
      Width           =   1515
   End
   Begin CommandButton Command1
      Caption         =   "Copy Highlighted &Files(s)"
      Height          =   375
      Index           =   1
      Left            =   1380
      TabIndex        =   9
      Top             =   3180
      Width           =   2415
   End
   Begin FileListBox File1
      Height          =   2565
      Index           =   1
      Left            =   5670
      TabIndex        =   8
      Top             =   90
      Width           =   1455
   End
   Begin DirListBox Dir1
      Height          =   1830
      Index           =   1
      Left            =   3690
      TabIndex        =   4
      Top             =   810
      Width           =   1905
   End
   Begin DriveListBox Drive1
      Height          =   315
      Left            =   3690
      TabIndex        =   5
      Top             =   450
      Width           =   1905
   End
   Begin CommandButton Command2
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      Height          =   375
      Left            =   90
      TabIndex        =   6
      Top             =   270
      Width           =   1635
   End
   Begin Timer Timer1
      Enabled         =   0   'False
      Interval        =   1
      Left            =   540
      Top             =   3330
   End
   Begin CommandButton Command1
      Caption         =   "&Close"
      Height          =   375
      Index           =   0
      Left            =   4020
      TabIndex        =   2
      Top             =   3180
      Width           =   1275
   End
   Begin FileListBox File1
      Height          =   2565
      Index           =   0
      Left            =   2070   ' [inferred: geometry from scan, prop slot absent]
      Top             =   90
      Width           =   1455
   End
   Begin DirListBox Dir1
      Height          =   1830
      Index           =   0
      Left            =   0
      TabIndex        =   0
      Top             =   810
      Visible         =   0   'False
      Width           =   1995
   End
   Begin Label Label2
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      BackStyle       =   0
      Caption         =   "Diskette Label"
      ForeColor       =   &H00400000&
      Height          =   285
      Index           =   4
      Left            =   90
      TabIndex        =   7
      Top             =   90
      Width           =   1635
   End
   Begin Label Label1
      BackColor       =   &H00FF0000&
      BackStyle       =   0
      Caption         =   "Constructing Display... Please Wait!"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   13.5
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00400000&
      Height          =   1095
      Left            =   90
      TabIndex        =   3
      Top             =   990
      Width           =   1815
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [CopyFrom] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [CopyFrom] [event-tail] ff23 000000000000000000000000e9280000592900000000b12800000000000000000000000000000000000000002129 (raw, not a design property)
' [CopyFrom] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Check1] [event-tail] ff11 29270000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 61270000000000000000000000000000000000000000 (raw, not a design property)
' [Dir1] [event-tail] ff12 d12700000000000000000000000000000000000000000000 (raw, not a design property)
' [Drive1] [event-tail] ff8 09280000000000000000000000000000 (raw, not a design property)
' [Command2] [event-tail] ff11 99270000000000000000000000000000000000000000 (raw, not a design property)
' [Timer1] [event-tail] ff1 9129 (raw, not a design property)
' [Command1] [event-tail] ff11 61270000000000000000000000000000000000000000 (raw, not a design property)
' [Dir1] [event-tail] ff12 d12700000000000000000000000000000000000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Check1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CheckBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Select Case var_seg14_001c.prop_13  ' @0x2；DUP_SELECT Select Case 頭（第二十二輪 D）
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x10；Select dispatch 雙目標分支
    Select Case var_seg14_001c.prop_13
    Case 1
        MsgBox "Selecting this option causes Compressed Files to Remain Compressed Files when copied.", 64, "Diskers"  ' @0x22
    Case Else
        MsgBox "Automatic Un-Compression Enabled", 64, "Diskers"  ' @0xa0
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Command1_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (var_seg14_001c.prop_13) Then  ' @0xf2
        global_0030 = -1  ' @0x100
    Else
        global_0030 = 0  ' @0x10e
    End If
    If (local_0020) = False Then GoTo @0x128  ' 保留標籤：target_mid_stmt；@0x11a
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x124；Select dispatch 雙目標分支
    Select Case local_0020
    Case 0
        Me.method_vt30()  ' @0x134；vtable offset 0x30 method，名稱未定
    Case Else
        Select Case Me.method_vt30()
        Case 1
            var_seg14_0038 = (var_seg14_0034((0)).prop_0c + "\")  ' @0x14a
            var_seg14_003a = var_seg14_0038  ' @0x16e
            local_003c = InStr(var_seg14_0038, "\\")  ' @0x178
            If (local_003c) Then  ' @0x196
                var_seg14_0038 = (Mid$(var_seg14_0038, 1, local_003c) & Mid$(var_seg14_0038, (local_003c + 2)))  ' @0x1a0
                var_seg14_003a = var_seg14_0034((0)).prop_0c  ' @0x1c8
            End If
            var_seg14_003e = (var_seg14_0034(1).prop_0c + "\")  ' @0x1e2
            var_seg14_0040 = var_seg14_003e  ' @0x206
            local_003c = InStr(var_seg14_003e, "\\")  ' @0x210
            If (local_003c) Then  ' @0x22e
                var_seg14_003e = (Mid$(var_seg14_003e, 1, local_003c) & Mid$(var_seg14_003e, (local_003c + 2)))  ' @0x238
                var_seg14_0040 = var_seg14_0034(1).prop_0c  ' @0x260
            End If
            If (global_0030) Then  ' @0x27a
                For local_0042 = 0 To (var_seg14_0034((0)).prop_14 - 1)  ' @0x284
                    If (var_seg14_0034((0)).prop_25(local_0042)) Then  ' @0x2a8
                        var_seg14_0044 = (var_seg14_003a + var_seg14_0034((0)).prop_16(local_0042))  ' @0x2c6
                        var_seg14_0046 = (var_seg14_0040 + var_seg14_0034((0)).prop_16(local_0042))  ' @0x2ee
                        If (MhFileExists(var_seg14_0046)) Then  ' @0x316；間接呼叫 id2 模板命中 desc=0x2c0
                            local_004c = MsgBox("Overwrite existing file?", local_004a, -1)  ' @0x334
                            If ((local_004c <> local_0050)) Then  ' @0x36a
                                GoTo Label_end  ' 保留標籤：branch_semantics_unverified
                            End If
                        End If
                        local_0054 = MhCopyFile(var_seg14_0044, var_seg14_0046)  ' @0x388；間接呼叫 id2 模板命中 desc=0x288
                    End If
                Next local_0042  ' @0x3b2
            Else
                local_0058 = LZStart()  ' @0x3c4；間接呼叫 id2 模板命中 desc=0x4b8
                For local_0042 = 0 To (var_seg14_0034((0)).prop_14 - 1)  ' @0x3d6
                    If (var_seg14_0034((0)).prop_25(local_0042)) Then  ' @0x3fa
                        var_seg14_0044 = (var_seg14_003a + var_seg14_0034((0)).prop_16(local_0042))  ' @0x418
                        local_002a = LZOpenFile(var_seg14_0044, local_0024, var_seg14_005a)  ' @0x440；間接呼叫 id2 模板命中 desc=0x3d8
                        var_seg14_0046 = Space$(128)  ' @0x466
                        local_0058 = GetExpandedName(var_seg14_0044, var_seg14_0046)  ' @0x476；間接呼叫 id2 模板命中 desc=0x368
                        local_0060 = InStr(var_seg14_0046, Chr$(0))  ' @0x49e
                        If (local_0060) Then  ' @0x4b6
                            var_seg14_0046 = Mid$(var_seg14_0046, 1, (local_0060 - 1))  ' @0x4c2
                            For local_002e = Len(var_seg14_0046) To 1 Step (-1)  ' @0x4de
                                If ((Mid$(var_seg14_0046, local_002e, 1) = "\")) Then  ' @0x4fc
                                    var_seg14_0046 = Mid$(var_seg14_0046, (local_002e + 1))  ' @0x520
                                    GoTo Label_0554  ' 保留標籤：user_goto_or_exit_unknown；@0x538
                                End If
                            Next local_002e  ' @0x546
                            Label_0554:  ' 保留標籤（結構化證據不足）
                            var_seg14_0046 = (var_seg14_0040 & var_seg14_0046)  ' @0x554
                        Else
                            var_seg14_0046 = ""  ' @0x56e
                        End If
                        local_002c = LZOpenFile(var_seg14_0046, local_0028, var_seg14_0062)  ' @0x586；間接呼叫 id2 模板命中 desc=0x3d8
                        local_0066 = CopyLZFile(local_002a, local_002c)  ' @0x5ac；間接呼叫 id2 模板命中 desc=0x448
                        local_0054 = LZClose(local_002c)  ' @0x5c8；間接呼叫 id2 模板命中 desc=0x410
                        local_0054 = LZClose(local_002a)  ' @0x5e0；間接呼叫 id2 模板命中 desc=0x410
                    End If
                Next local_0042  ' @0x5fa
                Call LZDone()  ' @0x606
            End If
            var_seg14_0034(1).method_4()  ' @0x616
            MsgBox "Copy Completed", 64, "Diskers"  ' @0x63a
        End Select
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((ctl_5((0)).prop_13 = -1)) Then  ' @0x67a
        local_006e = 1  ' @0x698
    End If
    If ((ctl_5(1).prop_13 = -1)) Then  ' @0x6a4
        local_006e = 2  ' @0x6c2
    End If
    local_006e = 1  ' @0x6ce
    var_seg14_0072 = MhGetVolumeName(local_006e)  ' @0x6d6；間接呼叫 id2 模板命中 desc=0xbf0
    If (((Len(var_seg14_0072) = (0)) And (MhECode() <> 0))) Then  ' @0x6ec；間接呼叫 id2 模板命中 desc=0x8a8
        MsgBox "Unable to determine volume name.", 0, -1  ' @0x714
    End If
    var_seg14_0076 = ("Current volume name: " & var_seg14_0072)  ' @0x74a
    var_seg14_0076 = ((var_seg14_0076 & Chr$(13)) & "Enter new volume name:")  ' @0x774
    var_seg14_0078 = UCase$(InputBox(var_seg14_0076, -1, -1))  ' @0x7a8
    If (Len(var_seg14_0078)) Then  ' @0x7bc
        local_007c = MhSetVolumeName(local_006e, var_seg14_0078)  ' @0x7ca；間接呼叫 id2 模板命中 desc=0xe90
        If (local_007c) Then  ' @0x7e4
            var_seg14_007e = "Unable to set new volume name."  ' @0x7ee
        Else
            var_seg14_007e = ("The volume is now named " & var_seg14_0078)  ' @0x822
        End If
        var_seg14_0072 = MhGetVolumeName(local_006e)  ' @0x854；間接呼叫 id2 模板命中 desc=0xbf0
        If (((Len(var_seg14_0072) = (0)) And (MhECode() <> 0))) Then  ' @0x86a；間接呼叫 id2 模板命中 desc=0x8a8
            var_seg14_0082.prop_00 = "< unknown >"  ' @0x892
        Else
            var_seg14_0086 = LTrim$(var_seg14_0072)  ' @0x8b8
            If (Len(var_seg14_0086)) Then  ' @0x8c4
                var_seg14_0082.prop_00 = var_seg14_0072  ' @0x8d2
            Else
                var_seg14_0082.prop_00 = " [ none ] "  ' @0x8e8
            End If
        End If
        MsgBox var_seg14_007e, 0, -1  ' @0x910
    End If
End Sub

Sub Dir1_Change(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg14_0034(local_0088).prop_0c = var_seg14_008c(local_0088).prop_0c  ' @0x928
End Sub

Sub Drive1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg14_008c(1).prop_0c = var_seg14_0092.prop_0c  ' @0x952
End Sub

Sub File1_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_009a.field_020a = 63  ' @0x972
    global_00a0.prop_08 = 11  ' @0x980
    var_seg14_00a2 = (var_seg14_0034(local_0096).prop_0c + "\")  ' @0x990
    var_seg14_00a4 = var_seg14_00a2  ' @0x9b6
    local_00a6 = InStr(var_seg14_00a2, "\\")  ' @0x9c0
    If (local_00a6) Then  ' @0x9de
        var_seg14_00a2 = (Mid$(var_seg14_00a2, 1, local_00a6) & Mid$(var_seg14_00a2, (local_00a6 + 2)))  ' @0x9e8
        var_seg14_00a4 = var_seg14_0034(local_0096).prop_0c  ' @0xa10
    End If
    var_seg14_00a2 = (var_seg14_00a2 & LTrim$(var_seg14_0034(local_0096).prop_16(var_seg14_0034(local_0096).prop_15)))  ' @0xa2c
    For local_00a8 = 0 To (var_seg14_0034(local_0096).prop_14 - 1)  ' @0xa5e
        If (var_seg14_0034(local_0096).prop_25(local_00a8)) Then  ' @0xa84
            local_009c = (local_009c + 1)  ' @0xaa2
            If ((local_009c > 1)) Then  ' @0xab0
                GoTo Label_0ad8  ' 保留標籤：user_goto_or_exit_unknown；@0xabe
            End If
        End If
    Next local_00a8  ' @0xacc
    Label_0ad8:  ' 保留標籤（結構化證據不足）
    global_00a0.prop_08 = (0)  ' @0xad8
End Sub

Sub File1_PathChange(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 12）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((var_seg14_0034(local_00aa).prop_14 > (0))) Then  ' @0xaee
        var_seg14_0034(local_00aa).prop_15 = (0)  ' @0xb0a
    End If
End Sub

Sub Form_Deactivate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Me.method_vt30()  ' @0xb2c；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00ac = 1  ' @0xb3a
    Me.prop_05 = (0)  ' @0xb42
    Me.prop_06 = (0)  ' @0xb4e
    Call seg4_Proc15()  ' @0xb5a
    DoEvents  ' @0xb62
    var_seg14_00b0.prop_02 = -1  ' @0xb66
End Sub

Sub Form_Paint()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (var_seg14_0034((0)).prop_09) Then  ' @0xb7c
        Call seg5_Proc2(Me, var_seg14_008c((0)), 0)  ' @0xb90
        Call seg5_Proc2(Me, var_seg14_0034((0)), 0)  ' @0xbb2
        Call seg5_Proc2(Me, var_seg14_008c(1), 0)  ' @0xbd4
        Call seg5_Proc2(Me, var_seg14_0034(1), 0)  ' @0xbf6
    End If
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    global_00ac = 0  ' @0xc24
    Call seg4_Proc23()  ' @0xc2c
    Set var_seg14_00b8 = Nothing  ' @0xc34
End Sub

Sub Timer1_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((ctl_4((0)).prop_09 = (0))) Then  ' @0xc46
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        var_seg14_00b0.prop_02 = (0)  ' @0xc6e
        var_seg14_00bc.method_4()  ' @0xc7c
        var_seg14_0082.prop_00 = ""  ' @0xc9a
        var_seg14_00c2((0)).method_4()  ' @0xcb0
        var_seg14_0082.method_4()  ' @0xcd4
        var_seg14_00c6 = var_seg14_0034((0)).prop_0c  ' @0xcf2
        Select Case UCase$(Mid$(var_seg14_00c6, 1, 1))  ' @0xd08；DUP_SELECT Select Case 頭（第二十二輪 D）
        GoTo Label_0d66  ' 保留標籤：branch_semantics_unverified；@0xd1e；Select dispatch 雙目標分支
        Select Case UCase$(Mid$(var_seg14_00c6, 1, 1))
        Case "A"
            local_00c8 = 1  ' @0xd36
        Case "B"
            local_00c8 = 2  ' @0xd56
        End Select
        Label_0d66:  ' 保留標籤（結構化證據不足）
        var_seg14_00ca = MhGetVolumeName(local_00c8)  ' @0xd66；間接呼叫 id2 模板命中 desc=0xbf0
        If (((Len(var_seg14_00ca) = (0)) And (MhECode() <> 0))) Then  ' @0xd7c；間接呼叫 id2 模板命中 desc=0x8a8
            var_seg14_0082.prop_00 = "< unknown >"  ' @0xda4
            var_seg14_0082.method_4()  ' @0xdc4
        Else
            var_seg14_00cc = LTrim$(var_seg14_00ca)  ' @0xde8
            If (Len(var_seg14_00cc)) Then  ' @0xdf4
                var_seg14_0082.prop_00 = var_seg14_00ca  ' @0xe02
                var_seg14_0082.method_4()  ' @0xe12
            Else
                var_seg14_0082.prop_00 = " [ none ] "  ' @0xe36
                var_seg14_0082.method_4()  ' @0xe56
            End If
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

