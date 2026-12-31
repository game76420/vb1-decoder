VERSION 2.00
Begin Form AddForm
   BorderStyle     =   3
   Caption         =   "Add"
   Height          =   1215
   Left            =   1740
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   3120
   Width           =   5100
   Begin CommandButton BTN_Cancel
      Cancel          =   -1   'True
      Caption         =   "Cancel"
      Height          =   360
      Left            =   2805
      TabIndex        =   3
      Top             =   620
      Width           =   1035
   End
   Begin CommandButton BTN_OK
      Caption         =   "OK"
      Default         =   -1   'True
      Height          =   360
      Left            =   1245
      TabIndex        =   2
      Top             =   600
      Width           =   1020
   End
   Begin TextBox TXT_NewHeader
      Height          =   320
      Left            =   645
      TabIndex        =   1
      Top             =   160
      Width           =   4290
   End
   Begin Label LAB_Add
      Caption         =   "Add:"
      Height          =   220
      Left            =   135
      TabIndex        =   1
      Top             =   220
      Width           =   465
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [AddForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [AddForm] [event-tail] ff23 00000000000000000000000000000000f92f00000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [AddForm] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [BTN_Cancel] [event-tail] ff8 892f0000000000000000000000000000 (raw, not a design property)
' [BTN_OK] [event-tail] ff8 c12f0000000000000000000000000000 (raw, not a design property)
' [TXT_NewHeader] [event-tail] ff12 000000000000000000003130000000000000000000000000 (raw, not a design property)
' [LAB_Add] [event-tail] ff0  (raw, not a design property)

Sub BTN_Cancel_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_001c.method_19()  ' @0x2
    local_001c.prop_0b = ""  ' @0x20
    global_0020 = -1  ' @0x36
    global_0024.method_16()  ' @0x3e；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub BTN_OK_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_001c.method_19()  ' @0x64
    global_0024.method_16()  ' @0x82；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_0026 = -1  ' @0xa8
    global_0020 = -1  ' @0xb0
    global_0024.method_16()  ' @0xb8；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub TXT_NewHeader_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0028 = local_002a)) Then  ' @0xde
    End If
End Sub

