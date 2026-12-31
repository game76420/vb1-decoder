VERSION 2.00
Begin Form FileInfo
   Caption         =   "FileInfo"
   Height          =   4020
   Left            =   1095
   LinkMode        =   1
   LinkTopic       =   "Form2"
   ScaleMode       =   1
   Top             =   1485
   Width           =   7365
   Begin DriveListBox DriveDropDown
      Height          =   315
      Left            =   4080
      TabIndex        =   0
      Top             =   3360
      Width           =   3015
   End
   Begin DirListBox DirsBox
      Height          =   2295
      Left            =   4080
      TabIndex        =   1
      Top             =   960
      Width           =   3015
   End
   Begin FileListBox FileListBox
      Height          =   2760
      Left            =   480
      Pattern         =   "*.DBF;*.DAT"
      TabIndex        =   2
      Top             =   960
      Width           =   3255
   End
   Begin CommandButton DlgButton
      Caption         =   "&Cancel"
      Height          =   375
      Index           =   1
      Left            =   5760
      TabIndex        =   6
      Top             =   240
      Width           =   1335
   End
   Begin CommandButton DlgButton
      Caption         =   "&OK"
      Default         =   -1   'True
      Height          =   375
      Index           =   0
      Left            =   4200
      TabIndex        =   5
      Top             =   240
      Width           =   1335
   End
   Begin TextBox TextBox
      Height          =   375
      Left            =   480
      TabIndex        =   3
      Text            =   "Text1"
      Top             =   240
      Width           =   3255
   End
   Begin Label PathSpec
      Caption         =   "Label1"
      Height          =   255
      Left            =   480
      TabIndex        =   4
      Top             =   720
      Width           =   1815
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [FileInfo] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [FileInfo] [event-tail] ff23 000000000000000000000000c9180000000000000000000091180000000000000000000000000000000000000000 (raw, not a design property)
' [FileInfo] [no-picture] Icon sentinel len=-1 (not set at design time)
' [FileInfo] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [DriveDropDown] [event-tail] ff8 b1170000000000000000000000000000 (raw, not a design property)
' [DirsBox] [event-tail] ff12 091741170000000000000000000000000000000000000000 (raw, not a design property)
' [FileListBox] [event-tail] ff14 e9172118000000000000000000000000000000000000000059180000 (raw, not a design property)
' [DlgButton] [event-tail] ff8 79170000000000000000000000000000 (raw, not a design property)
' [DlgButton] [event-tail] ff8 79170000000000000000000000000000 (raw, not a design property)
' [TextBox] [event-tail] ff12 011900000000000000000000000000000000000000000000 (raw, not a design property)
' [PathSpec] [event-tail] ff0  (raw, not a design property)

Sub DirsBox_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0028.prop_00 = local_0022.prop_0c  ' @0x2
    local_002e.prop_0c = local_0022.prop_0c  ' @0x14
End Sub

Sub DirsBox_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg8_001a = global_001e  ' @0x2e
End Sub

