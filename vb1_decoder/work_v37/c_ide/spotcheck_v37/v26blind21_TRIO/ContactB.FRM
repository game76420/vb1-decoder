VERSION 2.00
Begin Form ContactBox
   BorderStyle     =   3
   Caption         =   "How to Contact Us"
   ControlBox      =   0   'False
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "Arial"
   FontSize        =   9.75
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   3255
   Left            =   3450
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
      Top             =   2760
      Width           =   1275
   End
   Begin PictureBox PIC_Icon
      BorderStyle     =   0
      Height          =   540
      Left            =   315
      Picture         =   ContactB.FRX:0000
      ScaleMode       =   1
      TabIndex        =   1
      TabStop         =   0   'False
      Top             =   315
      Width           =   540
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
      Left            =   1680
      TabIndex        =   9
      Top             =   2280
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
      Left            =   1680
      TabIndex        =   8
      Top             =   2040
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
      Left            =   1680
      TabIndex        =   7
      Top             =   1800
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
      Left            =   1680
      TabIndex        =   6
      Top             =   1560
      Width           =   2535
   End
   Begin Label Label3
      Caption         =   "Post:"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   1080
      TabIndex        =   5
      Top             =   1560
      Width           =   495
   End
   Begin Label Label2
      Caption         =   "Internet: aa513@freenet.carleton.ca"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   315
      Left            =   1080
      TabIndex        =   4
      Top             =   1260
      Width           =   3480
   End
   Begin Label Label1
      Caption         =   "CompuServe: 76167, 3600"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   270
      Left            =   1080
      TabIndex        =   3
      Top             =   945
      Width           =   3480
   End
   Begin Label LAB_1
      Caption         =   "Torensoft Consulting can be reached at the following addresses:"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   540
      Left            =   1080
      TabIndex        =   2
      Top             =   315
      Width           =   3480
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [ContactBox] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [ContactBox] [event-tail] ff0  (raw, not a design property)
' [ContactBox] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [BTN_OK] [event-tail] ff8 31180000000000000000691800000000 (raw, not a design property)
' [PIC_Icon] [event-tail] ff0  (raw, not a design property)
' [PIC_Icon] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Label7] [event-tail] ff0  (raw, not a design property)
' [Label6] [event-tail] ff0  (raw, not a design property)
' [Label5] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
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

