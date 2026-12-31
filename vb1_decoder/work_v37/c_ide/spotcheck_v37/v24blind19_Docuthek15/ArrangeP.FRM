VERSION 2.00
Begin Form ArrangePages
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   3
   Caption         =   "Renumber/Delete Pages"
   ClientHeight    =   6375
   ClientLeft      =   2385
   ClientTop       =   2385
   ClientWidth     =   6870
   Height          =   6375
   HelpContextID   =   901
   Left            =   2385
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2385
   Width           =   6870
   Begin CommandButton OKButton
      Caption         =   "&OK"
      Height          =   555
      Left            =   5340
      TabIndex        =   8
      Top             =   960
      Width           =   915
   End
   Begin CommandButton Updownbutton
      Caption         =   "Re&fresh"
      Height          =   555
      Index           =   3
      Left            =   4320
      TabIndex        =   7
      Top             =   2940
      Width           =   900
   End
   Begin CommandButton Updownbutton
      Caption         =   "&Remove"
      Height          =   555
      Index           =   2
      Left            =   4320
      TabIndex        =   6
      Top             =   2280
      Width           =   900
   End
   Begin CommandButton Updownbutton
      Caption         =   "&Down"
      Height          =   555
      Index           =   1
      Left            =   4320
      TabIndex        =   5
      Top             =   1620
      Width           =   900
   End
   Begin CommandButton Updownbutton
      Caption         =   "&Up"
      Height          =   555
      Index           =   0
      Left            =   4320
      TabIndex        =   4
      Top             =   960
      Width           =   900
   End
   Begin TextBox Utility
      Height          =   375
      Left            =   8100
      TabIndex        =   3
      Text            =   "Text1"
      Top             =   5100
      Width           =   375
   End
   Begin ImageMan ImageMan1
      AppendImage     =   0   ' [inferred VBX prop name]
      AutoDraw        =   0   ' [inferred VBX prop name]
      AutoScale       =   0   ' [inferred VBX prop name]
      BackColor       =   &H00FFFFFF&   ' [inferred VBX prop name]
      Compression     =   0   ' [inferred VBX prop name]
      DitherMethod    =   1   ' [inferred VBX prop name]
      Ext             =   0   ' [inferred VBX prop name]
      Height          =   1875
      Left            =   8640
      Overwrite       =   0   ' [inferred VBX prop name]
      Quality         =   0   ' [inferred VBX prop name]
      ScaleHeight     =   0   ' [inferred VBX prop name]
      ScaleLeft       =   0   ' [inferred VBX prop name]
      ScaleTop        =   0   ' [inferred VBX prop name]
      ScaleWidth      =   0   ' [inferred VBX prop name]
      Scrollbars      =   0   ' [inferred VBX prop name]
      Select          =   0   ' [inferred VBX prop name]
      TabIndex        =   1   ' [inferred VBX prop name]
      Top             =   2940
      Width           =   3075
   End
   Begin Grid Pagegrid
      BackColor       =   &H00FFFFFF&   ' [inferred VBX prop name]
      Height          =   5115
      Left            =   420
      TabIndex        =   0   ' [inferred VBX prop name]
      Top             =   960
      Width           =   3600
   End
   Begin Label Label1
      BackStyle       =   0
      Caption         =   "Label1"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   795
      Left            =   420
      TabIndex        =   2
      Top             =   120
      Width           =   6315
   End
   Begin Menu mnuHelp
      Caption         =   "Help"
      Begin Menu mnuOnlineHelp
         Caption         =   "Online &Help"
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [ArrangePages] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [ArrangePages] [event-tail] ff23 000000000000000000000000a9430000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [ArrangePages] [no-picture] Icon sentinel len=-1 (not set at design time)
' [ArrangePages] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [OKButton] [event-tail] ff11 19440000000000000000000000000000000000000000 (raw, not a design property)
' [Updownbutton] [event-tail] ff11 89440000000000000000000000000000000000000000 (raw, not a design property)
' [Updownbutton] [event-tail] ff11 89440000000000000000000000000000000000000000 (raw, not a design property)
' [Updownbutton] [event-tail] ff11 89440000000000000000000000000000000000000000 (raw, not a design property)
' [Updownbutton] [event-tail] ff11 89440000000000000000000000000000000000000000 (raw, not a design property)
' [Utility] [event-tail] ff0  (raw, not a design property)
' [ImageMan1] [VBX class ImageMan: requires the original .VBX; class name inferred from stream]
' [ImageMan1] [event-tail] ff0  (raw, not a design property)
' [ImageMan1] [unresolved] prop_23 (Picture) = 0 (picture-like name, integer value preserved)
' [Pagegrid] [VBX class Grid: requires the original .VBX; class name inferred from stream]
' [Pagegrid] [event-tail] ff14 51440000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [mnuHelp] [event-tail] ff0  (raw, not a design property)
' [mnuHelp] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuOnlineHelp] [event-tail] ff1 e143 (raw, not a design property)

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_001e = 360  ' @0x2
    var_seg16_002e = ((global_0024.prop_02 - var_seg16_0028) / 2)  ' @0xe
    local_0032 = "Select the page that you want to move or delete.  To move the the page, press the Up or Down button.  To remove a page, press the Remove button.  To re-start choose Refresh.  Press OK to confirm and execute. "  ' @0x2a
    var_seg16_0038.prop_00 = local_0032  ' @0x10c
    local_0040 = global_003e.prop_03.prop_43  ' @0x11a
    var_seg16_0046.prop_1f = 1080  ' @0x12c
    var_seg16_0046.prop_1f = 1080  ' @0x142
    var_seg16_0046.prop_1b = (0)  ' @0x158
    var_seg16_0046.prop_1c = (0)  ' @0x166
    var_seg16_0046 = "Sequence"  ' @0x174
    var_seg16_0046.prop_1c = 1  ' @0x18e
    var_seg16_0046 = "Page"  ' @0x19c
    For var_seg16_004a = 1 To local_0040  ' @0x1b2
        var_seg16_0046.method_2(((local_004a & Chr$(9)) & local_004a))  ' @0x1c6；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg16_004a  ' @0x1fc
    var_seg16_0046.method_3(1)  ' @0x208；method_3 推定 RemoveItem（Tier B 名稱）
    var_seg16_0046.prop_1b = 1  ' @0x228
    var_seg16_0046.prop_1c = 1  ' @0x236
