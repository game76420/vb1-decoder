VERSION 2.00
Begin Form Change_Field_Name
   Caption         =   "Change Field Name"
   Height          =   3375
   Left            =   1545
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   1605
   Width           =   5310
   Begin ListBox List1
      Height          =   2565
      Left            =   2520
      TabIndex        =   4
      Top             =   480
      Width           =   2535
   End
   Begin TextBox Text1
      Height          =   285
      Left            =   120
      TabIndex        =   3
      Top             =   480
      Width           =   2055
   End
   Begin CommandButton Command2
      Caption         =   "&Cancel"
      Height          =   375
      Left            =   3120
      TabIndex        =   2
      Top             =   40
      Width           =   855
   End
   Begin CommandButton Command1
      Caption         =   "&OK"
      Height          =   375
      Left            =   2160
      TabIndex        =   1
      Top             =   40
      Width           =   855
   End
   Begin Label Label1
      Caption         =   "Enter New Field Name"
      Height          =   255
      Left            =   120
      TabIndex        =   0
      Top             =   120
      Width           =   1935
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Change_Field_Name] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Change_Field_Name] [event-tail] ff23 000000000000000000000000293f0000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Change_Field_Name] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Change_Field_Name] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [List1] [event-tail] ff12 613f00000000000000000000000000000000000000000000 (raw, not a design property)
' [Text1] [event-tail] ff12 993f000000000000000000000000000000000000d13f0000 (raw, not a design property)
' [Command2] [event-tail] ff8 f13e0000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff8 b93e0000000000000000000000000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_001c = FreeFile()  ' @0x2
    local_0022 = InStr(global_0020, ".")  ' @0xc
    global_0026 = (Left$(global_0020, local_0022) & "CFG")  ' @0x26
    Open global_0026 For mode_2 As #local_001c  ' @0x46
    For local_0028 = 0 To 20  ' @0x58
        ctl_136(local_0028).prop_00 = local_002e.prop_14(local_0028)  ' @0x6e
        print_file.Print local_002e.prop_14(local_0028)  ' @0x90
    Next local_0028  ' @0xb0
    For local_0028 = 0 To 19  ' @0xbc
        ctl_138(local_0028).prop_00 = local_002e.prop_14((local_0028 + 21))  ' @0xd2
        print_file.Print local_002e.prop_14((local_0028 + 21))  ' @0xfc
    Next local_0028  ' @0x124
    Close #local_001c  ' @0x130
    global_0038.method_vt30()  ' @0x13e；vtable offset 0x30 method，名稱未定
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0038.method_vt30()  ' @0x14e；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    For local_003a = 0 To 20  ' @0x15e
        local_002e.method_2(ctl_136(local_003a).prop_00)  ' @0x174；method_2 推定 AddItem（Tier B 名稱）
    Next local_003a  ' @0x1aa
    For local_003a = 0 To 19  ' @0x1b6
        local_002e.method_2(ctl_138(local_003a).prop_00)  ' @0x1cc；method_2 推定 AddItem（Tier B 名稱）
    Next local_003a  ' @0x202
End Sub

Sub List1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0040.prop_0b = local_002e.prop_16  ' @0x216
    var_seg24_001a = local_002e.prop_13  ' @0x228
End Sub

Sub Text1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
End Sub

Sub Text1_LostFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_002e.prop_14(global_001a) = local_0040.prop_0b  ' @0x248
End Sub

