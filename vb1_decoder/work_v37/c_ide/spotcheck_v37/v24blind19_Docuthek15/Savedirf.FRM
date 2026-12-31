VERSION 2.00
Begin Form Savedirform
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   1
   Caption         =   "Document Directory"
   ClientHeight    =   4695
   ClientLeft      =   3945
   ClientTop       =   2790
   ClientWidth     =   2715
   Height          =   4695
   HelpContextID   =   801
   Left            =   3945
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2790
   Width           =   2715
   Begin ComboBox Formatlist
      Height          =   300
      Left            =   240
      Style           =   2
      TabIndex        =   8
      Text            =   ""
      Top             =   840
      Width           =   1275
   End
   Begin CommandButton OKbutton
      Caption         =   "&OK"
      Height          =   435
      Left            =   240
      TabIndex        =   6
      Top             =   4050
      Width           =   1155
   End
   Begin DirListBox Dir1
      Height          =   1830
      Left            =   240
      TabIndex        =   1
      Top             =   1440
      Width           =   2235
   End
   Begin DriveListBox Drive1
      Height          =   315
      Left            =   240
      TabIndex        =   0
      Top             =   3600
      Width           =   2235
   End
   Begin Label Directorybox
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      Height          =   255
      Left            =   240
      TabIndex        =   7
      Top             =   270
      Width           =   2235
   End
   Begin Label Label3
      BackStyle       =   0
      Caption         =   "Drive"
      Height          =   255
      Index           =   2
      Left            =   240
      TabIndex        =   5
      Top             =   3360
      Width           =   1815
   End
   Begin Label Label3
      BackStyle       =   0
      Caption         =   "Directory"
      Height          =   255
      Index           =   1
      Left            =   240
      TabIndex        =   4
      Top             =   1200
      Width           =   1815
   End
   Begin Label Label3
      BackStyle       =   0
      Caption         =   "Directory:"
      Height          =   255
      Index           =   0
      Left            =   240
      TabIndex        =   2
      Top             =   60
      Width           =   915
   End
   Begin Label Label1
      BackStyle       =   0
      Caption         =   "Graphics Format"
      Height          =   225
      Left            =   240
      TabIndex        =   3
      Top             =   600
      Width           =   1455
   End
   Begin Menu mnuHelp
      Caption         =   "&Help"
      Begin Menu mnuOnlineHelp
         Caption         =   "Online &Help"
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Savedirform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Savedirform] [event-tail] ff23 000000000000000000000000d93f000000000000a13f000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Savedirform] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Savedirform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Formatlist] [event-tail] ff0  (raw, not a design property)
' [OKbutton] [event-tail] ff11 81400000000000000000000000000000000000000000 (raw, not a design property)
' [Dir1] [event-tail] ff12 f93e00000000000000000000000000000000000000000000 (raw, not a design property)
' [Drive1] [event-tail] ff8 313f0000000000000000000000000000 (raw, not a design property)
' [Directorybox] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [mnuHelp] [event-tail] ff0  (raw, not a design property)
' [mnuHelp] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuOnlineHelp] [event-tail] ff1 1140 (raw, not a design property)

