VERSION 2.00
Begin Form Linkform
   BackColor       =   &H00C0C0C0&
   Caption         =   "Table Link Specifications"
   ClientHeight    =   4965
   ClientLeft      =   3285
   ClientTop       =   1830
   ClientWidth     =   5535
   Height          =   4965
   HelpContextID   =   801
   Left            =   3285
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   1830
   Width           =   5535
   Begin CommandButton Okbutton
      Caption         =   "&Cancel"
      Height          =   525
      Index           =   1
      Left            =   4260
      TabIndex        =   11
      Top             =   1830
      Width           =   855
   End
   Begin ListBox Fieldlist2
      Height          =   1980
      Left            =   2340
      TabIndex        =   4
      Top             =   2910
      Width           =   1635
   End
   Begin ListBox Tablelist2
      Height          =   1200
      Left            =   2340
      TabIndex        =   3
      Top             =   1140
      Width           =   1635
   End
   Begin ListBox Tablelist1
      Height          =   1200
      Left            =   420
      TabIndex        =   2
      Top             =   1140
      Width           =   1635
   End
   Begin CommandButton Okbutton
      Caption         =   "&OK"
      Height          =   525
      Index           =   0
      Left            =   4260
      TabIndex        =   1
      Top             =   1140
      Width           =   855
   End
   Begin ListBox Fieldlist1
      Height          =   1980
      Left            =   420
      TabIndex        =   0
      Top             =   2910
      Width           =   1635
   End
   Begin Label Label7
      BackColor       =   &H00000080&
      BackStyle       =   0
      Caption         =   "Label7"
      ForeColor       =   &H00000080&
      Height          =   435
      Left            =   420
      TabIndex        =   12
      Top             =   90
      Width           =   4635
   End
   Begin Label Label6
      BackStyle       =   0
      Caption         =   "Field (must be indexed field)"
      Height          =   405
      Left            =   2340
      TabIndex        =   10
      Top             =   2460
      Width           =   1635
   End
   Begin Label Label5
      BackStyle       =   0
      Caption         =   "Table"
      Height          =   255
      Left            =   2340
      TabIndex        =   9
      Top             =   900
      Width           =   1215
   End
   Begin Label Label4
      BackStyle       =   0
      Caption         =   "Field"
      Height          =   285
      Left            =   420
      TabIndex        =   8
      Top             =   2520
      Width           =   1335
   End
   Begin Label Label3
      BackStyle       =   0
      Caption         =   "Table"
      Height          =   255
      Left            =   420
      TabIndex        =   7
      Top             =   930
      Width           =   1095
   End
   Begin Label Label2
      BackStyle       =   0
      Caption         =   "Linked TO:"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   -1
      Height          =   285
      Left            =   2340
      TabIndex        =   6
      Top             =   600
      Width           =   1815
   End
   Begin Label Label1
      BackStyle       =   0
      Caption         =   "Linked FROM:"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   -1
      Height          =   285
      Left            =   420
      TabIndex        =   5
      Top             =   600
      Width           =   1695
   End
   Begin Menu mnufile
      Caption         =   "&File"
      Begin Menu mnuAppend
         Caption         =   "&Save Link (Append)"
      End
      Begin Menu mnuDelete
         Caption         =   "&Delete"
      End
      Begin Menu dash1
         Caption         =   "-"
      End
      Begin Menu mnuExit
         Caption         =   "&Close"
      End
   End
   Begin Menu mnuHelp
      Caption         =   "&Help"
      Begin Menu mnuOnlineHelp
         Caption         =   "Online &Help"
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Linkform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Linkform] [event-tail] ff23 000000000000000000000000f1350000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Linkform] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Linkform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Okbutton] [event-tail] ff11 d1360000000000000000000000000000000000000000 (raw, not a design property)
' [Fieldlist2] [event-tail] ff0  (raw, not a design property)
' [Tablelist2] [event-tail] ff12 413700000000000000000000000000000000000000000000 (raw, not a design property)
' [Tablelist1] [event-tail] ff12 093700000000000000000000000000000000000000000000 (raw, not a design property)
' [Okbutton] [event-tail] ff11 d1360000000000000000000000000000000000000000 (raw, not a design property)
' [Fieldlist1] [event-tail] ff0  (raw, not a design property)
' [Label7] [event-tail] ff0  (raw, not a design property)
' [Label6] [event-tail] ff0  (raw, not a design property)
' [Label5] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [mnufile] [event-tail] ff0  (raw, not a design property)
' [mnufile] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuAppend] [event-tail] ff1 2936 (raw, not a design property)
' [mnuDelete] [event-tail] ff1 6136 (raw, not a design property)
' [dash1] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuExit] [event-tail] ff1 9936 (raw, not a design property)
' [mnuHelp] [event-tail] ff0  (raw, not a design property)
' [mnuHelp] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuOnlineHelp] [event-tail] ff0  (raw, not a design property)

