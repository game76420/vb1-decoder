VERSION 2.00
Begin Form Ind
   Caption         =   "Index"
   Height          =   4020
   Left            =   1095
   LinkMode        =   1
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   1485
   Width           =   7365
   Begin ListBox List1
      Height          =   2565
      Left            =   720
      Sorted          =   -1   'True
      TabIndex        =   0
      Top             =   720
      Width           =   2895
   End
   Begin CommandButton Command2
      Caption         =   "&Cancel"
      Height          =   375
      Left            =   6000
      TabIndex        =   2
      Top             =   240
      Width           =   975
   End
   Begin CommandButton Command1
      Caption         =   "&OK"
      Height          =   375
      Left            =   4560
      TabIndex        =   1
      Top             =   240
      Width           =   975
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Ind] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Ind] [event-tail] ff23 000000000000000000000000d13b0000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Ind] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Ind] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [List1] [event-tail] ff0  (raw, not a design property)
' [Command2] [event-tail] ff8 993b0000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff8 613b0000000000000000000000000000 (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_001a = (FreeFile() - 1)  ' @0x2
    local_0022 = (local_001e.prop_13 + 1)  ' @0xe
    global_0028.field_0400 = local_0022  ' @0x22
    local_002a = 1  ' @0x36
    For local_002e = 1 To 200  ' @0x40
        local_0032 = Val(Mid$(global_0028.field_string_02a0, local_002a, 5))  ' @0x56
        If ((local_0032 > 0)) Then  ' @0x74
            global_0038.field_00ff = local_0032  ' @0x84
            global_003c.prop_27.method_2((global_0038.field_string_01d0 & local_0032))  ' @0x96；method_2 推定 AddItem（Tier B 名稱）
        End If
        local_002a = (local_002a + 5)  ' @0xd0
    Next local_002e  ' @0xe0
    Close #local_001a  ' @0xec
    global_0040.method_vt30()  ' @0xf8；vtable offset 0x30 method，名稱未定
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Close #local_0042  ' @0x108
    global_0040.method_16()  ' @0x114；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0044 = FreeFile()  ' @0x13a
    Open "IndxFile.IXX" For mode_4 As #local_0044 Len = 1024  ' @0x142
    local_0046 = (LOF(local_0044) / 1024)  ' @0x168
    For local_004a = 1 To local_0046  ' @0x180
        global_0028.field_0400 = local_004a  ' @0x194
        local_001e.method_2(global_0028.field_string_0296)  ' @0x1a8；method_2 推定 AddItem（Tier B 名稱）
    Next local_004a  ' @0x1d2
End Sub

