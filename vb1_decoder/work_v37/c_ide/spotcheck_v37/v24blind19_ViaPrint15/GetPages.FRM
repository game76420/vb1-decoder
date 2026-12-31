VERSION 2.00
Begin Form GetPages
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "ViaPrint"
   ClientHeight    =   2670
   ClientLeft      =   3285
   ClientTop       =   3555
   ClientWidth     =   2355
   ControlBox      =   0   'False
   Height          =   2670
   Left            =   3285
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   3555
   Width           =   2355
   Begin CommandButton ComConfig
      Caption         =   "C&onfigure Printout"
      Height          =   375
      Left            =   180
      TabIndex        =   4
      Top             =   2220
      Width           =   1995
   End
   Begin Frame Frame1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Number Of Pages"
      ForeColor       =   &H00000080&
      Height          =   1245
      Left            =   90
      TabIndex        =   2
      Top             =   240
      Width           =   2175
      Begin TextBox TextPages
         Alignment       =   2
         Height          =   405
         Left            =   330
         MultiLine       =   -1   'True
         TabIndex        =   3
         Top             =   510
         Width           =   1485
      End
   End
   Begin CommandButton ComCancel
      Cancel          =   -1   'True
      Caption         =   "&Cancel"
      Height          =   375
      Left            =   1230
      TabIndex        =   1
      Top             =   1740
      Width           =   945
   End
   Begin CommandButton ComOkay
      Caption         =   "&Okay"
      Default         =   -1   'True
      Height          =   375
      Left            =   180
      TabIndex        =   0
      Top             =   1740
      Width           =   945
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [GetPages] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [GetPages] [event-tail] ff23 000000000000000000000000813f000000000000493f000000000000000000000000000000000000000000000000 (raw, not a design property)
' [GetPages] [no-picture] Icon sentinel len=-1 (not set at design time)
' [GetPages] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [ComConfig] [event-tail] ff11 d93e0000000000000000000000000000000000000000 (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [TextPages] [event-tail] ff17 000000000000b93f0000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [ComCancel] [event-tail] ff11 a13e0000000000000000000000000000000000000000 (raw, not a design property)
' [ComOkay] [event-tail] ff11 113f0000000000000000000000000000000000000000 (raw, not a design property)

Sub ComCancel_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.method_vt30()  ' @0x2；vtable offset 0x30 method，名稱未定
End Sub

Sub ComConfig_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0020.prop_08 = 11  ' @0x12
    global_0024.method_15(1)  ' @0x22；method_15 推定 Show（Tier B 名稱）
    global_0020.prop_08 = (0)  ' @0x42
End Sub

Sub ComOkay_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0020.prop_08 = 11  ' @0x58
    If ((global_0026 = 0)) Then  ' @0x68
        global_002e = Val(var_seg14_002a.prop_0b)  ' @0x76
    Else
        global_002e = 1  ' @0x90
    End If
    If (((global_002e > 0) And (global_002e < 100))) Then  ' @0x9c
        global_0030 = 3  ' @0xb6
        global_001c.method_16()  ' @0xbe；method_16 推定 Hide（Tier B 名稱）
        Me.method_4()  ' @0xdc
        global_0034.method_15(1)  ' @0xf0；method_15 推定 Show（Tier B 名稱）
        global_001c.method_vt30()  ' @0x110；vtable offset 0x30 method，名稱未定
    Else
        If ((global_0026 = 0)) Then  ' @0x11e
            global_002e = 1  ' @0x12c
            var_seg14_002a.prop_0b = Str$(global_002e)  ' @0x134；Str$（dispatch id45）
            var_seg14_002a.method_19()  ' @0x146
        End If
        global_0020.prop_08 = (0)  ' @0x168
    End If
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0020.prop_08 = (0)  ' @0x182
    If ((global_0026 = 0)) Then  ' @0x190
        var_seg14_002a.prop_0b = Str$(global_002e)  ' @0x19e；Str$（dispatch id45）
        var_seg14_002a.method_19()  ' @0x1b0
    Else
        var_seg14_002a.prop_0b = "Database"  ' @0x1d4
        var_seg14_002a.prop_08 = (0)  ' @0x1f2
    End If
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.prop_05 = ((global_0020.prop_02 - global_001c.prop_07) / 2)  ' @0x20c
    global_001c.prop_06 = ((global_0020.prop_03 - global_001c.prop_08) / 2)  ' @0x230
End Sub

Sub TextPages_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Len(var_seg14_002a.prop_0b) > (0))) Then  ' @0x25c
        var_seg14_002a.prop_19 = (0)  ' @0x276
        var_seg14_002a.prop_1a = Len(var_seg14_002a.prop_0b)  ' @0x284
    End If
End Sub