Sub Linkform_Proc0()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_001c.prop_06  ' @0x2
    var_seg17_0001.prop_07  ' partial @0x12；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留至程序尾未消費，降 partial（第十一輪 D）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x170  ' @0x30
    var_seg17_002a = "To add a link to the permanent link table, choose Save Link (Append) from the File menu."  ' @0x36
    For var_seg17_002e = (0) To (global_001c.prop_06.prop_00 - 1)  ' @0xa0
        local_0032 = global_001c.prop_06(local_002e)  ' @0xc2
        If ((Left$(local_0032, 4) <> "MSys")) Then  ' @0xd6
            var_seg17_0038.method_2(global_001c.prop_06(local_002e))  ' @0xfe；method_2 推定 AddItem（Tier B 名稱）
            var_seg17_003e.method_2(global_001c.prop_06(local_002e))  ' @0x130；method_2 推定 AddItem（Tier B 名稱）
        End If
    Next var_seg17_002e  ' @0x166
    If ((Err <> 0)) Then  ' @0x178
        Beep  ' @0x184
    End If
End Sub

Sub mnuAppend_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg17_0038.prop_13 = (-1))) = False Then GoTo @0x1e6  ' 保留標籤：target_mid_stmt；@0x19a
    MsgBox "Please select a FROM Table.", 0, -1  ' @0x1b0
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1dc
    GoTo Label_02c6  ' 保留標籤：branch_semantics_unverified；@0x1e2
    If ((var_seg17_003e.prop_13 = (-1))) = False Then GoTo @0x230  ' 保留標籤：unreachable_part
    MsgBox "Please select a TO Table.", 0, -1  ' @0x1fc
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x226
    GoTo Label_02c6  ' 保留標籤：branch_semantics_unverified；@0x22c
    If ((var_seg17_0044.prop_13 = (-1))) = False Then GoTo @0x27c  ' 保留標籤：unreachable_part
    MsgBox "Please select a FROM Field.", 0, -1  ' @0x246
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x272
    GoTo Label_02c6  ' 保留標籤：branch_semantics_unverified；@0x278
    If ((var_seg17_004a.prop_13 = (-1))) = False Then GoTo Label_02c6  ' 保留標籤：unreachable_part
    MsgBox "Please select a TO field.", 0, -1  ' @0x292
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2bc
    Label_02c6:  ' 保留標籤（結構化證據不足）
    global_004e = (((((((("[" & var_seg17_0038) & "].[") & var_seg17_0044) & "]=[") & var_seg17_003e) & "].[") & var_seg17_004a) & "]")  ' @0x2c6
    local_0050 = FreeFile()  ' @0x32e
    Err = 0  ' @0x338
    local_0058 = global_0056.prop_02  ' @0x33e
    If ((Right$(local_0058, 1) <> "\")) Then  ' @0x34c
        local_0058 = (local_0058 & "\")  ' @0x370
    End If
    Open (local_0058 & "Links.txt") For mode_8 As #local_0050  ' @0x38c
    print_file.Print var_seg17_004e  ' @0x3b4
    Close  ' @0x3ca
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub mnuDelete_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    MsgBox "Please use a Text Editor (such as the Windows Notepad) to change the LINK.TXT file.  The file is in the application's directory.  ", 0, -1  ' @0x3d8
End Sub

Sub mnuExit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_005e.method_vt30()  ' @0x474；vtable offset 0x30 method，名稱未定
End Sub

Sub Okbutton_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0060 = 0)) Then  ' @0x484
        If ((var_seg17_0038.prop_13 = (-1))) = False Then GoTo @0x4de  ' 保留標籤：target_mid_stmt；@0x492
        MsgBox "Please select a FROM Table.", 0, -1  ' @0x4a8
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x4d4
        GoTo Label_05be  ' 保留標籤：branch_semantics_unverified；@0x4da
        If ((var_seg17_003e.prop_13 = (-1))) = False Then GoTo @0x528  ' 保留標籤：unreachable_part
        MsgBox "Please select a TO Table.", 0, -1  ' @0x4f4
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x51e
        GoTo Label_05be  ' 保留標籤：branch_semantics_unverified；@0x524
        If ((var_seg17_0044.prop_13 = (-1))) = False Then GoTo @0x574  ' 保留標籤：unreachable_part
        MsgBox "Please select a FROM Field.", 0, -1  ' @0x53e
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x56a
        GoTo Label_05be  ' 保留標籤：branch_semantics_unverified；@0x570
        If ((var_seg17_004a.prop_13 = (-1))) = False Then GoTo Label_05be  ' 保留標籤：unreachable_part
        MsgBox "Please select a TO field.", 0, -1  ' @0x58a
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x5b4
        Label_05be:  ' 保留標籤（結構化證據不足）
        global_004e = (((((((("[" & var_seg17_0038) & "].[") & var_seg17_0044) & "]=[") & var_seg17_003e) & "].[") & var_seg17_004a) & "]")  ' @0x5be
        global_0064.prop_01.method_2(var_seg17_004e)  ' @0x626；method_2 推定 AddItem（Tier B 名稱）
        local_0066 = Timer()  ' @0x652
        local_006a = global_0064.prop_01.prop_12  ' @0x65c
        If ((local_006a = (0))) = False Then GoTo @0x6a0  ' 保留標籤：target_mid_stmt；@0x66e
        global_0064 = "No links"  ' @0x67e
        GoTo Label_070a  ' 保留標籤：branch_semantics_unverified；@0x69c
        If ((local_006a = 1)) = False Then GoTo @0x6d0  ' 保留標籤：unreachable_part
        global_0064 = "1 link"  ' @0x6b0
        GoTo Label_070a  ' 保留標籤：branch_semantics_unverified；@0x6cc
        If ((local_006a > 1)) = False Then GoTo Label_070a  ' 保留標籤：unreachable_part
        global_0064 = (local_006a & " links")  ' @0x6e0
    End If
    Label_070a:  ' 保留標籤（結構化證據不足）
    global_005e.method_vt30()  ' @0x70a；vtable offset 0x30 method，名稱未定
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Tablelist1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg17_0044.method_12()  ' @0x71a；method_12 推定 Clear（Tier B 名稱）
    global_001c.prop_06  ' @0x738
    var_seg17_0001.prop_07  ' partial @0x748；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    For var_seg17_0076 = (0) To (local_0074.prop_00 - 1)  ' @0x75e
        var_seg17_0044.method_2(var_seg17_0074(local_0076).prop_04)  ' @0x77c；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg17_0076  ' @0x7ae
    var_seg17_0001.prop_07  ' @0x7ba
End Sub

Sub Tablelist2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg17_004a.method_12()  ' @0x7ca；method_12 推定 Clear（Tier B 名稱）
    global_001c.prop_06  ' @0x7e8
    var_seg17_0001.prop_07  ' partial @0x7f8；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    For var_seg17_0082 = (0) To (local_0080.prop_00 - 1)  ' @0x80e
        var_seg17_004a.method_2(var_seg17_0080(local_0082).prop_04)  ' @0x82c；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg17_0082  ' @0x85e
    var_seg17_0001.prop_07  ' @0x86a
End Sub

