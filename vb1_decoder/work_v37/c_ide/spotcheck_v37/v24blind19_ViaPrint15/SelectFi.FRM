VERSION 2.00
Begin Form SelectField
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   1
   ClientHeight    =   675
   ClientLeft      =   1995
   ClientTop       =   2220
   ClientWidth     =   5145
   ControlBox      =   0   'False
   Height          =   675
   Left            =   1995
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2220
   Width           =   5145
   Begin CommandButton Command3
      Caption         =   "&Add To Current Box"
      Default         =   -1   'True
      Height          =   375
      Left            =   1950
      TabIndex        =   3
      Top             =   300
      Width           =   1995
   End
   Begin CommandButton Command2
      Cancel          =   -1   'True
      Caption         =   "&Cancel"
      Height          =   375
      Left            =   3930
      TabIndex        =   2
      Top             =   300
      Width           =   1215
   End
   Begin CommandButton Command1
      Caption         =   "&New Field Box"
      Height          =   375
      Left            =   0
      TabIndex        =   1
      Top             =   300
      Width           =   1965
   End
   Begin ComboBox Combo1
      BackColor       =   &H00E0FFFF&
      Height          =   300
      Left            =   300
      TabIndex        =   0
      Text            =   "Combo1"
      Top             =   0
      Width           =   4485
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [SelectField] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [SelectField] [event-tail] ff23 00000000000000000000000049490000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [SelectField] [no-picture] Icon sentinel len=-1 (not set at design time)
' [SelectField] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command3] [event-tail] ff11 11490000000000000000000000000000000000000000 (raw, not a design property)
' [Command2] [event-tail] ff11 d9480000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 a1480000000000000000000000000000000000000000 (raw, not a design property)
' [Combo1] [event-tail] ff11 00006948000000000000000000000000000000000000 (raw, not a design property)

Sub Combo1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ComboBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_001a = 0)) Then  ' @0x2
        global_0022 = (var_seg19_001e.prop_14 + 1)
    End If
End Sub

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0024 = 0  ' @0x2c
    global_0028.method_vt30()  ' @0x34；vtable offset 0x30 method，名稱未定
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0022 = 0  ' @0x44
    global_0028.method_vt30()  ' @0x4c；vtable offset 0x30 method，名稱未定
End Sub

Sub Command3_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0024 = 1  ' @0x5c
    global_0028.method_vt30()  ' @0x64；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0028.prop_05 = ((global_002c.prop_02 - global_0028.prop_07) / 2)  ' @0x74
    global_0028.prop_06 = ((global_002c.prop_03 - global_0028.prop_08) / 2)  ' @0x98
    If ((global_0022 = 0)) Then  ' @0xbe
        global_0022 = 1
    End If
    For local_002e = 0 To (global_0030 - 1)  ' @0xd2
        var_seg19_001e.method_2((((var_seg19_0032((local_002e + 1)) & "          [") & var_seg19_0038((local_002e + 1))) & "]"))  ' @0xe8；method_2 推定 AddItem（Tier B 名稱）
        If ((local_002e = (global_0022 - 1))) Then  ' @0x14a
            global_001a = 1  ' @0x15e
            var_seg19_001e.prop_14 = local_002e  ' @0x166
            global_001a = 0  ' @0x176
        End If
    Next local_002e  ' @0x182
End Sub