Sub Savedirform_Proc0(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x390  ' @0x2
    If ((local_001a = 0)) = False Then GoTo @0x372  ' 保留標籤：target_mid_stmt；@0x8
    If ((var_seg13_001e = "")) = False Then GoTo Label_0066  ' 保留標籤：external_entry_into_body；@0x16
    MsgBox "Please specify the directory.", 0, -1  ' @0x2e
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x5c
    Label_0066:  ' 保留標籤（結構化證據不足）
    local_0028 = var_seg13_0024  ' @0x66
    If ((Right$(var_seg13_001e, 1) <> "\")) Then  ' @0x70
        local_0030 = ((((var_seg13_001e & "\") & LTrim$(local_002c)) & ".") & local_0028)  ' @0x94
    Else
        local_0030 = (((var_seg13_001e & LTrim$(local_002c)) & ".") & local_0028)  ' @0xd4
    End If
    On Error GoTo @0xfffe  ' @0x104
    local_0034 = Dir$(local_0030)  ' @0x10a
    If ((Err = 0)) = False Then GoTo Label_0214  ' 保留標籤：external_entry_into_body；@0x11a
    On Error GoTo @0x390  ' @0x126
    If (((local_0028 = "tif") Or (local_0028 = "dcx"))) Then  ' @0x12c
        If ((MsgBox("File will be appended as a NEW PAGE.  OK to proceed?", 33, -1) = 2)) Then  ' @0x15c
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1ae
        End If
    ElseIf ((MsgBox("File already exists.  OK to overwrite.", 33, -1) = 2)) Then  ' @0x1be
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x202
    End If
    Label_0214:  ' 保留標籤（結構化證據不足）
    Err = 0  ' @0x214
    global_003a.prop_03 = (0)  ' @0x21a
    local_003c = (("COMPRESS = ON" & Chr$(13)) & "TIFF_COMPRESS = GROUP4")  ' @0x22c
    local_003c = ((local_003c + Chr$(13)) + "APPEND = ON")  ' @0x274
    global_003a.prop_03 = (0)  ' @0x2a0
    global_003a.prop_03 = (0)  ' @0x2b2
    global_003a.prop_03 = (global_003a.prop_03.prop_18 - 1)  ' @0x2c4
    global_003a.prop_03 = (global_003a.prop_03.prop_19 - 1)  ' @0x2e4
    global_003a.prop_03 = local_003c  ' @0x304
    global_003a.prop_03 = local_0030  ' @0x316
    If ((global_003a.prop_03.prop_39 = (0))) Then  ' @0x328
        global_0042.method_vt30()  ' @0x340；vtable offset 0x30 method，名稱未定
    Else
        MsgBox global_003a.prop_03.prop_3a, 0, -1  ' @0x34e
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x364
    End If
    GoTo Label_038c  ' 保留標籤：branch_semantics_unverified；@0x36e
    If ((local_001a = 1)) = False Then GoTo Label_038c  ' 保留標籤：unreachable_part
    global_0042.method_vt30()  ' @0x380；vtable offset 0x30 method，名稱未定
    Label_038c:  ' 保留標籤（結構化證據不足）
    Err = 0  ' @0x38c
    If ((Err <> 0)) Then  ' @0x398
        MsgBox Error$(Err), 0, -1  ' @0x3a4
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Dir1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg13_001e = var_seg13_0046.prop_0c  ' @0x3c6
    If ((Right$(var_seg13_001e, 1) <> "\")) Then  ' @0x3d4
        var_seg13_001e = (var_seg13_001e & "\")  ' @0x3f8
    End If
    global_004a = var_seg13_001e  ' @0x414
End Sub

Sub Drive1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x426
    var_seg13_0046.prop_0c = var_seg13_004e  ' @0x42c
End Sub

Sub Savedirform_Proc3(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If (((local_0052 = 46) Or (local_0052 = 44))) Then  ' @0x442
        local_0052 = 0  ' @0x45e
    End If
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0054 = ""  ' @0x472
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x48c
    For var_seg13_0058 = (0) To 12  ' @0x492
        var_seg13_0024.method_2(var_seg13_005c(local_0058))  ' @0x4a8；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg13_0058  ' @0x4d8
    var_seg13_0024.prop_14 = (0)  ' @0x4e4
    var_seg13_001e = var_seg13_0046  ' @0x4f2
    var_seg13_0068 = global_0064.prop_06  ' @0x4fc
    var_seg13_0074 = ((global_0064.prop_05 - var_seg13_006e) - 15)  ' @0x50a
End Sub

Sub mnuOnlineHelp_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{f1}", 0  ' @0x52e
End Sub

Sub Savedirform_Proc7()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    If ((LTrim$(local_0078) <> "")) Then  ' @0x54a
        local_007e = seg4_Proc2(local_0078, 1)  ' @0x56a；間接呼叫 id2 模板命中 desc=0x598
        If ((local_007e <> "error")) Then  ' @0x58a
            local_0078 = local_007e  ' @0x5a6
        Else
            Beep  ' @0x5b6
        End If
    End If
End Sub

Sub OKbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x5ca
    If ((var_seg13_004a = "")) Then  ' @0x5d0
        var_seg13_001e = var_seg13_0046.prop_0c  ' @0x5e8
        If ((Right$(var_seg13_001e, 1) <> "\")) Then  ' @0x5f6
            var_seg13_001e = (var_seg13_001e & "\")  ' @0x61a
        End If
        global_004a = var_seg13_001e  ' @0x636
    End If
    global_0082 = var_seg13_0024  ' @0x644
    If (((UCase$(var_seg13_0082) = "TIF") Or (UCase$(var_seg13_0082) = "DCX"))) Then  ' @0x64e
        ctl_8(1).prop_09 = -1  ' @0x68e
    Else
        ctl_8(1).prop_09 = (0)  ' @0x6ac
    End If
    global_0064 = UCase$(Left$(var_seg13_004a, (Len(var_seg13_004a) - 1)))  ' @0x6c8
    global_0064 = (("File Name (" & UCase$(var_seg13_0082)) & ")")  ' @0x6f6
    global_0086.method_vt30()  ' @0x732；vtable offset 0x30 method，名稱未定
End Sub

