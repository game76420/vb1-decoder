VERSION 2.00
Begin Form Filterform
   BorderStyle     =   1
   Caption         =   "SQL Filter"
   ClientHeight    =   4860
   ClientLeft      =   1365
   ClientTop       =   1755
   ClientWidth     =   6510
   Height          =   4860
   HelpContextID   =   701
   Left            =   1365
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   1755
   Width           =   6510
   Begin CommandButton Cancelbutton
      Caption         =   "&Close"
      Height          =   555
      Left            =   5280
      TabIndex        =   9
      Top             =   1620
      Width           =   975
   End
   Begin CommandButton OKButton
      Caption         =   "&OK"
      Height          =   555
      Left            =   5280
      TabIndex        =   8
      Top             =   960
      Width           =   975
   End
   Begin TextBox SQLtext
      Height          =   432
      Left            =   420
      TabIndex        =   3
      Top             =   4200
      Visible         =   0   'False
      Width           =   4632
   End
   Begin ListBox Fieldlist
      Height          =   2370
      Left            =   420
      TabIndex        =   2
      Top             =   960
      Width           =   2535
   End
   Begin TextBox Filterbox
      Height          =   312
      Left            =   420
      TabIndex        =   1
      Top             =   3900
      Width           =   4632
   End
   Begin ListBox Filterlist
      Height          =   2370
      Left            =   3060
      TabIndex        =   0
      Top             =   960
      Width           =   1995
   End
   Begin Label Label4
      Caption         =   "Filter Expression"
      Height          =   312
      Left            =   420
      TabIndex        =   6
      Top             =   3600
      Width           =   2412
   End
   Begin Label Label3
      BackStyle       =   0
      Caption         =   "Filter Operator"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   252
      Left            =   3060
      TabIndex        =   7
      Top             =   660
      Width           =   1872
   End
   Begin Label Label1
      BackStyle       =   0
      Caption         =   "Field"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   312
      Left            =   420
      TabIndex        =   5
      Top             =   660
      Width           =   1392
   End
   Begin Label Promptbox
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      Height          =   492
      Left            =   480
      TabIndex        =   4
      Top             =   120
      Width           =   5712
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Filterform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Filterform] [event-tail] ff23 000000000000000000000000f12c000000000000b92c000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Filterform] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Filterform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Cancelbutton] [event-tail] ff11 d92b0000000000000000000000000000000000000000 (raw, not a design property)
' [OKButton] [event-tail] ff11 292d0000000000000000000000000000000000000000 (raw, not a design property)
' [SQLtext] [event-tail] ff0  (raw, not a design property)
' [Fieldlist] [event-tail] ff12 112c00000000000000000000000000000000000000000000 (raw, not a design property)
' [Filterbox] [event-tail] ff17 00000000000000000000492c00000000000000000000000000000000000000000000 (raw, not a design property)
' [Filterlist] [event-tail] ff12 812c00000000000000000000000000000000000000000000 (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Promptbox] [event-tail] ff0  (raw, not a design property)

Sub Cancelbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg10_0032 = ""  ' @0x2
    var_seg10_0038 = ""  ' @0x14
    global_003e.method_vt30()  ' @0x26；vtable offset 0x30 method，名稱未定
End Sub

Sub Fieldlist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Left$(var_seg10_0042, 4) = "Dupl")) Then  ' @0x36
        MsgBox "Duplicate field names cannot be processed.  Exclude the duplicate field and rerun the SQL.", 0, -1  ' @0x5e
    Else
        var_seg10_0048 = ""  ' @0xd4
        var_seg10_004e.method_12()  ' @0xe6；method_12 推定 Clear（Tier B 名稱）
        var_seg10_004e.method_2("=   Is")  ' @0x104；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2(">   More than")  ' @0x136；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2(">= More than")  ' @0x16e；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2("<   Less than")  ' @0x1a6；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2("<= Less than")  ' @0x1de；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2("<> Is not")  ' @0x216；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2("LIKE")  ' @0x24a；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2("NOT LIKE")  ' @0x27a；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2("BETWEEN")  ' @0x2ae；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2("NOT BETWEEN")  ' @0x2e0；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2("IN")  ' @0x316；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2("NOT IN")  ' @0x344；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2("IS NULL")  ' @0x376；method_2 推定 AddItem（Tier B 名稱）
        var_seg10_004e.method_2("IS NOT NULL")  ' @0x3a8；method_2 推定 AddItem（Tier B 名稱）
    End If
End Sub

Sub Filterbox_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0052 = 13)) Then  ' @0x3e6
        local_0052 = 0  ' @0x3f6
        SendKeys "{tab}", 0  ' @0x3fe
    End If
End Sub

