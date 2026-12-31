VERSION 2.00
Begin Form Saveform
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   1
   Caption         =   "Save As"
   ClientHeight    =   3555
   ClientLeft      =   1245
   ClientTop       =   2025
   ClientWidth     =   7470
   Height          =   3555
   HelpContextID   =   601
   Left            =   1245
   LinkTopic       =   "Form1"
   MDIChild        =   -1   'True
   ScaleMode       =   1
   Top             =   2025
   Width           =   7470
   Begin CommandButton Nextnumberbox
      Caption         =   "Next Serial Number"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   315
      Left            =   4620
      TabIndex        =   9
      Top             =   1200
      Width           =   2535
   End
   Begin CommandButton Confirmbutton
      Caption         =   "&Close"
      Height          =   495
      Index           =   1
      Left            =   5940
      TabIndex        =   8
      Top             =   2730
      Width           =   1215
   End
   Begin CommandButton Confirmbutton
      Caption         =   "&Save"
      Height          =   495
      Index           =   0
      Left            =   4620
      TabIndex        =   7
      Top             =   2730
      Width           =   1215
   End
   Begin ListBox Formatlist
      Height          =   2760
      Left            =   2700
      TabIndex        =   5
      Top             =   480
      Width           =   1395
   End
   Begin DirListBox Dir1
      Height          =   2832
      Left            =   180
      TabIndex        =   2
      Top             =   480
      Width           =   2232
   End
   Begin DriveListBox Drive1
      Height          =   288
      Left            =   180
      TabIndex        =   1
      Top             =   120
      Width           =   2232
   End
   Begin TextBox Filenamebox
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   420
      Left            =   4620
      MaxLength       =   8
      TabIndex        =   0
      Top             =   1860
      Width           =   2532
   End
   Begin Label directorybox
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      Height          =   315
      Left            =   4620
      TabIndex        =   10
      Top             =   420
      Width           =   2535
   End
   Begin Label Label3
      BackStyle       =   0
      Caption         =   "Current Directory: "
      Height          =   255
      Left            =   4620
      TabIndex        =   3
      Top             =   180
      Width           =   2475
   End
   Begin Label Label2
      BackStyle       =   0
      Caption         =   "File Name (max 8 characters)"
      Height          =   255
      Left            =   4620
      TabIndex        =   6
      Top             =   1590
      Width           =   2775
   End
   Begin Label Label1
      BackStyle       =   0
      Caption         =   "Graphics Format"
      Height          =   255
      Left            =   2700
      TabIndex        =   4
      Top             =   180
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
' [Saveform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Saveform] [event-tail] ff23 0000000000000000000000001142000000000000d941000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Saveform] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Saveform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Nextnumberbox] [event-tail] ff11 81420000000000000000000000000000000000000000 (raw, not a design property)
' [Confirmbutton] [event-tail] ff11 f9400000000000000000000000000000000000000000 (raw, not a design property)
' [Confirmbutton] [event-tail] ff11 f9400000000000000000000000000000000000000000 (raw, not a design property)
' [Formatlist] [event-tail] ff0  (raw, not a design property)
' [Dir1] [event-tail] ff12 314100000000000000000000000000000000000000000000 (raw, not a design property)
' [Drive1] [event-tail] ff8 69410000000000000000000000000000 (raw, not a design property)
' [Filenamebox] [event-tail] ff17 00000000000000000000a14100000000000000000000000000000000000000000000 (raw, not a design property)
' [directorybox] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [mnuHelp] [event-tail] ff0  (raw, not a design property)
' [mnuHelp] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuOnlineHelp] [event-tail] ff1 4942 (raw, not a design property)