Sub DlgButton_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0032 = 0)) Then  ' @0x40
        If (global_001a) = False Then GoTo @0x5c  ' 保留標籤：target_mid_stmt；@0x4e
        GoTo Label_02fa  ' 保留標籤：user_goto_or_exit_unknown；@0x58；Select dispatch 雙目標分支
        Select Case global_001a
        Case global_001c
            For local_0034 = 0 To local_002e.prop_14  ' @0x6a
                If ((local_002e.prop_16(local_0034) = local_0038.prop_0b)) Then  ' @0x82
                    local_002e.prop_0e = local_0038.prop_0b  ' @0xa2
                    local_003c = -1  ' @0xb4
                    Exit For ' kind3c 落點迴圈出口  ' @0xbe；Exit kind 0x3c（Exit For/Do 依目標推定）
                End If
            Next local_0034  ' @0xc8
            If ((local_003c <> -1)) Then  ' @0xd4
                local_0040 = InStr(local_0038.prop_0b, ":")  ' @0xe4
                local_0042 = InStr(local_0038.prop_0b, "\")  ' @0x102
                local_0044 = InStr(local_0038.prop_0b, "*")  ' @0x120
                local_0046 = InStr(local_0038.prop_0b, "?")  ' @0x13e
                If (local_0040) Then  ' @0x15c
                    local_004a.prop_0c = Mid$(local_0038.prop_0b, (local_0040 - 1), 2)  ' @0x166
                End If
                If (local_0042) Then  ' @0x190
                    global_004e = local_0038.prop_0b  ' @0x19a
                    Do Until ((InStr(global_004e, "\") = 0))  ' @0x1aa；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
                        local_0050 = InStr(global_004e, "\")  ' @0x1ca
                        Mid$(global_004e, local_0050, 1) = "/"  ' @0x1e6
                    Loop  ' @0x202
                    If ((local_0050 > 3)) Then  ' @0x208
                        global_0052 = Left$(local_0038.prop_0b, (local_0050 - 1))  ' @0x216
                    Else
                        global_0052 = local_0038.prop_0b  ' @0x238
                    End If
                    local_0022.prop_0c = global_0052  ' @0x24c
                End If
                If ((local_0044 Or local_0046)) Then  ' @0x260
                    global_0054 = local_0038.prop_0b  ' @0x270
                    local_002e.prop_0d = Right$(global_0054, (Len(global_0054) = local_0050))  ' @0x280
                Else
                    local_0038.prop_0b = local_002e.prop_0d  ' @0x2aa
                End If
            End If
        Case global_001e
            local_0022.prop_0c = local_0022.prop_0f(local_0022.prop_0e)  ' @0x2d6
        End Select
        Label_02fa:  ' 保留標籤（結構化證據不足）
        local_0038.prop_19 = 0  ' @0x2fa
        local_0038.prop_1a = Len(local_0038.prop_0b)  ' @0x308
        If (var_seg8_0058) Then  ' @0x320
        End If
    Else
        global_005c = ""  ' @0x34c
        global_005e = ""  ' @0x35c
        global_0062.method_16()  ' @0x36c；method_16 推定 Hide（Tier B 名稱）
    End If
End Sub

Sub DriveDropDown_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x396
    If (Err) Then  ' @0x39c
        MsgBox Error$, 0, -1  ' @0x3a4
        local_004a.prop_0c = local_0022.prop_0c  ' @0x3b2
    End If
End Sub

Sub FileListBox_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0038.prop_0b = local_002e.prop_0e  ' @0x3d0
End Sub

Sub FileListBox_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_005c = local_0022.prop_0c  ' @0x3ea
    If ((Right$(global_005c, 1) <> "\")) Then  ' @0x3fa
        global_005c = (global_005c & "\")
    End If
    global_005e = (global_005c + local_0038.prop_0b)  ' @0x42a
    local_002e.prop_0d = "*.DBF"  ' @0x442
    global_0062.method_16()  ' @0x45c；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub FileListBox_PathChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 12）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0022.prop_0c = local_002e.prop_0c  ' @0x482
    local_004a.prop_0c = local_002e.prop_0c  ' @0x494
End Sub

Sub Form_Click()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0062.prop_00 = global_006a  ' @0x4b6
    If ((global_005c <> "")) Then  ' @0x4c6
        If ((Right$(global_005c, 1) = "\")) Then  ' @0x4dc
            global_005c = Left$(global_005c, (Len(global_005c) - 1))  ' @0x4f8
        End If
        If ((global_005c <> local_002e.prop_0c)) Then  ' @0x51a
            local_002e.prop_0c = global_005c  ' @0x530
        End If
    End If
    If ((global_005e <> "")) Then  ' @0x548
        For local_006c = 0 To local_002e.prop_14  ' @0x55e
            If ((local_002e.prop_16(local_006c) = global_005e)) Then  ' @0x576
                local_0038.prop_0b = global_005e  ' @0x594
                Exit For ' kind3c 落點迴圈出口  ' @0x5a4；Exit kind 0x3c（Exit For/Do 依目標推定）
            End If
        Next local_006c  ' @0x5ae
    End If
    local_0028.prop_00 = local_0022.prop_0c  ' @0x5be
    If ((local_002e.prop_15 = (-1))) Then  ' @0x5d0
        local_0038.prop_0b = local_002e.prop_0d  ' @0x5e6
    End If
    local_0038.prop_19 = 0  ' @0x5fc
    local_0038.prop_1a = Len(local_0038.prop_0b)  ' @0x60a
End Sub

Sub TextBox_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg8_001a = global_001c  ' @0x62a
End Sub