Sub Filterlist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x41e
    If ((var_seg10_004e = "(none)")) Then  ' @0x424
        var_seg10_0032 = ""  ' @0x442
        global_003e.method_vt30()  ' @0x454；vtable offset 0x30 method，名稱未定
    End If
    var_seg10_0038 = ""  ' @0x460
    var_seg10_0032.method_19()  ' @0x472
    If ((var_seg10_004e.prop_13 < 6)) = False Then GoTo @0x4ec  ' 保留標籤：target_mid_stmt；@0x490
    var_seg10_0048 = "Enter criterion.  No wildcards, no quotation marks."  ' @0x4a4
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x4e8
    If (((var_seg10_004e = "BETWEEN") Or (var_seg10_004e = "NOT BETWEEN"))) = False Then GoTo @0x5b4  ' 保留標籤：unreachable_part
    var_seg10_0048 = "Enter the FROM criterion and TO criterion, separated  by AND.  No wildcards. no quotation marks. Example: 101 and 200 "  ' @0x528
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x5b0
    If ((var_seg10_004e = "IN")) = False Then GoTo @0x660  ' 保留標籤：unreachable_part
    var_seg10_0048 = "Enter the values that you specifically want to INCLUDE.  No wildcards, no quotation marks.  Place a comma between the values."  ' @0x5ce
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x65c
    If ((var_seg10_004e = "NOT IN")) = False Then GoTo Label_0712  ' 保留標籤：unreachable_part
    var_seg10_0048 = "Enter the values that you specifically want to EXCLUDE.  No wildcards, no quotation marks.  Place a comma between the values."  ' @0x67e
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x70c
    Label_0712:  ' 保留標籤（結構化證據不足）
    var_seg10_0048 = "Enter criterion.  Wildcards are permitted.  No quotation marks, no astericks."  ' @0x712
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0054 = ""  ' @0x77c
    var_seg10_0042.method_12()  ' @0x78e；method_12 推定 Clear（Tier B 名稱）
    For var_seg10_0056 = (0) To (global_005c.prop_10.prop_00 - 1)  ' @0x7ac
        local_005e = var_seg10_0001.prop_04  ' @0x7ce
        local_0062 = InStr(local_005e, ".")  ' @0x7e2
        If ((local_0062 = (0))) Then  ' @0x7fa
            local_0066 = var_seg10_0001.prop_04  ' @0x80a
            If ((local_0066 = "")) Then  ' @0x81e
                local_0066 = "????"  ' @0x836
            End If
            var_seg10_0042.method_2(local_0066)  ' @0x850；method_2 推定 AddItem（Tier B 名稱）
            var_seg10_001a(local_0056) = var_seg10_0001.prop_03  ' @0x878
        Else
            var_seg10_0042.method_2(("Dupl " & local_005e))  ' @0x89c；method_2 推定 AddItem（Tier B 名稱）
        End If
    Next var_seg10_0056  ' @0x8da
    var_seg10_0032 = ""  ' @0x8e6
    var_seg10_0042.prop_13 = (-1)  ' @0x8f8
    var_seg10_004e.prop_13 = (-1)  ' @0x908
    var_seg10_0048 = ""  ' @0x918
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg10_0076 = ((global_006c.prop_02 - var_seg10_0070) / 2)  ' @0x932
    var_seg10_0082 = ((global_006c.prop_03 - var_seg10_007c) / 2)  ' @0x94e
End Sub

Sub OKButton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x972
    If ((var_seg10_0042.prop_13 = (-1))) Then  ' @0x978
        MsgBox "Select a field", 0, -1  ' @0x98e
    ElseIf ((var_seg10_004e.prop_13 = (-1))) Then  ' @0x9b8
        MsgBox "Select a filter operator", 0, -1  ' @0x9ce
    ElseIf ((var_seg10_0042 = "????")) Then  ' @0xa02
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    ElseIf ((var_seg10_0032 = "")) Then  ' @0xa28
        If (((var_seg10_004e <> "IS NULL") And (var_seg10_004e <> "IS NOT NULL"))) = False Then GoTo Label_0ad2  ' 保留標籤：target_outside_region；@0xa40
        MsgBox "Enter Filter  Expression", 0, -1  ' @0xa7c
        var_seg10_0032.method_19()  ' @0xaa6
    Else
        Label_0ad2:  ' 保留標籤（結構化證據不足）
        var_seg10_0038 = ((("[" & var_seg10_0042) & "] ") & seg5_Proc5(var_seg10_0032, var_seg10_004e, var_seg10_001a(var_seg10_0042.prop_13)))  ' @0xad2；間接呼叫 id2 模板命中 desc=0x808
        global_003e.method_16()  ' @0xb2a；method_16 推定 Hide（Tier B 名稱）
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