End Sub

Sub mnuOnlineHelp_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{F1}", 0  ' @0x24c
End Sub

Sub OKButton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x268
    global_0024.prop_08 = 11  ' @0x26e
    local_004e = (("COMPRESS = ON" & Chr$(13)) & "TIFF_COMPRESS = GROUP4")  ' @0x27e
    local_004e = ((local_004e + Chr$(13)) + "APPEND = ON")  ' @0x2c6
    var_seg16_0046.prop_1c = 1  ' @0x2f2
    var_seg16_0054.prop_17 = global_003e.prop_03.prop_17  ' @0x300
    local_005c = ((global_005a.prop_02 & "\tempimg.") & Right$(var_seg16_0054.prop_17, 3))  ' @0x316
    Kill local_005c  ' @0x350
    For var_seg16_0060 = 1 To (var_seg16_0046.prop_17 - 1)  ' @0x35a
        var_seg16_0046.prop_1b = local_0060  ' @0x378
        var_seg16_0054.prop_44 = (var_seg16_0046 - 1)  ' @0x386
        var_seg16_0054.method_4()  ' @0x39a
        var_seg16_0054.prop_29 = (0)  ' @0x3b8
        var_seg16_0054.prop_2a = (0)  ' @0x3c6
        var_seg16_0054.prop_2b = (global_003e.prop_03.prop_18 - 1)  ' @0x3d4
        var_seg16_0054.prop_2c = (global_003e.prop_03.prop_19 - 1)  ' @0x3f0
        var_seg16_0054.prop_3b = local_004e  ' @0x40c
        var_seg16_0054.prop_36 = local_005c  ' @0x41a
    Next var_seg16_0060  ' @0x428
    If ((var_seg16_001a = 1)) Then  ' @0x434
        local_0064 = ((global_005a.prop_02 & "\saveimg.") & Right$(var_seg16_0054.prop_17, 3))  ' @0x442
        FileCopy var_seg16_0054.prop_17, local_0064  ' @0x47c
    End If
    FileCopy local_005c, var_seg16_0054.prop_17  ' @0x494
    global_0024.prop_08 = (0)  ' @0x4a8
    var_seg16_001a = 0  ' @0x4b6
    global_006a.method_vt30()  ' @0x4be；vtable offset 0x30 method，名稱未定
End Sub

Sub Pagegrid_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_006c = Timer()  ' @0x4ce
    var_seg16_0046.prop_25 = 1  ' @0x4d8
    var_seg16_0046.prop_26 = 1  ' @0x4e6
    var_seg16_0046.prop_23 = var_seg16_0046.prop_1b  ' @0x4f4
    var_seg16_0046.prop_24 = var_seg16_0046.prop_1b  ' @0x506
    var_seg16_0072.method_19()  ' @0x518
End Sub

