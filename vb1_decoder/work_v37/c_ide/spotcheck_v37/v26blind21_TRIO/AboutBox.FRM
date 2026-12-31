VERSION 2.00
Begin Form AboutBox
   BorderStyle     =   3
   Caption         =   "About Trio"
   ControlBox      =   0   'False
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "Arial"
   FontSize        =   13.5
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   2655
   Left            =   2970
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   3135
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
      Left            =   1890
      TabIndex        =   0
      Top             =   2100
      Width           =   1275
   End
   Begin Image Image1
      Height          =   480
      Left            =   240
      Picture         =   AboutBox.FRX:0000
      Top             =   240
      Width           =   480
   End
   Begin Line Line1
      X1              =   1080
      X2              =   3960
      Y1              =   1080
      Y2              =   1080
   End
   Begin Label Label1
      Alignment       =   2
      Caption         =   "Version 1.0"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   330
      Left            =   1155
      TabIndex        =   3
      Top             =   1575
      Width           =   2745
   End
   Begin Label LAB_1
      Alignment       =   2
      Caption         =   "© 1993, Torensoft Consulting"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   330
      Left            =   1155
      TabIndex        =   1
      Top             =   1260
      Width           =   2745
   End
   Begin Label Label2
      Alignment       =   2
      Caption         =   "It's a race against time"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   330
      Left            =   1155
      TabIndex        =   4
      Top             =   630
      Width           =   2745
   End
   Begin Label LAB_2
      Alignment       =   2
      Caption         =   "Trio"
      FontBold        =   -1
      FontItalic      =   -1
      FontName        =   "Arial"
      FontSize        =   20.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   435
      Left            =   1155
      TabIndex        =   2
      Top             =   210
      Width           =   2745
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [AboutBox] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [AboutBox] [event-tail] ff0  (raw, not a design property)
' [AboutBox] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [BTN_OK] [event-tail] ff8 01150000000000000000391500000000 (raw, not a design property)
' [Image1] [event-tail] ff0  (raw, not a design property)
' [Line1] [event-tail] ff0  (raw, not a design property)
' [Line1] [duplicate-suppressed] X1 = 1080   ' [inferred: line endpoints] (same property already emitted)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [LAB_1] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [LAB_2] [event-tail] ff0  (raw, not a design property)

Sub BTN_OK_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_001c.method_16()  ' @0x2¡Fmethod_16 ±À©w Hide¡]Tier B ¦WºÙ¡^
End Sub

Sub BTN_OK_KeyPress(KeyAscii As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 5¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    Call BTN_OK_Click()  ' @0x28
End Sub

