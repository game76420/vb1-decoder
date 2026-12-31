VERSION 2.00
Begin Form Sequenceform
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   1
   Caption         =   "Re-sequence"
   ClientHeight    =   3525
   ClientLeft      =   4050
   ClientTop       =   2340
   ClientWidth     =   3120
   ControlBox      =   0   'False
   Height          =   3525
   Left            =   4050
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2340
   Width           =   3120
   Begin ListBox Seqlist
      Columns         =   3
      Height          =   2175
      Left            =   240
      TabIndex        =   1
      Top             =   1020
      Width           =   2595
   End
   Begin Label Label1
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   852
      Left            =   120
      TabIndex        =   0
      Top             =   120
      Width           =   2832
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Sequenceform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Sequenceform] [event-tail] ff23 0000000000000000000000000000000000000000f942000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Sequenceform] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Sequenceform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Seqlist] [event-tail] ff12 314300000000000000000000000000000000000000000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg15_001c.method_12()  ' @0x2；method_12 推定 Clear（Tier B 名稱）
    var_seg15_001c.method_2("(cancel)")  ' @0x20；method_2 推定 AddItem（Tier B 名稱）
    For var_seg15_0020 = 1 To (global_0026.prop_07.prop_17 - 1)  ' @0x54
        var_seg15_001c.method_2(local_0020)  ' @0x76；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg15_0020  ' @0x9e
    local_0028 = (((("The function moves the " & UCase$(global_0026.ctl_7)) & " field.") & Chr$(13)) & Chr$(10))  ' @0xaa
    local_0028 = (local_0028 & "Select the new sequence number.")  ' @0x10a
    var_seg15_002e = local_0028  ' @0x140
End Sub

Sub Seqlist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x152
    If ((var_seg15_001c.prop_13 > (0))) Then  ' @0x158
        global_0032 = var_seg15_001c.prop_13  ' @0x16c
    Else
        global_0032 = (-1)  ' @0x182
    End If
    global_0036.method_16()  ' @0x190；method_16 推定 Hide（Tier B 名稱）
    local_0038 = Timer()  ' @0x1ae
End Sub

