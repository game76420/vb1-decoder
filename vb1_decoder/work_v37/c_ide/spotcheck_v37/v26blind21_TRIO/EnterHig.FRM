VERSION 2.00
Begin Form EnterHighScore
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   1
   Caption         =   "Congratulations!"
   ControlBox      =   0   'False
   Height          =   2010
   Left            =   1740
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1620
   Width           =   5445
   Begin CommandButton OKButton
      BackColor       =   &H00C0C0C0&
      Caption         =   "OK"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   375
      Left            =   2160
      TabIndex        =   2
      Top             =   1440
      Width           =   1215
   End
   Begin TextBox PlayersName
      BackColor       =   &H00C0C0C0&
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   405
      Left            =   1080
      TabIndex        =   1
      Top             =   720
      Width           =   4095
   End
   Begin Label Label1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Name:"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   375
      Left            =   240
      TabIndex        =   0
      Top             =   780
      Width           =   735
   End
   Begin Label Label2
      Alignment       =   2
      Caption         =   "Enter your name into the Trio hall of fame."
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   0
      TabIndex        =   3
      Top             =   180
      Width           =   5415
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [EnterHighScore] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [EnterHighScore] [event-tail] ff0  (raw, not a design property)
' [EnterHighScore] [no-picture] Icon sentinel len=-1 (not set at design time)
' [EnterHighScore] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [OKButton] [event-tail] ff8 81170000000000000000000000000000 (raw, not a design property)
' [PlayersName] [event-tail] ff12 00000000000000000000b917000000000000000000000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)

Sub OKButton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_001a = local_001e.prop_0b  ' @0x2
    Call seg7_Proc3(global_001a)  ' @0x12
    global_0024.method_16()  ' @0x1e；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub PlayersName_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0026 = global_0028)) Then  ' @0x44
        Call OKButton_Click()  ' @0x54
    End If
End Sub

