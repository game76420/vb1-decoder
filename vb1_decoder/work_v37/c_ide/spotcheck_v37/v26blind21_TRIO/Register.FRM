VERSION 2.00
Begin Form RegisterBox
   BorderStyle     =   3
   Caption         =   "How to Register"
   ControlBox      =   0   'False
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "Arial"
   FontSize        =   9.75
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   3735
   Left            =   2970
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2655
   Width           =   5070
   Begin CommandButton BTN_OK
      Caption         =   "OK"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   330
      Left            =   1920
      TabIndex        =   0
      Top             =   3120
      Width           =   1275
   End
   Begin PictureBox PIC_Icon
      BorderStyle     =   0
      Height          =   540
      Left            =   240
      Picture         =   Register.FRX:0000
      ScaleMode       =   1
      TabIndex        =   1
      TabStop         =   0   'False
      Top             =   240
      Width           =   495
   End
   Begin Label Label3
      Caption         =   "or register electronically with GO SWREG on CompuServe."
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   495
      Left            =   960
      TabIndex        =   9
      Top             =   2040
      Width           =   2655
   End
   Begin Label Label2
      Caption         =   "Trio Plaid"
      FontBold        =   -1
      FontItalic      =   -1
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   2160
      TabIndex        =   8
      Top             =   2760
      Width           =   1215
   End
   Begin Label Label7
      Caption         =   "Canada"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   1200
      TabIndex        =   7
      Top             =   1800
      Width           =   2535
   End
   Begin Label Label6
      Caption         =   "K2P 2E6"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   1200
      TabIndex        =   6
      Top             =   1560
      Width           =   2535
   End
   Begin Label Label5
      Caption         =   "Ottawa, Ontario"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   1200
      TabIndex        =   5
      Top             =   1320
      Width           =   2535
   End
   Begin Label Label4
      Caption         =   "475 Elgin Street, Suite 1007"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   1200
      TabIndex        =   4
      Top             =   1080
      Width           =   2535
   End
   Begin Label Label1
      Caption         =   "We'll send you the next version of this game called"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   495
      Left            =   960
      TabIndex        =   3
      Top             =   2520
      Width           =   3585
   End
   Begin Label LAB_1
      Caption         =   "If you wish to register this product, send US $10 or CDN $12 (including GST) to the following address:"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   780
      Left            =   960
      TabIndex        =   2
      Top             =   315
      Width           =   3585
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [RegisterBox] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [RegisterBox] [event-tail] ff0  (raw, not a design property)
' [RegisterBox] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [BTN_OK] [event-tail] ff8 a1130000000000000000d91300000000 (raw, not a design property)
' [PIC_Icon] [event-tail] ff0  (raw, not a design property)
' [PIC_Icon] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label7] [event-tail] ff0  (raw, not a design property)
' [Label6] [event-tail] ff0  (raw, not a design property)
' [Label5] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [LAB_1] [event-tail] ff0  (raw, not a design property)

Sub BTN_OK_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.method_16()  ' @0x2；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub BTN_OK_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call BTN_OK_Click()  ' @0x28
End Sub