Sub Confirmbutton_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x362  ' @0x2
    If ((local_001a = 0)) = False Then GoTo @0x344  ' 保留標籤：target_mid_stmt；@0x8
    global_001e.prop_03 = 2  ' @0x16
    If ((LTrim$(var_seg14_0022) = "")) = False Then GoTo Label_0098  ' 保留標籤：external_entry_into_body；@0x28
    MsgBox "Please enter file name.", 0, -1  ' @0x48
    var_seg14_0022.method_19()  ' @0x70
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x8e
    Label_0098:  ' 保留標籤（結構化證據不足）
    If ((var_seg14_0028 = "")) = False Then GoTo Label_00e8  ' 保留標籤：external_entry_into_body；@0x98
    MsgBox "Please specify the directory.", 0, -1  ' @0xb0
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xde
    Label_00e8:  ' 保留標籤（結構化證據不足）
    local_0032 = var_seg14_002e  ' @0xe8
    If ((Right$(var_seg14_0028, 1) <> "\")) Then  ' @0xf2
        local_0036 = ((((var_seg14_0028 & "\") & LTrim$(var_seg14_0022)) & ".") & local_0032)  ' @0x116
    Else
        local_0036 = (((var_seg14_0028 & LTrim$(var_seg14_0022)) & ".") & local_0032)  ' @0x156
    End If
    On Error GoTo @0xfffe  ' @0x186
    local_003a = Dir$(local_0036)  ' @0x18c
    If ((Err = 0)) = False Then GoTo Label_0242  ' 保留標籤：external_entry_into_body；@0x19c
    On Error GoTo @0x362  ' @0x1a8
    If (((local_0032 = "tif") Or (local_0032 = "dcx"))) = False Then GoTo Label_0242  ' 保留標籤：external_entry_into_body；@0x1ae
    If ((MsgBox("File will be appended as a NEW PAGE.  OK to proceed?", 33, -1) = 2)) = False Then GoTo Label_0242  ' 保留標籤：external_entry_into_body；@0x1de
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x230
    Label_0242:  ' 保留標籤（結構化證據不足）
    Err = 0  ' @0x242
    global_001e.prop_03 = (0)  ' @0x248
    global_001e.prop_03 = (0)  ' @0x25a
    global_001e.prop_03 = (global_001e.prop_03.prop_18 - 1)  ' @0x26c
    global_001e.prop_03 = (global_001e.prop_03.prop_19 - 1)  ' @0x28c
    global_001e.prop_03 = 5  ' @0x2ac
    global_001e.prop_03 = 1  ' @0x2be
    global_001e.prop_03 = local_0036  ' @0x2d0
    If ((global_001e.prop_03.prop_39 = (0))) Then  ' @0x2e2
        global_0040.method_22(1)  ' @0x2fa
    Else
        MsgBox global_001e.prop_03.prop_3a, 0, -1  ' @0x320
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x336
    End If
    GoTo Label_035e  ' 保留標籤：branch_semantics_unverified；@0x340
    If ((local_001a = 1)) = False Then GoTo Label_035e  ' 保留標籤：unreachable_part
    global_0040.method_vt30()  ' @0x352；vtable offset 0x30 method，名稱未定
    Label_035e:  ' 保留標籤（結構化證據不足）
    Err = 0  ' @0x35e
    If ((Err <> 0)) Then  ' @0x36a
        MsgBox Error$(Err), 0, -1  ' @0x376
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Dir1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg14_0028 = var_seg14_0044.prop_0c  ' @0x398
    If ((Right$(var_seg14_0028, 1) <> "\")) Then  ' @0x3a6
        var_seg14_0028 = (var_seg14_0028 & "\")  ' @0x3ca
    End If
End Sub

Sub Drive1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x3ee
    var_seg14_0044.prop_0c = var_seg14_004a  ' @0x3f4
End Sub

Sub Filenamebox_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_004e = 13)) = False Then GoTo @0x44a  ' 保留標籤：target_mid_stmt；@0x40a
    local_004e = 0  ' @0x41a
    var_seg14_0052((0)).method_19()  ' @0x422
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x446
    If (((local_004e = 46) Or (local_004e = 44))) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    local_004e = 0  ' @0x466
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0056 = ""  ' @0x47a
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    For var_seg14_005a = (0) To 12  ' @0x494
        var_seg14_002e.method_2(var_seg14_005e(local_005a))  ' @0x4aa；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg14_005a  ' @0x4da
    var_seg14_002e.prop_13 = (0)  ' @0x4e6
    var_seg14_0028 = var_seg14_0044  ' @0x4f4
End Sub

Sub mnuOnlineHelp_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{f1}", 0  ' @0x506
End Sub

Sub Nextnumberbox_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((LTrim$(var_seg14_0022) <> "")) Then  ' @0x522
        local_0066 = seg4_Proc2(var_seg14_0022, 1)  ' @0x542；間接呼叫 id2 模板命中 desc=0x598
        If ((local_0066 <> "error")) Then  ' @0x562
            var_seg14_0022 = local_0066  ' @0x57e
        Else
            Beep  ' @0x58e
        End If
    End If
End Sub

