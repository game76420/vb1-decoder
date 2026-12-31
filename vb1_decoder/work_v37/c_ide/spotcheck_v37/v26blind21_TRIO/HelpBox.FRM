VERSION 2.00
Begin Form HelpBox
   BorderStyle     =   3
   Caption         =   "Too little help, we're sure."
   ControlBox      =   0   'False
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "Arial"
   FontSize        =   9.75
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   6495
   Left            =   450
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   855
   Width           =   7260
   Begin CommandButton BTN_OK
      Caption         =   "OK"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   330
      Left            =   2760
      TabIndex        =   0
      Top             =   6000
      Width           =   1800
   End
   Begin PictureBox PIC_Icon
      BorderStyle     =   0
      Height          =   540
      Left            =   315
      Picture         =   HelpBox.FRX:0000
      ScaleMode       =   1
      TabIndex        =   1
      TabStop         =   0   'False
      Top             =   315
      Width           =   540
   End
   Begin Label Label10
      Caption         =   "Shading -- all the same or all different."
      FontBold        =   0
      FontItalic      =   -1
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   1440
      TabIndex        =   12
      Top             =   3960
      Width           =   3615
   End
   Begin Label Label9
      Caption         =   "Color -- all the same or all different."
      FontBold        =   0
      FontItalic      =   -1
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   1440
      TabIndex        =   11
      Top             =   3720
      Width           =   3615
   End
   Begin Label Label8
      Caption         =   "Shape-- all the same or all different."
      FontBold        =   0
      FontItalic      =   -1
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   1440
      TabIndex        =   10
      Top             =   3480
      Width           =   3615
   End
   Begin Label Label7
      Caption         =   "Quantity -- all the same or all different."
      FontBold        =   0
      FontItalic      =   -1
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   1440
      TabIndex        =   9
      Top             =   3240
      Width           =   3615
   End
   Begin Label Label4
      Caption         =   "Removed cards are replaced from the deck and the game continues until the deck is exhausted.  If you have a good enough score, you get to enter the hall of fame."
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   750
      Left            =   240
      TabIndex        =   6
      Top             =   5280
      Width           =   6735
   End
   Begin Label Label3
      Caption         =   "Using the mouse, click on three cards that might form a trio and then click on the ""Trio!"" button.  The cards are removed from the layout and you will get a point if they actually form a trio.  If the cards are not a trio you lose a point."
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   735
      Left            =   240
      TabIndex        =   5
      Top             =   4320
      Width           =   6735
   End
   Begin Label Label6
      Caption         =   "To form a trio, each of the attributes (quantity, shape, color and shading) must be the same or different on the three cards.  Try the answers screen for examples during a game."
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   720
      Left            =   315
      TabIndex        =   8
      Top             =   2415
      Width           =   6735
   End
   Begin Label Label2
      Caption         =   "Each of the 81 cards has either one, two or three symbols, which are either circles, squares or ovals.  In addition, each symbol is either red, green or blue and either solid, striped or hollow."
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   750
      Left            =   315
      TabIndex        =   4
      Top             =   1560
      Width           =   6735
   End
   Begin Label Label1
      Caption         =   "Trio is a solitaire card game where you must find groups of three cards that form a trio."
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   510
      Left            =   315
      TabIndex        =   3
      Top             =   945
      Width           =   6735
   End
   Begin Label Label5
      Caption         =   "Trio"
      FontBold        =   -1
      FontItalic      =   -1
      FontName        =   "Arial"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   330
      Left            =   2625
      TabIndex        =   7
      Top             =   315
      Width           =   540
   End
   Begin Label LAB_1
      Caption         =   "How to Play"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   330
      Left            =   1155
      TabIndex        =   2
      Top             =   315
      Width           =   1380
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [HelpBox] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [HelpBox] [event-tail] ff0  (raw, not a design property)
' [HelpBox] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [BTN_OK] [event-tail] ff8 51140000000000000000891400000000 (raw, not a design property)
' [PIC_Icon] [event-tail] ff0  (raw, not a design property)
' [PIC_Icon] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Label10] [event-tail] ff0  (raw, not a design property)
' [Label9] [event-tail] ff0  (raw, not a design property)
' [Label8] [event-tail] ff0  (raw, not a design property)
' [Label7] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label6] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label5] [event-tail] ff0  (raw, not a design property)
' [LAB_1] [event-tail] ff0  (raw, not a design property)

Sub BTN_OK_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.method_16()  ' @0x2；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub BTN_OK_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call BTN_OK_Click()  ' @0x28
End Sub