Sub Updownbutton_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x932  ' @0x53e
    If ((local_0076 = 0)) = False Then GoTo @0x5ec  ' 保留標籤：target_mid_stmt；@0x544
    If ((var_seg16_0046.prop_1b > 1)) Then  ' @0x552
        var_seg16_0046.prop_1c = 1  ' @0x566
        local_0078 = var_seg16_0046  ' @0x574
        var_seg16_0046.prop_1b = (var_seg16_0046.prop_1b - 1)  ' @0x57e
        local_007c = var_seg16_0046  ' @0x596
        var_seg16_0046 = local_0078  ' @0x5a0
        var_seg16_0046.prop_1b = (var_seg16_0046.prop_1b + 1)  ' @0x5aa
        var_seg16_0046 = local_007c  ' @0x5c2
        var_seg16_0046.prop_1b = (var_seg16_0046.prop_1b - 1)  ' @0x5cc
    End If
    GoTo Label_08f2  ' 保留標籤：branch_semantics_unverified；@0x5e8
    If ((local_0076 = 1)) = False Then GoTo @0x6b0  ' 保留標籤：unreachable_part
    If (((var_seg16_0046.prop_1b < (var_seg16_0046.prop_17 - 1)) And (var_seg16_0046.prop_17 > 2))) Then  ' @0x5fa
        var_seg16_0046.prop_1c = 1  ' @0x62a
        local_007c = var_seg16_0046  ' @0x638
        var_seg16_0046.prop_1b = (var_seg16_0046.prop_1b + 1)  ' @0x642
        local_0078 = var_seg16_0046  ' @0x65a
        var_seg16_0046 = local_007c  ' @0x664
        var_seg16_0046.prop_1b = (var_seg16_0046.prop_1b - 1)  ' @0x66e
        var_seg16_0046 = local_0078  ' @0x686
        var_seg16_0046.prop_1b = (var_seg16_0046.prop_1b + 1)  ' @0x690
    End If
    GoTo Label_08f2  ' 保留標籤：branch_semantics_unverified；@0x6ac
    If ((local_0076 = 2)) = False Then GoTo @0x826  ' 保留標籤：unreachable_part
    If ((var_seg16_0046.prop_17 > 2)) Then  ' @0x6be
        If ((var_seg16_0046.prop_1b = (var_seg16_0046.prop_17 - 1))) Then  ' @0x6d2
            local_0080 = (var_seg16_0046.prop_1b - 1)  ' @0x6f0
        Else
            local_0080 = var_seg16_0046.prop_1b  ' @0x70a
        End If
        var_seg16_0046.method_3(var_seg16_0046.prop_1b)  ' @0x71c；method_3 推定 RemoveItem（Tier B 名稱）
        var_seg16_001a = 1  ' @0x744
        local_0084 = Timer()  ' @0x74c
        var_seg16_0046.prop_1c = (0)  ' @0x756
        For var_seg16_0088 = 1 To (var_seg16_0046.prop_17 - 1)  ' @0x764
            var_seg16_0046.prop_1b = local_0088  ' @0x782
            var_seg16_0046 = local_0088  ' @0x790
        Next var_seg16_0088  ' @0x79a
        var_seg16_0046.prop_1c = (0)  ' @0x7a6
        var_seg16_0046.prop_1b = local_0080  ' @0x7b4
    Else
        MsgBox "Last page cannot be removed.  Use File Manager to delete file.", 0, -1  ' @0x7c8
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x818
    End If
    GoTo Label_08f2  ' 保留標籤：branch_semantics_unverified；@0x822
    If ((local_0076 = 3)) = False Then GoTo Label_08f2  ' 保留標籤：unreachable_part
    var_seg16_001a = 0  ' @0x834
    local_008c = global_003e.prop_03.prop_43  ' @0x83c
    var_seg16_0046.prop_17 = 2  ' @0x84e
    For var_seg16_0088 = 1 To local_008c  ' @0x85c
        var_seg16_0046.method_2(((local_0088 & Chr$(9)) & local_0088))  ' @0x870；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg16_0088  ' @0x8a6
    var_seg16_0046.method_3(1)  ' @0x8b2；method_3 推定 RemoveItem（Tier B 名稱）
    var_seg16_0046.prop_1b = 1  ' @0x8d2
    var_seg16_0046.prop_1c = 1  ' @0x8e0
    Label_08f2:  ' 保留標籤（結構化證據不足）
    var_seg16_0046.prop_23 = var_seg16_0046.prop_1b  ' @0x8f2
    var_seg16_0046.prop_24 = var_seg16_0046.prop_1b  ' @0x904
    var_seg16_0046.prop_25 = 1  ' @0x916
    var_seg16_0046.prop_26 = 1  ' @0x924
    If ((Err <> 0)) Then  ' @0x93a
        MsgBox Error$(Err), 0, -1  ' @0x946
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

