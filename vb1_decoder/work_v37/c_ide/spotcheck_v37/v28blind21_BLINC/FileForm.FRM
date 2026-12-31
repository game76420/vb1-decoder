VERSION 2.00
Begin Form FileForm
   BorderStyle     =   3
   Caption         =   "File Form"
   ControlBox      =   0   'False
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "System"
   FontSize        =   9.75
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   3645
   Left            =   1935
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1665
   Width           =   5700
   Begin DriveListBox DRV_Drives
      Height          =   315
      Left            =   2895
      TabIndex        =   7
      Top             =   3135
      Width           =   2475
   End
   Begin CommandButton BTN_Cancel
      Cancel          =   -1   'True
      Caption         =   "Cancel"
      Height          =   420
      Left            =   1575
      TabIndex        =   9
      Top             =   3120
      Width           =   1125
   End
   Begin CommandButton BTN_Ok
      Caption         =   "OK"
      Default         =   -1   'True
      Height          =   420
      Left            =   240
      TabIndex        =   8
      Top             =   3120
      Width           =   1125
   End
   Begin DirListBox DIR_Dirs
      Height          =   1880
      Left            =   2910
      TabIndex        =   5
      Top             =   880
      Width           =   2460
   End
   Begin FileListBox FIL_Files
      Height          =   1785
      Left            =   345
      Pattern         =   "*.CRD"
      TabIndex        =   2
      Top             =   885
      Width           =   2460
   End
   Begin TextBox TXT_TextBox
      Height          =   320
      Left            =   195
      TabIndex        =   1
      Text            =   "*.crd"
      Top             =   400
      Width           =   2610
   End
   Begin Label LAB_Drives
      Caption         =   "Dri&ves:"
      Height          =   255
      Left            =   2835
      TabIndex        =   6
      Top             =   2850
      Width           =   765
   End
   Begin Label LAB_CurrentDir
      Caption         =   "---"
      Height          =   225
      Left            =   2895
      TabIndex        =   4
      Top             =   480
      Width           =   2445
   End
   Begin Label LAB_Directories
      Caption         =   "&Directories:"
      Height          =   240
      Left            =   2820
      TabIndex        =   3
      Top             =   150
      Width           =   1200
   End
   Begin Label LAB_FileName
      Caption         =   "File &Name:"
      Height          =   240
      Left            =   120
      TabIndex        =   0
      Top             =   120
      Width           =   1200
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [FileForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [FileForm] [event-tail] ff23 000000000000000000000000e1340000193500000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [FileForm] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [DRV_Drives] [event-tail] ff8 c9330000000000000000000000000000 (raw, not a design property)
' [BTN_Cancel] [event-tail] ff8 e9320000000000000000000000000000 (raw, not a design property)
' [BTN_Ok] [event-tail] ff8 21330000000000000000000000000000 (raw, not a design property)
' [DIR_Dirs] [event-tail] ff12 593391330000000000000000000000000000000000000000 (raw, not a design property)
' [FIL_Files] [event-tail] ff14 0134393400000000000000000000000000000000000000007134a934 (raw, not a design property)
' [TXT_TextBox] [event-tail] ff12 f93500000000000000000000000000000000000000000000 (raw, not a design property)
' [LAB_Drives] [event-tail] ff0  (raw, not a design property)
' [LAB_CurrentDir] [event-tail] ff0  (raw, not a design property)
' [LAB_Directories] [event-tail] ff0  (raw, not a design property)
' [LAB_FileName] [event-tail] ff0  (raw, not a design property)

Sub BTN_Cancel_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0022.method_19()  ' @0x2
    global_0028.method_16()  ' @0x20；method_16 推定 Hide（Tier B 名稱）
    global_002a = -1  ' @0x3e
End Sub

Sub BTN_Ok_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (global_001e) = False Then GoTo @0x5c  ' 保留標籤：target_mid_stmt；@0x4e
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x58；Case Range 0 To 1；Select dispatch 雙目標分支
    Select Case global_001e
    Case 0 To 1
        var_seg17_001e = 0  ' @0x6a
        var_seg17_002c = local_0022.prop_0b  ' @0x72
        If (FileForm_Proc12(global_002c)) Then  ' @0x82；間接呼叫 id2 模板命中 desc=0x3588
            Call FileForm_Proc11()  ' @0x94
            global_0028.method_16()  ' @0x9c；method_16 推定 Hide（Tier B 名稱）
        End If
    Case Else
        Select Case global_0028.method_16()
        Case 2
            var_seg17_001e = 0  ' @0xce
            local_0030.prop_0c = local_0030.prop_0f(local_0030.prop_0e)  ' @0xd6
        End Select
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub DIR_Dirs_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0036.prop_0c = local_0030.prop_0c  ' @0x102
    local_003c.prop_00 = local_0030.prop_0c  ' @0x114
    ChDir local_0030.prop_0c  ' @0x126
End Sub

Sub DIR_Dirs_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg17_001e = 2  ' @0x13c
End Sub

Sub DRV_Drives_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0030.prop_0c = local_0042.prop_0c  ' @0x14c
    ChDrive local_0042.prop_0c  ' @0x15e
End Sub

Sub FIL_Files_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0022.prop_0b = local_0036.prop_0e  ' @0x176
End Sub

Sub FIL_Files_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0022.prop_0b = local_0036.prop_0e  ' @0x190
    Call BTN_Ok_Click()  ' @0x1a2
End Sub

Sub FIL_Files_PathChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 12）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0022.prop_0b = local_0036.prop_0d  ' @0x1b2
    Call FileForm_Proc11()  ' @0x1c4
End Sub

Sub FIL_Files_PatternChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 13）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0022.prop_0b = local_0036.prop_0d  ' @0x1d4
    Call FileForm_Proc11()  ' @0x1e6
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_003c.prop_00 = local_0030.prop_0c  ' @0x1f6
    var_seg17_001e = 0  ' @0x208
    local_0030.prop_07 = local_0036.prop_07  ' @0x210
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_0046 = -1  ' @0x22a
    global_0028.method_16()  ' @0x232；method_16 推定 Hide（Tier B 名稱）
    global_002a = -1  ' @0x250
End Sub

Sub FileForm_Proc11()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_0022.prop_19 = 0  ' @0x260
    local_0022.prop_1a = Len(local_0022.prop_0b)  ' @0x26e
    local_0022.method_19()  ' @0x286
End Sub

Function FileForm_Proc12(ByVal arg1 As String) As Integer  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0x2ac
    var_seg17_004e = CurDir$()  ' @0x2b4
    var_seg17_004a = LCase$(local_004a)  ' @0x2bc
    If ((Mid$(local_004a, 2, 1) = ":")) Then  ' @0x2c8
        ChDrive local_004a  ' @0x2e8
        local_0030.prop_0c = CurDir$()  ' @0x2f2
        If (Err) = False Then GoTo @0x352  ' 保留標籤：target_mid_stmt；@0x300
        MsgBox Error$(Err), 0, "Disk Error"  ' @0x308
        ChDrive global_004e  ' @0x328
        local_0030.prop_0c = CurDir$()  ' @0x332
        local_0048 = 0  ' @0x340
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x348
        GoTo Label_0376  ' 保留標籤：user_goto_or_exit_unknown；@0x34e
        var_seg17_004a = Right$(local_004a, (Len(local_004a) - 2))
    End If
    Label_0376:  ' 保留標籤（結構化證據不足）
    ChDir local_004a  ' @0x376
    If (Err) Then  ' @0x380
        While (InStr(local_004a, "\"))  ' @0x388
            var_seg17_0050 = (global_0050 & Left$(local_004a, InStr(local_004a, "\")))  ' @0x3a2
            var_seg17_004a = Right$(local_004a, (Len(local_004a) - InStr(local_004a, "\")))  ' @0x3ca
        Wend  ' @0x3f6
        If ((global_0050 <> "")) Then  ' @0x3fc
            If ((Len(global_0050) > 1)) Then  ' @0x412
                var_seg17_0050 = Left$(global_0050, (Len(global_0050) - 1))
            End If
            Err = 0  ' @0x440
            ChDir global_0050  ' @0x446
            If (Err) Then  ' @0x450
                MsgBox (("Invalid path: '" & global_0050) & "'"), 0, "Cardfile"  ' @0x458
                local_0048 = 0  ' @0x49c
            ElseIf (FileForm_Proc13(local_004a)) Then  ' @0x4aa；間接呼叫 id2 模板命中 desc=0x35c0
                local_0048 = -1  ' @0x4bc
            Else
                If (((InStr(local_004a, "*") = 0) And (InStr(local_004a, "?") = 0))) Then  ' @0x4ca
                    ChDrive global_004e  ' @0x50a
                    ChDir global_004e  ' @0x514
                Else
                    local_0030.prop_0c = CurDir$()  ' @0x524
                End If
                local_0048 = 0  ' @0x536
            End If
        Else
            local_0048 = FileForm_Proc13(local_004a)  ' @0x54c；間接呼叫 id2 模板命中 desc=0x35c0
        End If
    Else
        local_0030.prop_0c = local_004a  ' @0x568
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function FileForm_Proc13(ByVal arg1 As String) As Integer  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0x584
    If ((local_0054 <> "")) Then  ' @0x58c
        Err = 0  ' @0x5a2
        ChDir local_0054  ' @0x5a8
        If (Err) Then  ' @0x5b2
            If ((InStr(local_0054, ".") = 0)) Then  ' @0x5ba
                var_seg17_0054 = (local_0054 & ".crd")
            End If
            If ((Len(local_0054) > 12)) Then  ' @0x5f2
                MsgBox (("Filename too long: '" & local_0054) & "'"), 0, -1  ' @0x608
                local_0052 = 0  ' @0x644
            ElseIf ((InStr(local_0054, "*") Or InStr(local_0054, "?"))) Then  ' @0x652
                local_0036.prop_0d = local_0054  ' @0x682
                local_0052 = 0  ' @0x692
            ElseIf ((local_0054 <> "..")) Then  ' @0x6a0
                If ((Dir$(local_0054) = "")) Then  ' @0x6ba
                    If (((global_0028.prop_00 = "File Open") Or (global_0028.prop_00 = "File Merge"))) Then  ' @0x6d4
                        MsgBox ("No such file: " & local_0054), 0, "Cardfile"  ' @0x71c
                        local_0052 = 0  ' @0x756
                    Else
                        local_0022.prop_0b = local_0054  ' @0x768
                        local_0052 = -1  ' @0x77a
                    End If
                ElseIf ((global_0028.prop_00 = "File Save As")) Then  ' @0x792
                    local_0056 = MsgBox((("Replace existing " & local_0054) & "?"), ((4 + 32) + 256), "Cardfile")  ' @0x7bc
                    If ((local_0056 = global_0058)) Then  ' @0x814
                        Kill local_0054  ' @0x826
                        local_0022.prop_0b = local_0054  ' @0x830
                        local_0052 = -1  ' @0x842
                    Else
                        local_0052 = 0  ' @0x854
                    End If
                Else
                    local_0022.prop_0b = local_0054  ' @0x86c
                    local_0052 = -1  ' @0x87e
                End If
            End If
        Else
            local_0052 = 0  ' @0x8a4
        End If
    Else
        local_0052 = 0  ' @0x8b6
    End If
End Function

Sub TXT_TextBox_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg17_001e = 1  ' @0x8ca
End Sub

