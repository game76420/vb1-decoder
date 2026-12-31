VERSION 2.00
Begin Form frmForm
   BorderStyle     =   3
   Caption         =   "File Form"
   ClientHeight    =   3480
   ClientLeft      =   1470
   ClientTop       =   3090
   ClientWidth     =   8730
   ClipControls    =   0   'False
   ControlBox      =   0   'False
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "System"
   FontSize        =   9.75
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   3480
   Left            =   1470
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   3090
   Width           =   8730
   Begin Frame Frame1
      Caption         =   "Document Description"
      Height          =   1965
      Left            =   6000
      TabIndex        =   10
      Top             =   1290
      Visible         =   0   'False
      Width           =   2565
      Begin TextBox TextDescript
         BorderStyle     =   0
         Height          =   1575
         Left            =   90
         MultiLine       =   -1   'True
         TabIndex        =   11
         Top             =   300
         Visible         =   0   'False
         Width           =   2415
      End
   End
   Begin CommandButton cmdOk
      Caption         =   "OK"
      Default         =   -1   'True
      Height          =   375
      Left            =   6420
      TabIndex        =   8
      Top             =   210
      Width           =   1755
   End
   Begin TextBox txtFileName
      Height          =   285
      Left            =   160
      TabIndex        =   1
      Text            =   "*.txt"
      Top             =   405
      Width           =   2385
   End
   Begin CommandButton cmdCancel
      Cancel          =   -1   'True
      Caption         =   "Cancel"
      Height          =   375
      Left            =   6420
      TabIndex        =   9
      Top             =   660
      Width           =   1755
   End
   Begin FileListBox filFiles
      Height          =   1785
      Left            =   165
      Pattern         =   "*.txt"
      TabIndex        =   2
      Top             =   765
      Width           =   2385
   End
   Begin DirListBox dirDirs
      Height          =   2505
      Left            =   2865
      TabIndex        =   5
      Top             =   735
      Width           =   3000
   End
   Begin DriveListBox drvDrives
      Height          =   315
      Left            =   165
      TabIndex        =   7
      Top             =   2940
      Width           =   2400
   End
   Begin Label lblFileName
      AutoSize        =   -1   'True
      Caption         =   "File &Name:"
      Height          =   195
      Left            =   160
      TabIndex        =   0
      Top             =   165
      Width           =   2385
   End
   Begin Label lblDirectories
      AutoSize        =   -1   'True
      Caption         =   "&Directories:"
      Height          =   195
      Left            =   2860
      TabIndex        =   3
      Top             =   180
      Width           =   2385
   End
   Begin Label lblCurrentDir
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      Height          =   225
      Left            =   2860
      TabIndex        =   4
      Top             =   450
      Width           =   2385
   End
   Begin Label lblDrives
      AutoSize        =   -1   'True
      Caption         =   "Dri&ves:"
      Height          =   195
      Left            =   150
      TabIndex        =   6
      Top             =   2700
      Width           =   2385
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [frmForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [frmForm] [event-tail] ff23 000000000000000000000000e930000059310000b130000000000000000000000000000000000000000000000000 (raw, not a design property)
' [frmForm] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [TextDescript] [event-tail] ff0  (raw, not a design property)
' [cmdOk] [event-tail] ff11 f12e0000000000000000000000000000000000000000 (raw, not a design property)
' [txtFileName] [event-tail] ff0  (raw, not a design property)
' [cmdCancel] [event-tail] ff11 b92e0000000000000000000000000000000000000000 (raw, not a design property)
' [filFiles] [event-tail] ff14 d12f0930000000000000000000000000000000000000000041307930 (raw, not a design property)
' [dirDirs] [event-tail] ff12 292f612f0000000000000000000000000000000000000000 (raw, not a design property)
' [drvDrives] [event-tail] ff8 992f0000000000000000000000000000 (raw, not a design property)
' [lblFileName] [event-tail] ff0  (raw, not a design property)
' [lblDirectories] [event-tail] ff0  (raw, not a design property)
' [lblCurrentDir] [event-tail] ff0  (raw, not a design property)
' [lblDrives] [event-tail] ff0  (raw, not a design property)

Sub cmdCancel_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0020.prop_04 = ""  ' @0x2
    global_0020.method_vt30()  ' @0x1c；vtable offset 0x30 method，名稱未定
End Sub

Sub cmdOk_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg9_0028 = LTrim$(RTrim$(var_seg9_0024.prop_0b))  ' @0x2c
    If (((Len(var_seg9_0028) < 1) Or (InStr(var_seg9_0028, "*") > (0)))) Then  ' @0x40
        If ((var_seg9_002c.prop_0c <> var_seg9_002c.prop_0f(var_seg9_002c.prop_0e))) Then  ' @0x70
            var_seg9_002c.prop_0c = var_seg9_002c.prop_0f(var_seg9_002c.prop_0e)  ' @0x92
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xae
        End If
        If (((Len(var_seg9_0028) = 5) And (Left$(var_seg9_0028, 1) = "*"))) Then  ' @0xb8
            var_seg9_0032.prop_0d = var_seg9_0028  ' @0xe8
            global_0036 = Right$(var_seg9_0028, 4)  ' @0xf8
        End If
    Else
        If ((UCase$(Right$(var_seg9_0028, 4)) <> var_seg9_0036)) Then  ' @0x116
            If ((InStr(var_seg9_0028, ".") = (0))) Then  ' @0x12e
                var_seg9_0028 = (var_seg9_0028 & var_seg9_0036)
            End If
        End If
        If (((Len(var_seg9_0028) < 5) Or (Len(var_seg9_0028) > 12))) Then  ' @0x160
            GoTo Label_end  ' 空 Then 本體（原 GoTo join）
        Else
            var_seg9_0024.prop_0b = var_seg9_0028  ' @0x190
            If ((Right$(var_seg9_0032.prop_0c, 1) <> "\")) Then  ' @0x1a0
                var_seg9_0038 = ((var_seg9_0032.prop_0c + "\") + Left$(var_seg9_0024.prop_0b, (Len(var_seg9_0024.prop_0b) - 4)))  ' @0x1c2
            Else
                var_seg9_0038 = (var_seg9_0032.prop_0c + Left$(var_seg9_0024.prop_0b, (Len(var_seg9_0024.prop_0b) - 4)))  ' @0x20c
            End If
            If ((global_003a = 6)) Then  ' @0x246
                global_0042 = var_seg9_003e.prop_0b
            End If
            Select Case global_0020.prop_00  ' @0x262；DUP_SELECT Select Case 頭（第二十二輪 D）
            GoTo Label_02be  ' 保留標籤：branch_semantics_unverified；@0x270；Select dispatch 雙目標分支
            Select Case global_0020.prop_00
            Case "Open"
            Case "Save As"
                GoTo Label_02be  ' 保留標籤：branch_semantics_unverified；@0x2ae
            End Select
            Label_02be:  ' 保留標籤（結構化證據不足）
            global_0020.method_vt30()  ' @0x2be；vtable offset 0x30 method，名稱未定
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub dirDirs_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg9_001a <> "")) Then  ' @0x2ce
        var_seg9_002c.prop_0c = var_seg9_001a
    End If
    var_seg9_0032.prop_0c = var_seg9_002c.prop_0c  ' @0x2f2
    If ((Len(var_seg9_002c.prop_0c) > 25)) Then  ' @0x304
        var_seg9_0044 = var_seg9_002c.prop_0c  ' @0x320
        local_0046 = (0)  ' @0x330
        local_004a = 1  ' @0x33a
        Do While ((local_004a <> (0)))  ' @0x344
            local_0046 = (local_004a + 1)  ' @0x354
            local_004a = InStr(local_0046, var_seg9_0044, "\")  ' @0x364
        Loop  ' @0x384
        var_seg9_004e = Mid$(var_seg9_0044, 1, InStr(var_seg9_0044, "\"))  ' @0x38a
        var_seg9_0050 = "... "  ' @0x3b0
        var_seg9_0052 = Mid$(var_seg9_0044, (local_0046 - 1))  ' @0x3c4
        var_seg9_0054 = ((var_seg9_004e & var_seg9_0050) & var_seg9_0052)  ' @0x3dc
        var_seg9_0058.prop_00 = var_seg9_0054  ' @0x3f2
    Else
        var_seg9_0058.prop_00 = var_seg9_002c.prop_0c  ' @0x408
    End If
    ChDir var_seg9_002c.prop_0c  ' @0x41e
End Sub

Sub dirDirs_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
End Sub

Sub drvDrives_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x43c
    var_seg9_002c.prop_0c = var_seg9_005e.prop_0c  ' @0x442
    If (Err) Then  ' @0x454
        MsgBox Error$, 0, -1  ' @0x45c
        var_seg9_005e.prop_0c = var_seg9_002c.prop_0c  ' @0x466
    Else
        ChDrive var_seg9_005e.prop_0c  ' @0x47e
    End If
End Sub

Sub filFiles_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg9_0024.prop_0b = var_seg9_0032.prop_0e  ' @0x49a
    If ((global_003a = 7)) Then  ' @0x4ac
        If ((LCase$(Right$(var_seg9_0024.prop_0b, 4)) = ".lbl")) Then  ' @0x4ba
            local_0062 = FreeFile()  ' @0x4e2
            Open var_seg9_0024.prop_0b For mode_1 As #local_0062  ' @0x4ea
            Input #local_0062, global_0042  ' @0x4fe
            global_0042 = Mid$(?, ?, (var_seg9_0042 - Len(var_seg9_0042)))  ' partial @0x510
            var_seg9_0066.prop_0a = (-1)  ' @0x530
            var_seg9_003e.prop_09 = (-1)  ' @0x540
            var_seg9_003e.prop_0b = var_seg9_0042  ' @0x550
            var_seg9_003e.method_4()  ' @0x560
            Close #local_0062  ' @0x57e
        End If
    End If
End Sub

Sub filFiles_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg9_0024.prop_0b = var_seg9_0032.prop_0e  ' @0x598
    Call cmdOk_Click()  ' @0x5aa
End Sub

Sub filFiles_PathChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 12）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_003a = 6)) Then  ' @0x5ba
        var_seg9_0024.prop_0b = var_seg9_006a  ' @0x5c8
    ElseIf ((global_003a <> 8)) Then  ' @0x5de
        var_seg9_0024.prop_0b = ("*" & var_seg9_0036)  ' @0x5ec
    End If
End Sub

Sub filFiles_PatternChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 13）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_003a = 6)) Then  ' @0x618
        var_seg9_0024.prop_0b = var_seg9_006a  ' @0x626
    ElseIf ((global_003a <> 8)) Then  ' @0x63c
        var_seg9_0024.prop_0b = ("*" & var_seg9_0036)  ' @0x64a
    End If
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_0020.prop_00 = "Open")) Then  ' @0x676
        var_seg9_0024.prop_0b = ("*" & var_seg9_0036)  ' @0x696
    End If
    If ((global_003a = 6)) Then  ' @0x6b6
        global_0020.prop_04 = var_seg9_006a  ' @0x6c4
        var_seg9_0032.prop_0d = "*.LBL"  ' @0x6d8
    Else
        var_seg9_0032.prop_0d = ("*" & var_seg9_0036)  ' @0x6f8
    End If
    var_seg9_0032.method_4()  ' @0x718
    global_0020.prop_04 = (0)  ' @0x736
    global_0020.prop_04 = Len(global_0020.prop_04.prop_0b)  ' @0x748
    If (((var_seg9_0036 = ".LBL") And (global_003a = 6))) Then  ' @0x768
        var_seg9_0066.prop_0a = (-1)  ' @0x78c
        var_seg9_003e.prop_09 = (-1)  ' @0x79c
        var_seg9_003e.prop_0b = var_seg9_0042  ' @0x7ac
        var_seg9_003e.method_4()  ' @0x7bc
    End If
    If (((var_seg9_0036 = ".LBL") And (global_003a = 7))) Then  ' @0x7de
        var_seg9_0066.prop_0a = (-1)  ' @0x802
    End If
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0020.prop_05 = ((global_006e.prop_02 - global_0020.prop_07) / 2)  ' @0x81e
    global_0020.prop_06 = ((global_006e.prop_03 - global_0020.prop_08) / 1.5#)  ' @0x842
    var_seg9_0038 = ""  ' @0x870
    If ((global_003a = 1)) = False Then GoTo @0x8c4  ' 保留標籤：target_mid_stmt；@0x880
    global_0020.prop_00 = "Open ViaBase File"  ' @0x88e
    Call frmForm_Proc12(global_0070)  ' @0x8b4
    GoTo Label_0b1e  ' 保留標籤：branch_semantics_unverified；@0x8c0
    If ((global_003a = 2)) = False Then GoTo @0x912  ' 保留標籤：unreachable_part
    global_0020.prop_00 = "Save ViaBase File As ASCII"  ' @0x8d2
    Call frmForm_Proc12(global_0070)  ' @0x902
    GoTo Label_0b1e  ' 保留標籤：branch_semantics_unverified；@0x90e
    If ((global_003a = 3)) = False Then GoTo @0x95e  ' 保留標籤：unreachable_part
    global_0020.prop_00 = "Comma-delimited ASCII File To Import?"  ' @0x920
    GoTo Label_0b1e  ' 保留標籤：branch_semantics_unverified；@0x95a
    If ((global_003a = 4)) = False Then GoTo @0x9b4  ' 保留標籤：unreachable_part
    global_0020.prop_00 = "ViaBase File Name To Save File To?"  ' @0x96c
    Call frmForm_Proc12(global_0070)  ' @0x9a4
    GoTo Label_0b1e  ' 保留標籤：branch_semantics_unverified；@0x9b0
    If ((global_003a = 5)) = False Then GoTo @0x9ee  ' 保留標籤：unreachable_part
    global_0020.prop_00 = "Import Picture File"  ' @0x9c2
    GoTo Label_0b1e  ' 保留標籤：branch_semantics_unverified；@0x9ea
    If ((global_003a = 6)) = False Then GoTo @0xa34  ' 保留標籤：unreachable_part
    global_0020.prop_00 = "Save A Label Design"  ' @0x9fc
    Call frmForm_Proc12(global_0072)  ' @0xa24
    GoTo Label_0b1e  ' 保留標籤：branch_semantics_unverified；@0xa30
    If ((global_003a = 7)) = False Then GoTo @0xa7a  ' 保留標籤：unreachable_part
    global_0020.prop_00 = "Load A Label Design"  ' @0xa42
    Call frmForm_Proc12(global_0072)  ' @0xa6a
    GoTo Label_0b1e  ' 保留標籤：branch_semantics_unverified；@0xa76
    If ((global_003a = 8)) = False Then GoTo @0xacc  ' 保留標籤：unreachable_part
    global_0020.prop_00 = "Use A Database File For Labels"  ' @0xa88
    Call frmForm_Proc12(global_0072)  ' @0xabc
    GoTo Label_0b1e  ' 保留標籤：branch_semantics_unverified；@0xac8
    If ((global_003a = 9)) = False Then GoTo Label_0b1e  ' 保留標籤：unreachable_part
    global_0020.prop_00 = "Use A Database File For Labels"  ' @0xada
    Call frmForm_Proc12(global_0072)  ' @0xb0e
    Label_0b1e:  ' 保留標籤（結構化證據不足）
    var_seg9_0058.prop_00 = var_seg9_002c.prop_0c  ' @0xb1e
    global_006e.prop_08 = (0)  ' @0xb30
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
End Sub

Sub frmForm_Proc12(ByVal arg1 As String)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；型別 tag/存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If ((var_seg9_0076 <> "")) Then  ' @0xb4e
        Do
            local_0078 = InStr((local_0078 + 1), var_seg9_0076, "\")  ' @0xb68
            If ((local_0078 > 0)) Then  ' @0xb8e
                local_007a = local_0078
            End If
        Loop While ((local_0078 > 0))  ' @0xba4；Loop While 尾條件 kind48 真跳回頭
        If ((local_007a > 0)) Then  ' @0xbb2
            var_seg9_002c.prop_0c = Left$(var_seg9_0076, (local_007a - 1))  ' @0xbc0
            var_seg9_005e.prop_0c = var_seg9_002c.prop_0c  ' @0xbdc
        Else
            var_seg9_002c.prop_0c = global_007e.prop_02  ' @0xbf4
            var_seg9_005e.prop_0c = var_seg9_002c.prop_0c  ' @0xc06
        End If
    Else
        var_seg9_002c.prop_0c = global_007e.prop_02  ' @0xc22
        var_seg9_005e.prop_0c = var_seg9_002c.prop_0c  ' @0xc34
    End If
End Sub

