VERSION 2.00
Begin Form Blinc
   Caption         =   "BLINC - The Total Mailing List Manager for Windows"
   FontBold        =   -1
   FontItalic      =   -1
   FontName        =   "MS Serif"
   FontSize        =   8.25
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   6720
   Left            =   75
   LinkMode        =   1
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   435
   Width           =   9450
   Begin PictureBox Picture1
      BackColor       =   &H00FFFFFF&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Script"
      FontSize        =   24
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   8175
      Left            =   0
      Picture         =   Blinc.FRX:0000
      ScaleMode       =   1
      TabIndex        =   0
      Top             =   -240
      Width           =   9735
      Begin ListBox Manual
         BackColor       =   &H00FFFFFF&
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   9.75
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   5310
         Left            =   960
         TabIndex        =   3
         Top             =   1080
         Visible         =   0   'False
         Width           =   7335
      End
      Begin CommandButton Command3
         Caption         =   "&Register"
         Height          =   375
         Left            =   8040
         TabIndex        =   7
         Top             =   720
         Width           =   855
      End
      Begin CommandButton Command2
         Caption         =   "&ABOUT"
         Height          =   375
         Left            =   8040
         TabIndex        =   2
         Top             =   240
         Width           =   855
      End
      Begin CommandButton Command1
         Caption         =   "&OK"
         Height          =   375
         Left            =   6960
         TabIndex        =   1
         Top             =   240
         Width           =   855
      End
      Begin Label Label4
         Caption         =   "(803) 593-0870"
         FontBold        =   -1
         FontItalic      =   -1
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   375
         Left            =   4080
         TabIndex        =   6
         Top             =   3960
         Visible         =   0   'False
         Width           =   1815
      End
      Begin Label Label3
         Caption         =   "PO Box 1451 - Clearwater, SC  29822-1451"
         FontBold        =   -1
         FontItalic      =   -1
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   255
         Left            =   2760
         TabIndex        =   5
         Top             =   3600
         Visible         =   0   'False
         Width           =   5175
      End
      Begin Label Label2
         Caption         =   "EASTERN DIGITAL RESOURCES"
         FontBold        =   -1
         FontItalic      =   -1
         FontName        =   "MS Sans Serif"
         FontSize        =   18
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   735
         Left            =   1680
         TabIndex        =   4
         Top             =   3000
         Visible         =   0   'False
         Width           =   7575
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Blinc] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Blinc] [event-tail] ff0  (raw, not a design property)
' [Blinc] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Blinc] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Manual] [event-tail] ff12 990400000000000000000000000000000000000000000000 (raw, not a design property)
' [Command3] [event-tail] ff8 61040000000000000000000000000000 (raw, not a design property)
' [Command2] [event-tail] ff8 29040000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff8 f1030000000000000000000000000000 (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.method_16()  ' @0x2；method_16 推定 Hide（Tier B 名稱）
    global_0020.method_15()  ' @0x20；method_15 推定 Show（Tier B 名稱）
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0024.prop_00 = ""  ' @0x4a
    local_002a.prop_00 = ""  ' @0x60
    local_0030.prop_00 = ""  ' @0x76
    local_0036.prop_09 = (-1)  ' @0x8c
    local_003a = FreeFile()  ' @0x9c
    Open "ABOUT.TXT" For mode_1 As #local_003a  ' @0xa4
    Do While ((Not file_eof_id91(local_003a)))  ' @0xc2
        Input #local_003a, global_003c  ' @0xd0
        local_0036.method_2(global_003c)  ' @0xe2；method_2 推定 AddItem（Tier B 名稱）
    Loop  ' @0x108
    Close #local_003a  ' @0x10e
End Sub

Sub Command3_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0040.method_15()  ' @0x120；method_15 推定 Show（Tier B 名稱）
End Sub

Sub Manual_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0036.prop_09 = 1  ' @0x14a
End Sub

