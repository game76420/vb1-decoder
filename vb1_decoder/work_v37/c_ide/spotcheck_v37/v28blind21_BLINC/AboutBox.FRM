VERSION 2.00
Begin Form AboutBox
   BorderStyle     =   3
   Caption         =   "About Sticky Note"
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "System"
   FontSize        =   9.75
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   2160
   Left            =   1995
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2505
   Width           =   5070
   Begin CommandButton BTN_OK
      Caption         =   "OK"
      Height          =   360
      Left            =   2040
      TabIndex        =   1
      Top             =   1540
      Width           =   1080
   End
   Begin PictureBox PIC_Icon
      BorderStyle     =   0
      Height          =   720
      Left            =   600
      Picture         =   AboutBox.FRX:0000
      ScaleMode       =   1
      TabIndex        =   0
      Top             =   240
      Width           =   600
   End
   Begin Label Label1
      Alignment       =   2
      Caption         =   "Version 1.03"
      Height          =   220
      Left            =   1320
      TabIndex        =   4
      Top             =   1100
      Width           =   2535
   End
   Begin Label LAB_2
      Alignment       =   2
      Caption         =   "Derivative of Microsoft Cardfile"
      Height          =   225
      Left            =   1080
      TabIndex        =   3
      Top             =   750
      Width           =   3015
   End
   Begin Label LAB_1
      Alignment       =   2
      Caption         =   "Eastern Digital Resources"
      Height          =   260
      Left            =   1320
      TabIndex        =   2
      Top             =   360
      Width           =   2535
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [AboutBox] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [AboutBox] [event-tail] ff0  (raw, not a design property)
' [AboutBox] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [BTN_OK] [event-tail] ff8 a9380000000000000000e13800000000 (raw, not a design property)
' [PIC_Icon] [event-tail] ff0  (raw, not a design property)
' [PIC_Icon] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [LAB_2] [event-tail] ff0  (raw, not a design property)
' [LAB_1] [event-tail] ff0  (raw, not a design property)

Sub BTN_OK_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.method_16()  ' @0x2；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub BTN_OK_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call BTN_OK_Click()  ' @0x28
End Sub

