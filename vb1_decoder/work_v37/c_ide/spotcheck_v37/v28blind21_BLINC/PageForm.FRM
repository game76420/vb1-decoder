VERSION 2.00
Begin Form PageForm
   BorderStyle     =   3
   Caption         =   "Page Setup"
   Height          =   2415
   Left            =   2415
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2520
   Width           =   4305
   Begin Frame FRA_Margins
      Caption         =   "Margins"
      Height          =   1140
      Left            =   135
      TabIndex        =   4
      Top             =   1180
      Width           =   4020
      Begin TextBox TXT_Bottom
         Height          =   340
         Left            =   2880
         TabIndex        =   12
         Text            =   "1"
         Top             =   700
         Width           =   990
      End
      Begin TextBox TXT_Top
         Height          =   340
         Left            =   810
         TabIndex        =   10
         Text            =   "1"
         Top             =   700
         Width           =   990
      End
      Begin TextBox TXT_Right
         Height          =   340
         Left            =   2880
         TabIndex        =   8
         Text            =   ".75"
         Top             =   280
         Width           =   990
      End
      Begin TextBox TXT_Left
         Height          =   340
         Left            =   810
         TabIndex        =   6
         Text            =   ".75"
         Top             =   280
         Width           =   990
      End
      Begin Label LAB_Bottom
         Caption         =   "&Bottom:"
         Height          =   280
         Left            =   2130
         TabIndex        =   11
         Top             =   720
         Width           =   630
      End
      Begin Label LAB_Top
         Caption         =   "&Top:"
         Height          =   280
         Left            =   150
         TabIndex        =   9
         Top             =   720
         Width           =   510
      End
      Begin Label LAB_Right
         Caption         =   "&Right:"
         Height          =   260
         Left            =   2130
         TabIndex        =   7
         Top             =   320
         Width           =   555
      End
      Begin Label LAB_Left
         Caption         =   "&Left:"
         Height          =   280
         Left            =   150
         TabIndex        =   5
         Top             =   320
         Width           =   465
      End
   End
   Begin CommandButton BTN_Cancel
      Cancel          =   -1   'True
      Caption         =   "Cancel"
      Height          =   400
      Left            =   3120
      TabIndex        =   15
      Top             =   640
      Width           =   975
   End
   Begin TextBox TXT_Footer
      Height          =   340
      Left            =   1155
      TabIndex        =   3
      Text            =   "Page &p"
      Top             =   620
      Width           =   1665
   End
   Begin TextBox TXT_Header
      Height          =   320
      Left            =   1155
      TabIndex        =   1
      Text            =   "&f"
      Top             =   160
      Width           =   1665
   End
   Begin CommandButton BTN_OK
      Caption         =   "OK"
      Default         =   -1   'True
      Height          =   400
      Left            =   3120
      TabIndex        =   14
      Top             =   120
      Width           =   975
   End
   Begin Label LAB_Footer
      Caption         =   "&Footer:"
      Height          =   260
      Left            =   240
      TabIndex        =   2
      Top             =   680
      Width           =   735
   End
   Begin Label LAB_Header
      Caption         =   "&Header:"
      Height          =   260
      Left            =   240
      TabIndex        =   2
      Top             =   220
      Width           =   735
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [PageForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [PageForm] [event-tail] ff23 00000000000000000000000000000000e13600000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [PageForm] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [FRA_Margins] [event-tail] ff0  (raw, not a design property)
' [TXT_Bottom] [event-tail] ff12 000000000000193700000000000000000000000000000000 (raw, not a design property)
' [TXT_Top] [event-tail] ff12 000000000000313800000000000000000000000000000000 (raw, not a design property)
' [TXT_Right] [event-tail] ff12 000000000000f93700000000000000000000000000000000 (raw, not a design property)
' [TXT_Left] [event-tail] ff12 000000000000c13700000000000000000000000000000000 (raw, not a design property)
' [LAB_Bottom] [event-tail] ff0  (raw, not a design property)
' [LAB_Top] [event-tail] ff0  (raw, not a design property)
' [LAB_Right] [event-tail] ff0  (raw, not a design property)
' [LAB_Left] [event-tail] ff0  (raw, not a design property)
' [BTN_Cancel] [event-tail] ff8 71360000000000000000000000000000 (raw, not a design property)
' [TXT_Footer] [event-tail] ff12 000000000000513700000000000000000000000000000000 (raw, not a design property)
' [TXT_Header] [event-tail] ff12 000000000000893700000000000000000000000000000000 (raw, not a design property)
' [BTN_OK] [event-tail] ff8 a9360000000000000000000000000000 (raw, not a design property)
' [LAB_Footer] [event-tail] ff0  (raw, not a design property)
' [LAB_Header] [event-tail] ff0  (raw, not a design property)

Sub BTN_Cancel_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_001c.method_19()  ' @0x2
    global_0022.method_16()  ' @0x20；method_16 推定 Hide（Tier B 名稱）
    global_0024 = -1  ' @0x3e
End Sub

Sub BTN_OK_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_001c.method_19()  ' @0x4e
    global_0022.method_16()  ' @0x6c；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_0026 = -1  ' @0x92
    global_0022.method_16()  ' @0x9a；method_16 推定 Hide（Tier B 名稱）
    global_0024 = -1  ' @0xb8
End Sub

Sub TXT_Bottom_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg4_Proc4(local_002a)  ' @0xc8
End Sub

Sub TXT_Footer_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg4_Proc4(local_0030)  ' @0xe2
End Sub

Sub TXT_Header_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg4_Proc4(local_001c)  ' @0xfc
End Sub

Sub TXT_Left_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg4_Proc4(local_0036)  ' @0x116
End Sub

Sub TXT_Right_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg4_Proc4(local_003c)  ' @0x130
End Sub

Sub TXT_Top_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg4_Proc4(local_0042)  ' @0x14a
End Sub

