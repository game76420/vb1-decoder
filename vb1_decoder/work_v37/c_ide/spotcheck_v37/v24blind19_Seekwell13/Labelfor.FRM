VERSION 2.00
Begin Form Labelform
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   3
   Caption         =   "Labels"
   ClientHeight    =   6270
   ClientLeft      =   1785
   ClientTop       =   2235
   ClientWidth     =   9000
   ClipControls    =   0   'False
   DrawWidth       =   10
   Height          =   6270
   HelpContextID   =   1301
   Icon            =   Labelfor.FRX:0000
   Left            =   1785
   LinkTopic       =   "Form1"
   MDIChild        =   -1   'True
   ScaleMode       =   1
   Top             =   2235
   Width           =   9000
   Begin Frame Dimensionpanel
      BackColor       =   &H00FFFFFF&
      Caption         =   "Dimensions"
      Height          =   2985
      Left            =   6000
      TabIndex        =   28
      Top             =   3090
      Width           =   2895
      Begin Shape Shape3
         BorderStyle     =   3
         Height          =   195
         Left            =   660
         Top             =   720
         Width           =   435
      End
      Begin Shape Shape2
         BackColor       =   &H00808000&
         Height          =   375
         Index           =   0
         Left            =   480
         Top             =   600
         Width           =   660
      End
      Begin Shape Shape2
         BackColor       =   &H00808000&
         Height          =   375
         Index           =   1
         Left            =   1200
         Top             =   600
         Width           =   660
      End
      Begin Shape Shape2
         BackColor       =   &H00808000&
         Height          =   375
         Index           =   2
         Left            =   1920
         Top             =   600
         Width           =   660
      End
      Begin Shape Shape2
         BackColor       =   &H00808000&
         Height          =   375
         Index           =   3
         Left            =   480
         Top             =   1020
         Width           =   660
      End
      Begin Shape Shape2
         Height          =   375
         Index           =   4
         Left            =   1200
         Top             =   1020
         Width           =   660
      End
      Begin Shape Shape2
         Height          =   375
         Index           =   5
         Left            =   1920
         Top             =   1020
         Width           =   660
      End
      Begin Shape Shape2
         BackColor       =   &H00808000&
         Height          =   375
         Index           =   6
         Left            =   480
         Top             =   1440
         Width           =   660
      End
      Begin Shape Shape2
         Height          =   375
         Index           =   7
         Left            =   1200
         Top             =   1440
         Width           =   660
      End
      Begin Shape Shape2
         Height          =   375
         Index           =   8
         Left            =   1920
         Top             =   1440
         Width           =   660
      End
      Begin Shape Shape2
         BackColor       =   &H00808000&
         Height          =   375
         Index           =   9
         Left            =   480
         Top             =   1860
         Width           =   660
      End
      Begin Shape Shape2
         Height          =   375
         Index           =   10
         Left            =   1200
         Top             =   1860
         Width           =   660
      End
      Begin Shape Shape2
         Height          =   375
         Index           =   11
         Left            =   1920
         Top             =   1860
         Width           =   660
      End
      Begin Shape Shape2
         BackColor       =   &H00808000&
         Height          =   375
         Index           =   12
         Left            =   480
         Top             =   2280
         Width           =   660
      End
      Begin Shape Shape2
         Height          =   375
         Index           =   13
         Left            =   1200
         Top             =   2280
         Width           =   660
      End
      Begin Shape Shape2
         Height          =   375
         Index           =   14
         Left            =   1920
         Top             =   2280
         Width           =   660
      End
      Begin Shape Shape4
         BorderStyle     =   0
         FillStyle       =   0
         Height          =   135
         Left            =   1020
         Top             =   30
         Visible         =   0   'False
         Width           =   1095
      End
      Begin Shape Shape1
         BackColor       =   &H0080FFFF&
         BackStyle       =   1
         Height          =   2535
         Left            =   120
         Top             =   300
         Width           =   2595
      End
   End
   Begin Frame Frame2
      BackColor       =   &H00FFFFFF&
      Caption         =   "Options"
      Height          =   1035
      Left            =   180
      TabIndex        =   25
      Top             =   1980
      Width           =   2475
      Begin CheckBox compressbox
         BackColor       =   &H00FFFFFF&
         Caption         =   "&Line Compression"
         Height          =   255
         Left            =   180
         TabIndex        =   27
         Top             =   660
         Value           =   1
         Width           =   1875
      End
      Begin CheckBox Wordwrapbox
         BackColor       =   &H00FFFFFF&
         Caption         =   "&Wordwrap"
         Height          =   255
         Left            =   180
         TabIndex        =   26
         Top             =   300
         Value           =   1
         Width           =   1635
      End
   End
   Begin Frame Frame1
      BackColor       =   &H00FFFFFF&
      Caption         =   "Standards"
      Height          =   855
      Left            =   180
      TabIndex        =   22
      Top             =   960
      Width           =   2475
      Begin OptionButton Measurebox
         BackColor       =   &H00FFFFFF&
         Caption         =   "&Millimeters"
         Height          =   255
         Index           =   1
         Left            =   240
         TabIndex        =   24
         Top             =   540
         Width           =   1335
      End
      Begin OptionButton Measurebox
         BackColor       =   &H00FFFFFF&
         Caption         =   "&Inch"
         Height          =   255
         Index           =   0
         Left            =   240
         TabIndex        =   23
         Top             =   300
         Value           =   -1   'True
         Width           =   1335
      End
   End
   Begin CommandButton Thebutton
      Caption         =   "&Close"
      Height          =   435
      Index           =   2
      Left            =   120
      TabIndex        =   21
      Top             =   60
      Width           =   795
   End
   Begin CommandButton Thebutton
      Caption         =   "C&lear"
      Height          =   435
      Index           =   1
      Left            =   900
      TabIndex        =   20
      Top             =   60
      Width           =   795
   End
   Begin CommandButton Thebutton
      Caption         =   "View/&Print"
      Height          =   435
      Index           =   0
      Left            =   1680
      TabIndex        =   19
      Top             =   60
      Width           =   1095
   End
   Begin PictureBox Sample
      BackColor       =   &H00FFFFFF&
      ClipControls    =   0   'False
      DrawWidth       =   2
      Height          =   2835
      Left            =   2940
      ScaleMode       =   1
      TabIndex        =   1
      Top             =   60
      Width           =   5955
   End
   Begin CommonDialog dialogcontrol
      Height          =   30
      Left            =   2640
      Top             =   660
      Width           =   30
   End
   Begin TextBox Field
      BackColor       =   &H00FFFFFF&
      Height          =   312
      Index           =   7
      Left            =   1920
      TabIndex        =   16
      Top             =   5640
      Width           =   732
   End
   Begin TextBox Field
      BackColor       =   &H00FFFFFF&
      Height          =   312
      Index           =   6
      Left            =   1920
      TabIndex        =   14
      Top             =   5280
      Width           =   732
   End
   Begin TextBox Field
      BackColor       =   &H00FFFFFF&
      Height          =   312
      Index           =   5
      Left            =   1920
      TabIndex        =   12
      Top             =   4920
      Width           =   732
   End
   Begin TextBox Field
      BackColor       =   &H00FFFFFF&
      Height          =   312
      Index           =   4
      Left            =   1920
      TabIndex        =   10
      Top             =   4560
      Width           =   732
   End
   Begin TextBox Field
      BackColor       =   &H00FFFFFF&
      Height          =   312
      Index           =   3
      Left            =   1920
      TabIndex        =   8
      Top             =   4200
      Width           =   732
   End
   Begin TextBox Field
      BackColor       =   &H00FFFFFF&
      Height          =   312
      Index           =   2
      Left            =   1920
      TabIndex        =   6
      Top             =   3840
      Width           =   732
   End
   Begin TextBox Field
      BackColor       =   &H00FFFFFF&
      Height          =   312
      Index           =   1
      Left            =   1920
      TabIndex        =   4
      Top             =   3480
      Width           =   732
   End
   Begin TextBox Field
      BackColor       =   &H00FFFFFF&
      Height          =   312
      Index           =   0
      Left            =   1920
      TabIndex        =   2
      Top             =   3120
      Width           =   732
   End
   Begin TextBox Labelformatbox
      BackColor       =   &H00FFFFFF&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   2895
      Left            =   2940
      MultiLine       =   -1   'True
      ScrollBars      =   3
      TabIndex        =   0
      Top             =   3180
      Width           =   5955
   End
   Begin Label Label2
      BackStyle       =   0
      Caption         =   "Merge Fields"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   2940
      TabIndex        =   18
      Top             =   2940
      Width           =   2055
   End
   Begin Label Label1
      Alignment       =   1
      BackStyle       =   0
      Caption         =   "Number of rows"
      Height          =   255
      Index           =   7
      Left            =   360
      TabIndex        =   17
      Top             =   5700
      Width           =   1455
   End
   Begin Label Label1
      Alignment       =   1
      BackStyle       =   0
      Caption         =   "Number of columns"
      Height          =   255
      Index           =   6
      Left            =   120
      TabIndex        =   15
      Top             =   5340
      Width           =   1695
   End
   Begin Label Label1
      Alignment       =   1
      BackStyle       =   0
      Caption         =   "Label height"
      Height          =   255
      Index           =   5
      Left            =   360
      TabIndex        =   13
      Top             =   4980
      Width           =   1455
   End
   Begin Label Label1
      Alignment       =   1
      BackStyle       =   0
      Caption         =   "Label width"
      Height          =   255
      Index           =   4
      Left            =   360
      TabIndex        =   11
      Top             =   4620
      Width           =   1455
   End
   Begin Label Label1
      Alignment       =   1
      BackStyle       =   0
      Caption         =   "Label top margin"
      Height          =   255
      Index           =   3
      Left            =   180
      TabIndex        =   9
      Top             =   4260
      Width           =   1635
   End
   Begin Label Label1
      Alignment       =   1
      BackStyle       =   0
      Caption         =   "Label left margin"
      Height          =   255
      Index           =   2
      Left            =   240
      TabIndex        =   7
      Top             =   3900
      Width           =   1575
   End
   Begin Label Label1
      Alignment       =   1
      BackStyle       =   0
      Caption         =   "Sheet top margin"
      Height          =   255
      Index           =   1
      Left            =   300
      TabIndex        =   5
      Top             =   3540
      Width           =   1515
   End
   Begin Label Label1
      Alignment       =   1
      BackStyle       =   0
      Caption         =   "Sheet left margin"
      Height          =   255
      Index           =   0
      Left            =   240
      TabIndex        =   3
      Top             =   3180
      Width           =   1575
   End
   Begin Menu filemenu
      Caption         =   "&File"
      Begin Menu fileopenmenu
         Caption         =   "&Open"
      End
      Begin Menu filesaveasmenu
         Caption         =   "Save &As"
      End
      Begin Menu printsubmenu
         Caption         =   "&Print Labels"
         Shortcut        =   ^P   ' [Ctrl+P]
      End
      Begin Menu dash
         Caption         =   "-"
      End
      Begin Menu exitmenu
         Caption         =   "&Close"
      End
   End
   Begin Menu mnuEdit
      Caption         =   "&Edit"
      Begin Menu mnuUndo
         Caption         =   "&Undo"
         Shortcut        =   ^Z   ' [Ctrl+Z]
      End
      Begin Menu dash21
         Caption         =   "-"
      End
      Begin Menu mnuCut
         Caption         =   "Cu&t"
         Shortcut        =   ^X   ' [Ctrl+X]
      End
      Begin Menu mnuCopy
         Caption         =   "&Copy"
         Shortcut        =   ^C   ' [Ctrl+C]
      End
      Begin Menu mnuPaste
         Caption         =   "&Paste"
         Shortcut        =   ^V   ' [Ctrl+V]
      End
      Begin Menu dash71
         Caption         =   "-"
      End
      Begin Menu mnuClear
         Caption         =   "&Clear Screen"
      End
   End
   Begin Menu mnuLabelsize
      Caption         =   "&Labelsize"
      Begin Menu mnusmall
         Caption         =   "&Small ½"" x 1¾"" (4 columns, 20 rows)"
      End
      Begin Menu mnuMedium
         Caption         =   "&Medium 1"" x 2.625"" (3 columns, 10 rows)"
      End
      Begin Menu mnuLarge
         Caption         =   "&Large 3 1/3"" x 4"" (2 columns, 3 rows)"
      End
   End
   Begin Menu fontsubmenu
      Caption         =   "&Fonts"
   End
   Begin Menu helpmenu
      Caption         =   "&Help"
      Begin Menu helpsubmenu
         Caption         =   "Online &Help"
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Labelform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Labelform] [event-tail] ff23 00000000000000000000000051080000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Labelform] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Dimensionpanel] [event-tail] ff0  (raw, not a design property)
' [Shape3] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape4] [event-tail] ff0  (raw, not a design property)
' [Shape1] [event-tail] ff0  (raw, not a design property)
' [Frame2] [event-tail] ff0  (raw, not a design property)
' [compressbox] [event-tail] ff0  (raw, not a design property)
' [Wordwrapbox] [event-tail] ff0  (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Measurebox] [event-tail] ff12 c10800000000000000000000000000000000000000000000 (raw, not a design property)
' [Measurebox] [event-tail] ff12 c10800000000000000000000000000000000000000000000 (raw, not a design property)
' [Thebutton] [event-tail] ff11 410c0000000000000000000000000000000000000000 (raw, not a design property)
' [Thebutton] [event-tail] ff11 410c0000000000000000000000000000000000000000 (raw, not a design property)
' [Thebutton] [event-tail] ff11 410c0000000000000000000000000000000000000000 (raw, not a design property)
' [Sample] [event-tail] ff0  (raw, not a design property)
' [Sample] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [dialogcontrol] [VBX class CommonDialog: requires the original .VBX; class name inferred from stream]
' [dialogcontrol] [event-tail] ff0  (raw, not a design property)
' [Field] [event-tail] ff17 c9060000000001070000390700000000000000007107000000000000000000000000 (raw, not a design property)
' [Field] [event-tail] ff17 c9060000000001070000390700000000000000007107000000000000000000000000 (raw, not a design property)
' [Field] [event-tail] ff17 c9060000000001070000390700000000000000007107000000000000000000000000 (raw, not a design property)
' [Field] [event-tail] ff17 c9060000000001070000390700000000000000007107000000000000000000000000 (raw, not a design property)
' [Field] [event-tail] ff17 c9060000000001070000390700000000000000007107000000000000000000000000 (raw, not a design property)
' [Field] [event-tail] ff17 c9060000000001070000390700000000000000007107000000000000000000000000 (raw, not a design property)
' [Field] [event-tail] ff17 c9060000000001070000390700000000000000007107000000000000000000000000 (raw, not a design property)
' [Field] [event-tail] ff17 c9060000000001070000390700000000000000007107000000000000000000000000 (raw, not a design property)
' [Labelformatbox] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [filemenu] [event-tail] ff0  (raw, not a design property)
' [filemenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [fileopenmenu] [event-tail] ff1 a907 (raw, not a design property)
' [filesaveasmenu] [event-tail] ff1 e107 (raw, not a design property)
' [printsubmenu] [event-tail] ff1 090c (raw, not a design property)
' [printsubmenu] [structural] prop_8 = 16 (Shortcut code, encoded as Shortcut line below)
' [dash] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [exitmenu] [event-tail] ff1 9106 (raw, not a design property)
' [mnuEdit] [event-tail] ff1 a109 (raw, not a design property)
' [mnuEdit] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuUndo] [event-tail] ff1 b90a (raw, not a design property)
' [mnuUndo] [structural] prop_8 = 26 (Shortcut code, encoded as Shortcut line below)
' [dash21] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuCut] [event-tail] ff1 6909 (raw, not a design property)
' [mnuCut] [structural] prop_8 = 24 (Shortcut code, encoded as Shortcut line below)
' [mnuCopy] [event-tail] ff1 3109 (raw, not a design property)
' [mnuCopy] [structural] prop_8 = 3 (Shortcut code, encoded as Shortcut line below)
' [mnuPaste] [event-tail] ff1 490a (raw, not a design property)
' [mnuPaste] [structural] prop_8 = 22 (Shortcut code, encoded as Shortcut line below)
' [dash71] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuClear] [event-tail] ff1 f908 (raw, not a design property)
' [mnuLabelsize] [event-tail] ff0  (raw, not a design property)
' [mnuLabelsize] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnusmall] [event-tail] ff1 810a (raw, not a design property)
' [mnuMedium] [event-tail] ff1 110a (raw, not a design property)
' [mnuLarge] [event-tail] ff1 d909 (raw, not a design property)
' [fontsubmenu] [event-tail] ff1 1908 (raw, not a design property)
' [helpmenu] [event-tail] ff0  (raw, not a design property)
' [helpmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [helpsubmenu] [event-tail] ff1 8908 (raw, not a design property)

Sub exitmenu_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_00a2.method_vt30()  ' @0x2¡Fvtable offset 0x30 method¡A¦WºÙ¥¼©w
End Sub

Sub Field_Change(ByVal Index As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((var_seg6_009e = 1)) Then  ' @0x12
    End If
End Sub

Sub Field_GotFocus(ByVal Index As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg6_00aa(local_00a6).prop_19 = (0)  ' @0x32
    var_seg6_00aa(local_00a6).prop_1a = Len(var_seg6_00aa(local_00a6))  ' @0x48
    If ((local_00a6 = 0)) = False Then GoTo @0xde  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x6c
    var_seg6_00b0.prop_04 = 120  ' @0x7a
    var_seg6_00b0.prop_05 = 810  ' @0x8a
    var_seg6_00b0.prop_07 = 48  ' @0x9a
    var_seg6_00b0.prop_06 = 372  ' @0xaa
    var_seg6_00b0.prop_0f = QBColor(12)  ' @0xba
    var_seg6_00b0.prop_08 = -1  ' @0xcc
    GoTo Label_0342  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xda
    If ((local_00a6 = 1)) = False Then GoTo @0x150  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    var_seg6_00b0.prop_04 = 810  ' @0xec
    var_seg6_00b0.prop_05 = 282  ' @0xfc
    var_seg6_00b0.prop_07 = 330  ' @0x10c
    var_seg6_00b0.prop_06 = 48  ' @0x11c
    var_seg6_00b0.prop_0f = QBColor(12)  ' @0x12c
    var_seg6_00b0.prop_08 = -1  ' @0x13e
    GoTo Label_0342  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x14c
    If ((local_00a6 = 2)) = False Then GoTo @0x1c2  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    var_seg6_00b0.prop_04 = 480  ' @0x15e
    var_seg6_00b0.prop_05 = 810  ' @0x16e
    var_seg6_00b0.prop_07 = 48  ' @0x17e
    var_seg6_00b0.prop_06 = 192  ' @0x18e
    var_seg6_00b0.prop_0f = QBColor(12)  ' @0x19e
    var_seg6_00b0.prop_08 = -1  ' @0x1b0
    GoTo Label_0342  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x1be
    If ((local_00a6 = 3)) = False Then GoTo @0x234  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    var_seg6_00b0.prop_04 = 810  ' @0x1d0
    var_seg6_00b0.prop_05 = 612  ' @0x1e0
    var_seg6_00b0.prop_07 = 132  ' @0x1f0
    var_seg6_00b0.prop_06 = 48  ' @0x200
    var_seg6_00b0.prop_0f = QBColor(12)  ' @0x210
    var_seg6_00b0.prop_08 = -1  ' @0x222
    GoTo Label_0342  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x230
    If ((local_00a6 = 4)) = False Then GoTo @0x2a6  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    var_seg6_00b0.prop_04 = 480  ' @0x242
    var_seg6_00b0.prop_05 = 792  ' @0x252
    var_seg6_00b0.prop_07 = 48  ' @0x262
    var_seg6_00b0.prop_06 = 732  ' @0x272
    var_seg6_00b0.prop_0f = QBColor(12)  ' @0x282
    var_seg6_00b0.prop_08 = -1  ' @0x294
    GoTo Label_0342  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x2a2
    If ((local_00a6 = 5)) = False Then GoTo @0x318  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    var_seg6_00b0.prop_04 = 792  ' @0x2b4
    var_seg6_00b0.prop_05 = 600  ' @0x2c4
    var_seg6_00b0.prop_07 = 432  ' @0x2d4
    var_seg6_00b0.prop_06 = 48  ' @0x2e4
    var_seg6_00b0.prop_0f = QBColor(12)  ' @0x2f4
    var_seg6_00b0.prop_08 = -1  ' @0x306
    GoTo Label_0342  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x314
    If (((local_00a6 = 6) Or (local_00a6 = 7))) = False Then GoTo Label_0342  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    var_seg6_00b0.prop_08 = (0)  ' @0x330
    Label_0342:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If (((local_00a6 = 4) Or (local_00a6 = 5))) Then  ' @0x342
        var_seg6_00b6.prop_00 = "Dimensions (including space)"  ' @0x35a
    Else
        var_seg6_00b6.prop_00 = "Dimensions"  ' @0x392
    End If
    var_seg6_00b6.prop_0a = -1  ' @0x3b6
End Sub

Sub Field_KeyPress(ByVal Index As Integer, KeyAscii As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 5¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((local_00bc = 13)) = False Then GoTo @0x3fc  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x3cc
    local_00bc = 0  ' @0x3dc
    SendKeys "{tab}", 0  ' @0x3e4
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x3f8
    If (((local_00bc < 48) Or (local_00bc > 57))) = False Then GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    If (((local_00bc <> 8) And (local_00bc <> 46))) Then  ' @0x418
        local_00bc = 0  ' @0x432
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Field_LostFocus(ByVal Index As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg6_00b0.prop_08 = (0)  ' @0x44a
    var_seg6_00b6.prop_0a = (0)  ' @0x458
End Sub

Sub fileopenmenu_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg6_00c2.prop_1a = -1  ' @0x46e
    On Error Resume Next  ' @0x47c
    On Error GoTo @0x70c  ' @0x482
    var_seg6_00c2.prop_0b = (0)  ' @0x488
    var_seg6_00c2.prop_06 = "Label Formats (*.lbl)|*.lbl"  ' @0x496
    var_seg6_00c2.prop_09 = global_00c8.prop_02  ' @0x4c6
    var_seg6_00c2.prop_07 = 1  ' @0x4d8
    local_00ca = FreeFile()  ' @0x4e6
    Open var_seg6_00c2.prop_03 For mode_1 As #local_00ca  ' @0x4f0
    var_seg6_00d0 = ""  ' @0x506
    For var_seg6_00d4 = (0) To 99  ' @0x518
        If (file_eof_id91(local_00ca)) Then  ' @0x52e
            GoTo Label_06fe  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x53c
        End If
        Input #file, var_seg6_00d8  ' @0x546
        If ((local_00d4 < 8)) = False Then GoTo @0x57e  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x55a
        var_seg6_00aa(local_00d4) = local_00d8  ' @0x56a
        GoTo Label_06f2  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x57a
        If ((local_00d4 = 8)) = False Then GoTo @0x5fc  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        If ((local_00d8 = (0))) Then  ' @0x58e
            var_seg6_00de((0)).prop_13 = (0)  ' @0x59e
            var_seg6_00de(1).prop_13 = -1  ' @0x5b2
        Else
            var_seg6_00de((0)).prop_13 = -1  ' @0x5cc
            var_seg6_00de(1).prop_13 = (0)  ' @0x5e0
        End If
        GoTo Label_06f2  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x5f8
        If ((local_00d4 = 9)) = False Then GoTo @0x624  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg6_00e4.prop_13 = Val(local_00d8)  ' @0x60c
        GoTo Label_06f2  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x620
        If ((local_00d4 = 10)) = False Then GoTo @0x64c  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg6_00ea.prop_13 = Val(local_00d8)  ' @0x634
        GoTo Label_06f2  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x648
        If ((local_00d4 = 11)) = False Then GoTo @0x670  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg6_00c2.prop_0f = local_00d8  ' @0x65e
        GoTo Label_06f2  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x66c
        If ((local_00d4 = 12)) = False Then GoTo @0x69a  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg6_00c2.prop_0e = Val(local_00d8)  ' @0x682
        GoTo Label_06f2  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x696
        If ((local_00d4 = 13)) = False Then GoTo @0x6ba  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        local_00ee = local_00d8  ' @0x6ac
        GoTo Label_06f2  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x6b6
        If ((local_00d4 > 13)) = False Then GoTo Label_06f2  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        local_00ee = (((local_00ee & Chr$(13)) & Chr$(10)) & local_00d8)  ' @0x6cc
    Next var_seg6_00d4  ' @0x6f2
    Label_06fe:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    var_seg6_00d0 = local_00ee  ' @0x6fe
    Close  ' @0x708
End Sub

Sub filesaveasmenu_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg6_00c2.prop_1a = -1  ' @0x722
    On Error GoTo @0x9d6  ' @0x730
    var_seg6_00c2.prop_0b = (0)  ' @0x736
    var_seg6_00c2.prop_06 = "Label Formats (*.lbl)|*.lbl"  ' @0x744
    var_seg6_00c2.prop_09 = global_00c8.prop_02  ' @0x774
    var_seg6_00c2.prop_07 = 2  ' @0x786
    local_00f2 = InStr(var_seg6_00c2.prop_03, ".")  ' @0x794
    If ((local_00f2 = (0))) Then  ' @0x7b0
        var_seg6_00c2.prop_03 = (var_seg6_00c2.prop_03 & ".lbl")  ' @0x7c0
    End If
    On Error GoTo @0xfffe  ' @0x7e8
    local_00f6 = Dir$(var_seg6_00c2.prop_03)  ' @0x7ee
    If ((Err = 0)) Then  ' @0x802
        If ((MsgBox("File already exists.  OK to overwrite?", 36, "Save As") = 7)) Then  ' @0x80e
            Close  ' @0x860
            GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x866
        Else
            Close  ' @0x872
        End If
    End If
    Err = 0  ' @0x880
    On Error GoTo @0x9d6  ' @0x886
    local_00fa = FreeFile()  ' @0x88c
    Open var_seg6_00c2.prop_03 For mode_2 As #local_00fa  ' @0x896
    For var_seg6_00fe = (0) To 7  ' @0x8ac
        local_0102 = (((local_0102 & var_seg6_00aa(local_00fe)) & Chr$(13)) & Chr$(10))  ' @0x8c0
    Next var_seg6_00fe  ' @0x8e8
    local_0102 = (((local_0102 & var_seg6_00de((0))) & Chr$(13)) & Chr$(10))  ' @0x8f4
    local_0102 = (((local_0102 & var_seg6_00e4) & Chr$(13)) & Chr$(10))  ' @0x91c
    local_0102 = (((local_0102 & var_seg6_00ea) & Chr$(13)) & Chr$(10))  ' @0x93e
    local_0102 = (((local_0102 & var_seg6_00c2.prop_0f) & Chr$(13)) & Chr$(10))  ' @0x960
    local_0102 = (((local_0102 & var_seg6_00c2.prop_0e) & Chr$(13)) & Chr$(10))  ' @0x986
    local_0102 = (local_0102 & var_seg6_00d0)  ' @0x9ac
    print_file.Print local_0102  ' @0x9bc
    Close  ' @0x9d2
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub fontsubmenu_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg6_00c2.prop_1a = -1  ' @0x9ec
    On Error GoTo @0xa1e  ' @0x9fa
    var_seg6_00c2.prop_0b = 2  ' @0xa00
    var_seg6_00c2.prop_07 = 4  ' @0xa12
End Sub

Sub Form_Load()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg6_0108 = 36  ' @0xa34
    var_seg6_010e = 36  ' @0xa40
    var_seg6_00c2.prop_0f = "Arial"  ' @0xa4c
    var_seg6_00c2.prop_0e = 10  ' @0xa66
    local_0112 = Labelform_Proc29()  ' @0xa74¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xce8
    var_seg6_009e = 1  ' @0xa82
    If ((local_0112 <> "error")) Then  ' @0xa8a
        var_seg6_002e = Val(local_0112)  ' @0xaa6
        local_0116 = (var_seg6_002e + 1)  ' @0xab6
    End If
    var_seg6_00d0 = ""  ' @0xaca
    For var_seg6_011a = (0) To (global_0120.ctl_7.prop_18 - 1)  ' @0xadc
        If (((var_seg6_002e - 2) = local_011a)) = False Then GoTo @0xb4c  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xafe
        var_seg6_00d0 = (((var_seg6_00d0 & "[") & (local_011a + 1)) & "], ")  ' @0xb14
        GoTo Label_0be6  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xb48
        If (((var_seg6_002e - 1) = local_011a)) = False Then GoTo Label_0b9e  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg6_00d0 = (((var_seg6_00d0 & "[") & (local_011a + 1)) & "]    ")  ' @0xb62
        GoTo Label_0be6  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0xb98
        Label_0b9e:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        var_seg6_00d0 = (((((var_seg6_00d0 & "[") & (local_011a + 1)) & "]") & Chr$(13)) & Chr$(10))  ' @0xb9e
    Next var_seg6_011a  ' @0xbe6
    On Error GoTo @0xea4  ' @0xbf2
    local_0122 = FreeFile()  ' @0xbf8
    local_0126 = (global_00c8.prop_02 & "\Label.lbl")  ' @0xc02
    Open local_0126 For mode_1 As #local_0122  ' @0xc28
    For var_seg6_011a = (0) To 15  ' @0xc3a
        If (file_eof_id91(local_0122)) Then  ' @0xc50
            GoTo Label_0dc8  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0xc5e
        End If
        Input #file, var_seg6_012a  ' @0xc68
        If ((local_011a < 8)) = False Then GoTo @0xca0  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xc7c
        var_seg6_00aa(local_011a) = local_012a  ' @0xc8c
        GoTo Label_0dbc  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xc9c
        If ((local_011a = 8)) = False Then GoTo @0xd1e  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        If ((local_012a = (0))) Then  ' @0xcb0
            var_seg6_00de((0)).prop_13 = (0)  ' @0xcc0
            var_seg6_00de(1).prop_13 = -1  ' @0xcd4
        Else
            var_seg6_00de((0)).prop_13 = -1  ' @0xcee
            var_seg6_00de(1).prop_13 = (0)  ' @0xd02
        End If
        GoTo Label_0dbc  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xd1a
        If ((local_011a = 9)) = False Then GoTo @0xd46  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg6_00e4.prop_13 = Val(local_012a)  ' @0xd2e
        GoTo Label_0dbc  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xd42
        If ((local_011a = 10)) = False Then GoTo @0xd6e  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg6_00ea.prop_13 = Val(local_012a)  ' @0xd56
        GoTo Label_0dbc  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xd6a
        If ((local_011a = 11)) = False Then GoTo @0xd92  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg6_00c2.prop_0f = local_012a  ' @0xd80
        GoTo Label_0dbc  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xd8e
        If ((local_011a = 12)) = False Then GoTo Label_0dbc  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg6_00c2.prop_0e = Val(local_012a)  ' @0xda4
    Next var_seg6_011a  ' @0xdbc
    Label_0dc8:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    Close  ' @0xdc8
    If ((var_seg6_00de((0)).prop_13 = -1)) Then  ' @0xdce
        local_012e = 1440  ' @0xde8
    Else
        local_012e = 57.6#  ' @0xdfa
    End If
    If ((var_seg6_00aa(4) = (0))) Then  ' @0xe10
        local_0132 = 360  ' @0xe26
    Else
        local_0132 = (var_seg6_00aa(4) * local_012e)  ' @0xe38
    End If
    If ((var_seg6_00aa(5) = (0))) Then  ' @0xe52
        local_0132 = 360  ' @0xe68
    Else
        local_0132 = (var_seg6_00aa(5) * local_012e)  ' @0xe7a
    End If
    var_seg6_00b6.prop_03 = 12632256  ' @0xe94
End Sub

Sub helpsubmenu_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    SendKeys "{F1}", 0  ' @0xeba
End Sub

Sub Measurebox_Click(ByVal Index As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]OptionButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((var_seg6_009e = 1)) Then  ' @0xed6
        var_seg6_009e = 0  ' @0xee4
    Else
        If ((var_seg6_00de((0)).prop_13 = -1)) Then  ' @0xef6
            local_0138 = 1440  ' @0xf10
        Else
            local_0138 = 57.6#  ' @0xf22
        End If
        If ((Val(var_seg6_00aa(4)) = 0#)) Then  ' @0xf38
            local_013c = 360  ' @0xf52
        Else
            local_013c = (var_seg6_00aa(4) * local_0138)  ' @0xf64
        End If
        If ((Val(var_seg6_00aa(5)) = 0#)) Then  ' @0xf7e
            local_013c = 360  ' @0xf98
        Else
            local_013c = (var_seg6_00aa(5) * local_0138)  ' @0xfaa
        End If
    End If
End Sub

Sub mnuClear_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    For var_seg6_0140 = (0) To 7  ' @0xfcc
        var_seg6_00aa(local_0140) = ""  ' @0xfe0
    Next var_seg6_0140  ' @0xff8
    var_seg6_00d0 = ""  ' @0x1004
    var_seg6_0146.method_vt28()  ' @0x1016
End Sub

Sub mnuCopy_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    On Error GoTo @0xfffe  ' @0x1028
    global_014c.method_12()  ' @0x102e¡Fmethod_12 ±À©w Clear¡]Tier B ¦WºÙ¡^
    global_014c.method_10(var_seg6_0150.prop_01)  ' @0x104c
End Sub

Sub mnuCut_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    On Error GoTo @0xfffe  ' @0x1082
    global_014c.method_12()  ' @0x1088¡Fmethod_12 ±À©w Clear¡]Tier B ¦WºÙ¡^
    global_014c.method_10(var_seg6_0150.prop_01)  ' @0x10a6
    var_seg6_0150 = ""  ' @0x10d4
End Sub

Sub mnuEdit_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    On Error GoTo @0xfffe  ' @0x10f2
    If ((global_014c.method_8() <> "")) Then  ' @0x10f8¡Fmethod id ­ì©l½s½X 0xc008
        var_seg6_0156.prop_05 = -1  ' @0x112a
    Else
        var_seg6_0156.prop_05 = (0)  ' @0x113e
    End If
    If ((var_seg6_0150.prop_01 = "")) Then  ' @0x1150
        var_seg6_015c.prop_05 = (0)  ' @0x116c
        var_seg6_0162.prop_05 = (0)  ' @0x117a
    Else
        var_seg6_015c.prop_05 = -1  ' @0x118e
        var_seg6_0162.prop_05 = -1  ' @0x119c
    End If
    If ((sendmessage(var_seg6_0150.prop_02, var_seg6_0166, 0, 0) <> 0)) Then  ' @0x11ae¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x108
        var_seg6_016c.prop_05 = -1  ' @0x11dc
    Else
        var_seg6_016c.prop_05 = (0)  ' @0x11f0
    End If
End Sub

Sub mnuLarge_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg6_00de((0)).prop_13 = -1  ' @0x120a
    var_seg6_00de(1).prop_13 = (0)  ' @0x121e
    var_seg6_00e4.prop_13 = 1  ' @0x1232
    var_seg6_00ea.prop_13 = 1  ' @0x1240
    var_seg6_00aa((0)) = 0.25#  ' @0x124e
    var_seg6_00aa(1) = 0.5#  ' @0x1266
    var_seg6_00aa(2) = 0.25#  ' @0x127e
    var_seg6_00aa(3) = (0)  ' @0x1296
    var_seg6_00aa(4) = 4.1875#  ' @0x12a6
    var_seg6_00aa(5) = 3.333#  ' @0x12be
    var_seg6_00aa(6) = 2  ' @0x12d6
    var_seg6_00aa(7) = 3  ' @0x12e6
    var_seg6_0146.method_vt28()  ' @0x12f6
End Sub

Sub mnuMedium_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg6_00de((0)).prop_13 = -1  ' @0x1308
    var_seg6_00de(1).prop_13 = (0)  ' @0x131c
    var_seg6_00e4.prop_13 = 1  ' @0x1330
    var_seg6_00ea.prop_13 = 1  ' @0x133e
    var_seg6_00aa((0)) = 0.25#  ' @0x134c
    var_seg6_00aa(1) = 0.5#  ' @0x1364
    var_seg6_00aa(2) = 0.125#  ' @0x137c
    var_seg6_00aa(3) = (0)  ' @0x1394
    var_seg6_00aa(4) = 2.782#  ' @0x13a4
    var_seg6_00aa(5) = 1  ' @0x13bc
    var_seg6_00aa(6) = 3  ' @0x13cc
    var_seg6_00aa(7) = 10  ' @0x13dc
    var_seg6_0146.method_vt28()  ' @0x13ec
End Sub

Sub mnuPaste_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    On Error GoTo @0xfffe  ' @0x13fe
    var_seg6_0150 = global_014c.method_8()  ' @0x1404¡Fmethod id ­ì©l½s½X 0xc008
End Sub

Sub mnusmall_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg6_00de((0)).prop_13 = -1  ' @0x1438
    var_seg6_00de(1).prop_13 = (0)  ' @0x144c
    var_seg6_00e4.prop_13 = 1  ' @0x1460
    var_seg6_00ea.prop_13 = 1  ' @0x146e
    var_seg6_00aa((0)) = 0.281#  ' @0x147c
    var_seg6_00aa(1) = 0.5#  ' @0x1494
    var_seg6_00aa(2) = 0.0625#  ' @0x14ac
    var_seg6_00aa(3) = (0)  ' @0x14c4
    var_seg6_00aa(4) = 2.062#  ' @0x14d4
    var_seg6_00aa(5) = 0.5#  ' @0x14ec
    var_seg6_00aa(6) = 4  ' @0x1504
    var_seg6_00aa(7) = 20  ' @0x1514
    var_seg6_0146.method_vt28()  ' @0x1526
End Sub

Sub mnuUndo_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    On Error GoTo @0xfffe  ' @0x1538
    local_0172 = sendmessage(var_seg6_0150.prop_02, var_seg6_0170, 0, 0)  ' @0x153e¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x108
End Sub

Function Labelform_Proc20(ByVal arg1 As Variant) As String  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_017a = LTrim$(local_017a)  ' @0x1570
    local_017e = 54  ' @0x1582
    If ((var_seg6_0146.prop_15 = (0))) Then  ' @0x158e
        local_0182 = 180  ' @0x15a2
    Else
        local_0182 = (var_seg6_0146.prop_15 + 360)  ' @0x15b4
    End If
    For var_seg6_0186 = 1 To Len(local_017a)  ' @0x15ce
        local_018a = Mid$(local_017a, local_0186, 1)  ' @0x15e6
        If ((local_018a <> 0)) Then  ' @0x1602
            local_018e = (local_018e & local_018a)  ' @0x160e
            local_0192 = (local_0192 + Val(local_018a))  ' @0x161e
        End If
    Next var_seg6_0186  ' @0x1638
    local_0196 = Len(local_018e)  ' @0x1644
    If ((((local_0196 <> 5) And (local_0196 <> 9)) And (local_0196 <> 12))) Then  ' @0x1652
        local_0176 = "error"  ' @0x167c
        MsgBox "Invalid zip code.  Verify column number of zip code.", 0, -1  ' @0x1692
    Else
        local_017a = (local_018e & (10 - (local_0192 Mod 10)))  ' @0x16e2
        var_seg6_0146.prop_15 = local_0182  ' @0x1700
        var_seg6_0146.Line (0, (-180))  ' @0x170e
        var_seg6_0146.prop_14 = (var_seg6_0146.prop_14 + local_017e)  ' @0x1726
        For var_seg6_0186 = 1 To Len(local_017a)  ' @0x173e
            local_018a = Mid$(local_017a, local_0186, 1)  ' @0x1756
            If ((local_018a = (0))) Then  ' @0x1772
                local_019a = "11000"
            End If
            If ((local_018a = 1)) Then  ' @0x1796
                local_019a = "00011"
            End If
            If ((local_018a = 2)) Then  ' @0x17ba
                local_019a = "00101"
            End If
            If ((local_018a = 3)) Then  ' @0x17de
                local_019a = "00110"
            End If
            If ((local_018a = 4)) Then  ' @0x1802
                local_019a = "01001"
            End If
            If ((local_018a = 5)) Then  ' @0x1826
                local_019a = "01010"
            End If
            If ((local_018a = 6)) Then  ' @0x184a
                local_019a = "01100"
            End If
            If ((local_018a = 7)) Then  ' @0x186e
                local_019a = "10001"
            End If
            If ((local_018a = 8)) Then  ' @0x1892
                local_019a = "10010"
            End If
            If ((local_018a = 9)) Then  ' @0x18b6
                local_019a = "10100"
            End If
            For var_seg6_019e = 1 To 5  ' @0x18da
                local_018a = Mid$(local_019a, local_019e, 1)  ' @0x18ee
                If ((Val(local_018a) = 0#)) = False Then GoTo @0x192e  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x190a
                local_01a2 = 72  ' @0x191e
                GoTo Label_1952  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x192a
                If ((Val(local_018a) = 1#)) = False Then GoTo Label_1952  ' «O¯d¼ÐÅÒ¡Gunreachable_part
                local_01a2 = 180  ' @0x1942
                Label_1952:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
                var_seg6_0146.prop_15 = local_0182  ' @0x1952
                var_seg6_0146.Line (0#, (-local_01a2))  ' @0x1960
                var_seg6_0146.prop_14 = (var_seg6_0146.prop_14 + local_017e)  ' @0x197a
            Next var_seg6_019e  ' @0x1992
        Next var_seg6_0186  ' @0x199e
        var_seg6_0146.prop_15 = local_0182  ' @0x19aa
        var_seg6_0146.Line (0, (-180))  ' @0x19b8
        var_seg6_0146.prop_15 = (local_0182 - 120)  ' @0x19d0
    End If
End Function

Function Labelform_Proc21(ByVal arg1 As Variant) As String  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_01aa = LTrim$(local_01aa)  ' @0x19ee
    local_01ae = (66 - 24)  ' @0x1a00
    If ((global_01b4.prop_0d = (0))) Then  ' @0x1a12
        local_01b6 = 180  ' @0x1a26
    Else
        local_01b6 = (global_01b4.prop_0d + 360)  ' @0x1a38
    End If
    For var_seg6_01ba = 1 To Len(local_01aa)  ' @0x1a52
        local_01be = Mid$(local_01aa, local_01ba, 1)  ' @0x1a6a
        If ((local_01be <> 0)) Then  ' @0x1a86
            local_01c2 = (local_01c2 & local_01be)  ' @0x1a92
            local_01c6 = (local_01c6 + Val(local_01be))  ' @0x1aa2
        End If
    Next var_seg6_01ba  ' @0x1abc
    local_01ca = Len(local_01c2)  ' @0x1ac8
    If ((((local_01ca <> 5) And (local_01ca <> 9)) And (local_01ca <> 12))) Then  ' @0x1ad6
        local_01a6 = "error"  ' @0x1b00
    Else
        local_01ce = (10 - (local_01c6 Mod 10))  ' @0x1b20
        If ((local_01ce = 10)) Then  ' @0x1b38
            local_01ce = "0"  ' @0x1b48
        End If
        local_01aa = (local_01c2 & local_01ce)  ' @0x1b5e
        global_01b4.prop_14 = 6  ' @0x1b6e
        global_01b4.prop_16 = (0)  ' @0x1b7c
        global_01b4.prop_17 = (0)  ' @0x1b8a
        global_01b4.prop_0d = local_01b6  ' @0x1b98
        global_01b4.Line (24, (-180)) B  ' @0x1ba6
        global_01b4.prop_0c = (global_01b4.prop_0c + local_01ae)  ' @0x1bc0
        For var_seg6_01ba = 1 To Len(local_01aa)  ' @0x1bd8
            local_01be = Mid$(local_01aa, local_01ba, 1)  ' @0x1bf0
            If ((local_01be = (0))) Then  ' @0x1c0c
                local_01d2 = "11000"
            End If
            If ((local_01be = 1)) Then  ' @0x1c30
                local_01d2 = "00011"
            End If
            If ((local_01be = 2)) Then  ' @0x1c54
                local_01d2 = "00101"
            End If
            If ((local_01be = 3)) Then  ' @0x1c78
                local_01d2 = "00110"
            End If
            If ((local_01be = 4)) Then  ' @0x1c9c
                local_01d2 = "01001"
            End If
            If ((local_01be = 5)) Then  ' @0x1cc0
                local_01d2 = "01010"
            End If
            If ((local_01be = 6)) Then  ' @0x1ce4
                local_01d2 = "01100"
            End If
            If ((local_01be = 7)) Then  ' @0x1d08
                local_01d2 = "10001"
            End If
            If ((local_01be = 8)) Then  ' @0x1d2c
                local_01d2 = "10010"
            End If
            If ((local_01be = 9)) Then  ' @0x1d50
                local_01d2 = "10100"
            End If
            For var_seg6_01d6 = 1 To 5  ' @0x1d74
                local_01be = Mid$(local_01d2, local_01d6, 1)  ' @0x1d88
                If ((Val(local_01be) = 0#)) = False Then GoTo @0x1dc8  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x1da4
                local_01da = 72  ' @0x1db8
                GoTo Label_1dec  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x1dc4
                If ((Val(local_01be) = 1#)) = False Then GoTo Label_1dec  ' «O¯d¼ÐÅÒ¡Gunreachable_part
                local_01da = 180  ' @0x1ddc
                Label_1dec:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
                global_01b4.prop_0d = local_01b6  ' @0x1dec
                global_01b4.Line (24, (-local_01da)) B  ' @0x1dfa
                global_01b4.prop_0c = (global_01b4.prop_0c + local_01ae)  ' @0x1e18
            Next var_seg6_01d6  ' @0x1e30
        Next var_seg6_01ba  ' @0x1e3c
        global_01b4.prop_0d = local_01b6  ' @0x1e48
        global_01b4.Line (24, (-180)) B  ' @0x1e56
        global_01b4.prop_0d = (local_01b6 - 120)  ' @0x1e70
    End If
End Function

Function Labelform_Proc22(ByVal arg1 As String) As String  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l±½´yv2¡]°ß¤@ seq¡A°Ñ¼Æ¼Æ/¶¶§Ç/¼Ñ¼eÃÒ¹ê¡F³¡¤À«¬§O¥¼¤ÀÃþ¡AVariant ±À©w©ú¼Ð¡^¡F©I¥sºÝ¼Ð°OÄY®æ¤É¯Å 1 ¼Ñ¡]3 ³B¥i¤À¬q©I¥sÂI¼Ð°O°ß¤@+plain ´y­z¤l+¼Ñ¼e/¦s¨ú¤@­P¡AÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_01e8 = (Len(var_seg6_01e2) - Len(LTrim$(var_seg6_01e2)))  ' @0x1e8e
    var_seg6_01e2 = LTrim$(var_seg6_01e2)  ' @0x1eaa
    var_seg6_01e2 = UCase$(var_seg6_01e2)  ' @0x1eba
    If ((var_seg6_01ec(0, 0) = "")) Then  ' @0x1eca
        Call seg4_Proc1()  ' @0x1ee8
    End If
    local_01f2 = 372  ' @0x1ef4
    local_01f6 = (var_seg6_0146.prop_15 + 60)  ' @0x1f00
    var_seg6_01e6 = UCase$(var_seg6_01e2)  ' @0x1f16
    var_seg6_01e2 = (("*" & var_seg6_01e2) & "*")  ' @0x1f26
    var_seg6_0146.prop_14 = (0)  ' @0x1f50
    For var_seg6_01fa = 1 To (Len(var_seg6_01e2) * 5)  ' @0x1f5e
        var_seg6_0146.prop_15 = local_01f6  ' @0x1f7e
        var_seg6_0146.prop_1d = 2  ' @0x1f8c
        var_seg6_0146.Line (0, 0), (0#, local_01f2)  ' @0x1f9a
        var_seg6_0146.prop_14 = (var_seg6_0146.prop_14 + 48)  ' @0x1fb8
    Next var_seg6_01fa  ' @0x1fd2
    var_seg6_0146.prop_15 = (var_seg6_0146.prop_15 - var_seg6_0146.TextHeight("Abc"))  ' @0x1fde
End Function

Function Labelform_Proc23(ByVal arg1 As String) As String  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l±½´yv2¡]°ß¤@ seq¡A°Ñ¼Æ¼Æ/¶¶§Ç/¼Ñ¼eÃÒ¹ê¡F«¬§O tag/¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg6_0202 = LTrim$(var_seg6_0202)  ' @0x2014
    var_seg6_0202 = UCase$(var_seg6_0202)  ' @0x2024
    If ((var_seg6_01ec(0, 0) = "")) Then  ' @0x2034
        Call seg4_Proc1()  ' @0x2052
    End If
    global_01b4.prop_16 = (0)  ' @0x205e
    global_01b4.prop_17 = (0)  ' @0x206c
    local_0206 = ((var_seg6_01ec(0, 0) * var_seg6_01ec(1, 0)) - 4.8#)  ' @0x207a
    local_0208 = ((var_seg6_01ec(0, 0) * var_seg6_01ec(2, 0)) - 4.8#)  ' @0x20a6
    local_0214 = var_seg6_01ec(3, 0)  ' @0x20d2
    local_0212 = (var_seg6_01ec(4, 0) + 4.8#)  ' @0x20e2
    var_seg6_0210 = var_seg6_0202  ' @0x2102
    var_seg6_0202 = (("*" & var_seg6_0202) & "*")  ' @0x210c
    local_0218 = (global_01b4.prop_0d + 60)  ' @0x2136
    For var_seg6_021c = 1 To Len(var_seg6_0202)  ' @0x214c
        local_020e = Asc(Mid$(var_seg6_0202, local_021c))  ' @0x2164
        If ((local_020e > 99)) Then  ' @0x217c
            local_020e = 32  ' @0x218c
        End If
        var_seg6_0204 = var_seg6_01ec(local_020e, 0)  ' @0x219a
        If ((var_seg6_0204 = "")) Then  ' @0x21ae
            var_seg6_0204 = var_seg6_01ec(32, 0)  ' @0x21c4
        End If
        For var_seg6_0220 = 1 To 9  ' @0x21dc
            local_0224 = Mid$(var_seg6_0204, local_0220, 1)  ' @0x21f0
            If (((local_0220 Mod 2) = 1)) Then  ' @0x2208
                global_01b4.prop_0d = local_0218  ' @0x221e
                If ((local_0224 = 1)) = False Then GoTo @0x2262  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x222c
                global_01b4.Line (0, 0), (local_0208, local_0214) B  ' @0x223c
                GoTo @0x2296  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x225e
                If ((local_0224 = (0))) = False Then GoTo @0x2296  ' «O¯d¼ÐÅÒ¡Gunreachable_part
                global_01b4.Line (0, 0), (local_0206, local_0214) B  ' @0x2272
            Else
                If ((local_0224 = 1)) = False Then GoTo @0x22da  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x229e
                global_01b4.prop_0c = ((global_01b4.prop_0c + local_0208) + 9.6#)  ' @0x22ae
                GoTo Label_231a  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x22d6
                If ((local_0224 = (0))) = False Then GoTo Label_231a  ' «O¯d¼ÐÅÒ¡Gunreachable_part
                global_01b4.prop_0c = ((global_01b4.prop_0c + local_0206) + 9.6#)  ' @0x22ea
            End If
        Next var_seg6_0220  ' @0x231a
        global_01b4.prop_0c = (global_01b4.prop_0c + local_0212)  ' @0x2326
    Next var_seg6_021c  ' @0x2340
    global_01b4.prop_0d = ((global_01b4.prop_0d - global_01b4.TextHeight("Abc")) + 30)  ' @0x234c
End Function

Function Labelform_Proc24(ByVal arg1 As Integer, ByVal arg2 As Integer) As String  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_0120.ctl_7.prop_1b = local_022c  ' @0x238a
    For var_seg6_0230 = 1 To UBound(var_seg6_0038)  ' @0x239e
        local_0234 = var_seg6_0038(local_0230)  ' @0x23b8
        For var_seg6_0238 = 1 To global_0120.prop_07.prop_18  ' @0x23ca
            local_023c = (("[" & local_0238) & "]")  ' @0x23e6
            local_0240 = InStr(local_0234, local_023c)  ' @0x240e
            If ((local_0240 <> (0))) Then  ' @0x241e
                global_0120.prop_07 = (local_0238 - 1)  ' @0x242e
                local_0244 = global_0120.prop_07  ' @0x2446
                If ((local_0238 < 10)) Then  ' @0x2454
                    local_0248 = 3  ' @0x2464
                Else
                    local_0248 = 4  ' @0x2474
                End If
                If ((local_0244 <> "")) Then  ' @0x2482
                    local_0234 = ((Left$(local_0234, (local_0240 - 1)) & local_0244) & Mid$(local_0234, (local_0240 + local_0248)))  ' @0x249a
                Else
                    local_024c = LTrim$(Mid$(local_0234, (local_0240 + local_0248)))  ' @0x24de
                    local_0234 = (Left$(local_0234, (local_0240 - 1)) & local_024c)  ' @0x2504
                End If
            End If
        Next var_seg6_0238  ' @0x2530
        var_seg6_006a(local_0230) = local_0234  ' @0x253c
    Next var_seg6_0230  ' @0x254e
    For var_seg6_0230 = 1 To UBound(var_seg6_006a)  ' @0x255a
        local_0250 = var_seg6_006a(local_0230)  ' @0x2574
        If (((var_seg6_00ea = 1) And (LTrim$(local_0250) = ""))) Then  ' @0x2586
            GoTo Label_3434  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
        Else
            If ((global_01b4.TextWidth(local_0250) > (var_seg6_0026 - (2# * var_seg6_0030)))) Then  ' @0x25b8
                If ((var_seg6_00e4.prop_13 = 1)) Then  ' @0x25e8
                    Do Until ((local_0250 = ""))  ' @0x25fc¡F¯u¸õ¦V«e kind4c¡]Do Until ÀY/If-Exit ±À©w¡^
                        local_0240 = InStr(local_0250, Chr$(32))  ' @0x2614
                        If ((local_0240 = (0))) Then  ' @0x2628
                            local_0254 = local_0250  ' @0x2638
                            local_0250 = ""  ' @0x2642
                        Else
                            local_0254 = Left$(local_0250, local_0240)  ' @0x265a
                            local_0250 = Mid$(local_0250, (local_0240 + 1))  ' @0x2672
                        End If
                        If ((local_022e = 1)) = False Then GoTo @0x26fc  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x2694
                        If (((global_01b4.prop_0c + global_01b4.TextWidth(local_0254)) > (var_seg6_0026 - (2# * var_seg6_0030)))) Then  ' @0x26a2
                            global_01b4.Print ""  ' @0x26de
                        End If
                        GoTo Label_2764  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x26f8
                        If ((local_022e = 2)) = False Then GoTo Label_2764  ' «O¯d¼ÐÅÒ¡Gunreachable_part
                        If (((var_seg6_0146.prop_14 + var_seg6_0146.TextWidth(local_0254)) > (var_seg6_0026 - (2# * var_seg6_0030)))) Then  ' @0x270a
                            var_seg6_0146.Print ""  ' @0x2746
                        End If
                        Label_2764:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
                        If ((local_022e = 1)) = False Then GoTo @0x291a  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x2764
                        local_0240 = InStr(UCase$(local_0254), "POSTNET")  ' @0x2772
                        If ((local_0240 > (0))) Then  ' @0x2798
                            local_0254 = (Left$(local_0254, (local_0240 - 1)) & Mid$(local_0254, (local_0240 + 7)))  ' @0x27aa
                            local_0258 = Labelform_Proc21(local_0254)  ' @0x27e4¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xb28
                        Else
                            local_0240 = InStr(UCase$(local_0254), "BARCODE")  ' @0x2808
                            If ((local_0240 > (0))) Then  ' @0x2830
                                local_0254 = (Left$(local_0254, (local_0240 - 1)) & Mid$(local_0254, (local_0240 + 7)))  ' @0x2842
                                local_0258 = Labelform_Proc23(local_0254)  ' @0x287c¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xb98
                            ElseIf ((UCase$(LTrim$(local_0254)) = "[CR]")) Then  ' @0x28a4
                                global_01b4.Print ""  ' @0x28d2
                                global_01b4.Print
                            Else
                                global_01b4.Print local_0254  ' @0x28f4
                                global_01b4.Print
                            End If
                        End If
                        GoTo Label_2ad0  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x2916
                        If ((local_022e = 2)) = False Then GoTo Label_2ad0  ' «O¯d¼ÐÅÒ¡Gunreachable_part
                        local_0240 = InStr(UCase$(local_0254), "POSTNET")  ' @0x2928
                        If ((local_0240 > (0))) Then  ' @0x294e
                            local_0254 = (Left$(local_0254, (local_0240 - 1)) & Mid$(local_0254, (local_0240 + 7)))  ' @0x2960
                            local_0258 = Labelform_Proc20(local_0254)  ' @0x299a¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xaf0
                        Else
                            local_0240 = InStr(UCase$(local_0254), "BARCODE")  ' @0x29be
                            If ((local_0240 > (0))) Then  ' @0x29e6
                                local_0254 = (Left$(local_0254, (local_0240 - 1)) & Mid$(local_0254, (local_0240 + 7)))  ' @0x29f8
                                local_0258 = Labelform_Proc22(local_0254)  ' @0x2a32¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xb60
                            ElseIf ((UCase$(LTrim$(local_0254)) = "[CR]")) Then  ' @0x2a5a
                                var_seg6_0146.Print ""  ' @0x2a88
                                var_seg6_0146.Print
                            Else
                                var_seg6_0146.Print local_0254  ' @0x2aaa
                                var_seg6_0146.Print
                            End If
                        End If
                        Label_2ad0:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
                        If ((local_022e = 1)) = False Then GoTo @0x2b12  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x2ad0
                        If ((global_01b4.prop_0d >= (var_seg6_002a - (2# * var_seg6_0034)))) Then  ' @0x2ade
                            Exit Do ' kind3c ¸¨ÂI°j°é¥X¤f  ' @0x2b04¡FExit kind 0x3c¡]Exit For/Do ¨Ì¥Ø¼Ð±À©w¡^
                        End If
                        GoTo Label_2b54  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x2b0e
                        If ((local_022e = 2)) = False Then GoTo Label_2b54  ' «O¯d¼ÐÅÒ¡Gunreachable_part
                        If ((var_seg6_0146.prop_15 >= (var_seg6_002a - (2# * var_seg6_0034)))) Then  ' @0x2b20
                            Exit Do ' kind3c ¸¨ÂI°j°é¥X¤f  ' @0x2b46¡FExit kind 0x3c¡]Exit For/Do ¨Ì¥Ø¼Ð±À©w¡^
                        End If
                    Loop  ' @0x2b54
                Else
                    Do Until ((local_0250 = ""))  ' @0x2b60¡F¯u¸õ¦V«e kind4c¡]Do Until ÀY/If-Exit ±À©w¡^
                        local_0240 = InStr(local_0250, Chr$(32))  ' @0x2b78
                        If ((local_0240 = (0))) Then  ' @0x2b8c
                            local_0254 = local_0250  ' @0x2b9c
                            local_0250 = ""  ' @0x2ba6
                        Else
                            local_0254 = Left$(local_0250, local_0240)  ' @0x2bbe
                            local_0250 = Mid$(local_0250, (local_0240 + 1))  ' @0x2bd6
                        End If
                        If ((local_022e = 1)) = False Then GoTo @0x2e02  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x2bf8
                        If (((global_01b4.prop_0c + global_01b4.TextWidth(local_0254)) <= (var_seg6_0026 - (2# * var_seg6_0030)))) Then  ' @0x2c06
                            local_0240 = InStr(UCase$(local_0254), "POSTNET")  ' @0x2c42
                            If ((local_0240 > (0))) Then  ' @0x2c6a
                                local_0254 = (Left$(local_0254, (local_0240 - 1)) & Mid$(local_0254, (local_0240 + 7)))  ' @0x2c7c
                                local_0258 = Labelform_Proc21(local_0254)  ' @0x2cb6¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xb28
                            Else
                                local_0240 = InStr(UCase$(local_0254), "BARCODE")  ' @0x2cdc
                                If ((local_0240 > (0))) Then  ' @0x2d04
                                    local_0254 = (Left$(local_0254, (local_0240 - 1)) & Mid$(local_0254, (local_0240 + 7)))  ' @0x2d16
                                    local_0258 = Labelform_Proc23(local_0254)  ' @0x2d50¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xb98
                                ElseIf ((UCase$(LTrim$(local_0254)) = "[CR]")) Then  ' @0x2d78
                                    global_01b4.Print ""  ' @0x2da6
                                    global_01b4.Print
                                Else
                                    global_01b4.Print local_0254  ' @0x2dc8
                                    global_01b4.Print
                                End If
                            End If
                        Else
                            Exit Do ' kind3c ¸¨ÂI°j°é¥X¤f  ' @0x2df4¡FExit kind 0x3c¡]Exit For/Do ¨Ì¥Ø¼Ð±À©w¡^
                        End If
                        GoTo Label_300c  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x2dfe
                        If ((local_022e = 2)) = False Then GoTo Label_300c  ' «O¯d¼ÐÅÒ¡Gunreachable_part
                        If (((var_seg6_0146.prop_14 + var_seg6_0146.TextWidth(local_0254)) <= (var_seg6_0026 - (2# * var_seg6_0030)))) Then  ' @0x2e10
                            local_0240 = InStr(UCase$(local_0254), "POSTNET")  ' @0x2e4c
                            If ((local_0240 > (0))) Then  ' @0x2e74
                                local_0254 = (Left$(local_0254, (local_0240 - 1)) & Mid$(local_0254, (local_0240 + 7)))  ' @0x2e86
                                local_0258 = Labelform_Proc20(local_0254)  ' @0x2ec0¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xaf0
                            Else
                                local_0240 = InStr(UCase$(local_0254), "BARCODE")  ' @0x2ee6
                                If ((local_0240 > (0))) Then  ' @0x2f0e
                                    local_0254 = (Left$(local_0254, (local_0240 - 1)) & Mid$(local_0254, (local_0240 + 7)))  ' @0x2f20
                                    local_0258 = Labelform_Proc22(local_0254)  ' @0x2f5a¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xb60
                                ElseIf ((UCase$(LTrim$(local_0254)) = "[CR]")) Then  ' @0x2f82
                                    var_seg6_0146.Print ""  ' @0x2fb0
                                    var_seg6_0146.Print
                                Else
                                    var_seg6_0146.Print local_0254  ' @0x2fd2
                                    var_seg6_0146.Print
                                End If
                            End If
                        Else
                            Exit Do ' kind3c ¸¨ÂI°j°é¥X¤f  ' @0x2ffe¡FExit kind 0x3c¡]Exit For/Do ¨Ì¥Ø¼Ð±À©w¡^
                        End If
                    Loop  ' @0x300c
                End If
            Else
                If ((local_022e = 1)) = False Then GoTo @0x31bc  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x301c
                local_0240 = InStr(UCase$(local_0250), "POSTNET")  ' @0x302a
                If ((local_0240 > (0))) Then  ' @0x3050
                    local_0250 = (Left$(local_0250, (local_0240 - 1)) & Mid$(local_0250, (local_0240 + 7)))  ' @0x3060
                    local_0258 = Labelform_Proc21(local_0250)  ' @0x3098¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xb28
                Else
                    local_0240 = InStr(UCase$(local_0250), "BARCODE")  ' @0x30ba
                    If ((local_0240 > (0))) Then  ' @0x30e0
                        local_0250 = (Left$(local_0250, (local_0240 - 1)) & Mid$(local_0250, (local_0240 + 7)))  ' @0x30f0
                        local_0258 = Labelform_Proc23(local_0250)  ' @0x3128¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xb98
                    ElseIf ((UCase$(LTrim$(local_0250)) = "[CR]")) Then  ' @0x314c
                        global_01b4.Print ""  ' @0x317a
                        global_01b4.Print
                    Else
                        global_01b4.Print local_0250  ' @0x319a
                        global_01b4.Print
                    End If
                End If
                GoTo Label_3360  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x31b8
                If ((local_022e = 2)) = False Then GoTo Label_3360  ' «O¯d¼ÐÅÒ¡Gunreachable_part
                local_0240 = InStr(UCase$(local_0250), "POSTNET")  ' @0x31ca
                If ((local_0240 > (0))) Then  ' @0x31f0
                    local_0254 = (Left$(local_0250, (local_0240 - 1)) & Mid$(local_0250, (local_0240 + 7)))  ' @0x3200
                    local_0258 = Labelform_Proc20(local_0250)  ' @0x3238¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xaf0
                Else
                    local_0240 = InStr(UCase$(local_0250), "BARCODE")  ' @0x325a
                    If ((local_0240 > (0))) Then  ' @0x3280
                        local_0250 = (Left$(local_0250, (local_0240 - 1)) & Mid$(local_0250, (local_0240 + 7)))  ' @0x3290
                        local_0258 = Labelform_Proc22(local_0250)  ' @0x32c8¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xb60
                    ElseIf ((UCase$(LTrim$(local_0250)) = "[CR]")) Then  ' @0x32ec
                        var_seg6_0146.Print ""  ' @0x331a
                        var_seg6_0146.Print
                    Else
                        var_seg6_0146.Print local_0250  ' @0x333a
                        var_seg6_0146.Print
                    End If
                End If
            End If
            Label_3360:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            If ((local_022e = 1)) = False Then GoTo @0x3388  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x3360
            global_01b4.Print ""  ' @0x336e
            GoTo Label_33b0  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x3384
            If ((local_022e = 2)) = False Then GoTo Label_33b0  ' «O¯d¼ÐÅÒ¡Gunreachable_part
            var_seg6_0146.Print ""  ' @0x3396
            Label_33b0:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            If ((local_022e = 1)) = False Then GoTo @0x33f0  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x33b0
            If ((global_01b4.prop_0d >= (var_seg6_002a - (2# * var_seg6_0034)))) Then  ' @0x33be
                GoTo Label_end  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x33e2
            End If
            GoTo Label_3434  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x33ec
            If ((local_022e = 2)) = False Then GoTo Label_3434  ' «O¯d¼ÐÅÒ¡Gunreachable_part
            If ((var_seg6_0146.prop_15 >= (var_seg6_002a - (2# * var_seg6_0034)))) Then  ' @0x33fe
                GoTo Label_end  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x3422
            End If
        End If
    Next var_seg6_0230  ' @0x3434
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Function

Sub printsubmenu_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    On Error GoTo @0x3e8a  ' @0x3448
    For var_seg6_025c = (0) To 7  ' @0x344e
        If ((Not (var_seg6_00aa(local_025c) <> 0))) Then  ' @0x3462
            MsgBox "Label format is not specified.  One or more fields are blank or non-numeric.", 0, -1  ' @0x3476
            var_seg6_00aa(local_025c).method_19()  ' @0x34d4
            GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x34f8
        End If
    Next var_seg6_025c  ' @0x3502
    global_0120.ctl_7.prop_1b = 1  ' @0x350e
    For var_seg6_025c = (0) To (global_0120.ctl_7.prop_18 - 1)  ' @0x3520
        global_0120.ctl_7.prop_1c = local_025c  ' @0x3542
        If ((global_0120.ctl_7 <> "")) Then  ' @0x3554
            local_0260 = 1  ' @0x3570
            GoTo Label_3590  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x357a
        End If
    Next var_seg6_025c  ' @0x3584
    Label_3590:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If ((local_0260 <> 1)) Then  ' @0x3590
        MsgBox "Please run an SQL query first", 0, -1  ' @0x35a0
        global_0120.method_15()  ' @0x35ce¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    Else
        local_0264 = var_seg6_00aa(6)  ' @0x35fa
        local_0268 = var_seg6_00aa(7)  ' @0x360a
        local_026c = var_seg6_00d0  ' @0x361a
        local_0270 = 1  ' @0x3624
        Do
            var_seg6_0038(current_flag, local_0270)  ' partial @0x3632¡Fbare_array_fragment¡A­° partial¡]²Ä¤Q¤T½ü E¡^¡Fbare ´Ý¯d¥¼¥X²{¦b¤U¥y´è¬V¡A­° partial¡]²Ä¤Q¤G½ü E¡^
            local_0274 = InStr(local_026c, Chr$(13))  ' @0x3644
            If ((local_0274 <> (0))) Then  ' @0x3658
                var_seg6_0038(local_0270) = Left$(local_026c, (local_0274 - 1))  ' @0x3668
                local_026c = Mid$(local_026c, (local_0274 + 2))  ' @0x368e
            Else
                var_seg6_0038(local_0270) = local_026c  ' @0x36b2
                Exit Do ' kind3c ¸¨ÂI°j°é¥X¤f  ' @0x36c4¡FExit kind 0x3c¡]Exit For/Do ¨Ì¥Ø¼Ð±À©w¡^
            End If
            local_0270 = (local_0270 + 1)  ' @0x36ce
        Loop  ' @0x36de
        var_seg6_006a(current_flag, UBound(var_seg6_0038))  ' partial @0x36e4¡Fbare_array_fragment¡A­° partial¡]²Ä¤Q¤T½ü E¡^¡Fbare ´Ý¯d¥¼¥X²{¦b¤U¥y´è¬V¡A­° partial¡]²Ä¤Q¤G½ü E¡^
        If ((var_seg6_00de((0)) = -1)) Then  ' @0x36f8
            local_0278 = 1440  ' @0x370e
        Else
            local_0278 = 57.6#  ' @0x3720
        End If
        local_027c = ((var_seg6_00aa((0)) * local_0278) - 360)  ' @0x3736
        local_0280 = ((var_seg6_00aa(1) * local_0278) - 360)  ' @0x3756
        var_seg6_0030 = (var_seg6_00aa(2) * local_0278)  ' @0x3776
        var_seg6_0034 = (var_seg6_00aa(3) * local_0278)  ' @0x378e
        var_seg6_0026 = (var_seg6_00aa(4) * local_0278)  ' @0x37a6
        var_seg6_002a = (var_seg6_00aa(5) * local_0278)  ' @0x37be
        var_seg6_002a = (var_seg6_00aa(5) * local_0278)  ' @0x37d6
        If ((local_027c < (0))) Then  ' @0x37ee
            local_027c = (0)  ' @0x37fe
        End If
        If ((local_0280 < (0))) Then  ' @0x380c
            local_0280 = (0)  ' @0x381c
        End If
        If ((((local_0264 * var_seg6_0026) + local_027c) > global_01b4.prop_03)) Then  ' @0x382a
            MsgBox "There are too many columns, or the colomns are too wide.  Please review.", 0, -1  ' @0x3850
        ElseIf (((((local_0268 * var_seg6_002a) + local_0280) + 360) > global_01b4.prop_04)) Then  ' @0x38b4
            MsgBox "There are too many rows, or the rows are too high.  Please review.", 0, -1  ' @0x38e2
        Else
            global_01b4.prop_0e = (0# - var_seg6_0030)  ' @0x3940
            global_01b4.prop_0f = (0# - var_seg6_0034)  ' @0x3954
            global_01b4.prop_0c = (0)  ' @0x3968
            global_01b4.prop_0d = (0)  ' @0x3976
            var_seg6_0146.prop_16 = (0# - var_seg6_0030)  ' @0x3984
            var_seg6_0146.prop_17 = (0# - var_seg6_0034)  ' @0x3998
            var_seg6_0146.prop_14 = (0)  ' @0x39ac
            var_seg6_0146.prop_15 = (0)  ' @0x39ba
            var_seg6_0146.prop_0c = var_seg6_00c2.prop_0f  ' @0x39c8
            var_seg6_0146.prop_0d = var_seg6_00c2.prop_0e  ' @0x39da
            var_seg6_0146.prop_0e = var_seg6_00c2.prop_10  ' @0x39ec
            var_seg6_0146.prop_0f = var_seg6_00c2.prop_11  ' @0x39fe
            var_seg6_0146.prop_11 = var_seg6_00c2.prop_13  ' @0x3a10
            var_seg6_0146.method_vt28()  ' @0x3a22
            If ((global_0284 < 1)) Then  ' @0x3a2c
                local_0286 = 1  ' @0x3a3a
            Else
                local_0286 = global_0284  ' @0x3a4a
            End If
            local_028a = Labelform_Proc24(local_0286, 2)  ' @0x3a5a¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xbd0
            If ((MsgBox(((("Please review the sample." & Chr$(13)) & Chr$(10)) & "Do you wish to print the labels?"), 36, "Labels") = 7)) Then  ' @0x3a70
                var_seg6_0146.method_vt28()  ' @0x3af8
            Else
                global_0120.ctl_7.prop_1c = (0)  ' @0x3b0c
                local_028e = (0)  ' @0x3b1e
                For var_seg6_025c = 1 To (global_0120.ctl_7.prop_17 - 1)  ' @0x3b28
                    global_0120.ctl_7.prop_1b = local_025c  ' @0x3b4a
                    If ((global_0120.ctl_7.prop_27 <> (0))) Then  ' @0x3b5c
                        local_028e = 1  ' @0x3b74
                        GoTo Label_3b94  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x3b7e
                    End If
                Next var_seg6_025c  ' @0x3b88
                Label_3b94:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
                var_seg6_00c2.prop_1a = -1  ' @0x3b94
                On Error GoTo @0x3e8a  ' @0x3ba2
                var_seg6_00c2.prop_0b = (((8 Or 0) Or 4) Or 1048576)  ' @0x3ba8
                var_seg6_00c2.prop_07 = 5  ' @0x3bd2
                For var_seg6_025c = 1 To var_seg6_00c2.prop_18  ' @0x3be0
                    global_01b4.prop_06 = var_seg6_00c2.prop_0e  ' @0x3bf8
                    global_01b4.prop_05 = var_seg6_00c2.prop_0f  ' @0x3c0a
                    global_01b4.prop_06 = var_seg6_00c2.prop_0e  ' @0x3c1c
                    global_01b4.prop_07 = var_seg6_00c2.prop_10  ' @0x3c2e
                    global_01b4.prop_08 = var_seg6_00c2.prop_11  ' @0x3c40
                    global_01b4.prop_0a = var_seg6_00c2.prop_13  ' @0x3c52
                    local_0292 = (0)  ' @0x3c64
                    For var_seg6_0296 = 1 To (global_0120.prop_07.prop_17 - 1)  ' @0x3c6e
                        If ((local_0292 >= (local_0264 * local_0268))) Then  ' @0x3c90
                            local_0292 = (0)  ' @0x3ca6
                            global_01b4.method_18()  ' @0x3cb0
                        End If
                        If ((local_028e = 1)) Then  ' @0x3cd2
                            global_0120.ctl_7.prop_1b = local_0296  ' @0x3ce2
                            global_0120.ctl_7.prop_1c = (0)  ' @0x3cf4
                            If ((global_0120.ctl_7.prop_27 <> (0))) Then  ' @0x3d06
                                local_029a = 1  ' @0x3d1e
                            Else
                                local_029a = (0)  ' @0x3d2e
                            End If
                        Else
                            local_029a = 1  ' @0x3d42
                        End If
                        If ((local_029a = 1)) Then  ' @0x3d50
                            local_0292 = (local_0292 + 1)  ' @0x3d60
                            local_029e = ((local_0292 + local_0264) Mod local_0264)  ' @0x3d70
                            If ((local_029e = (0))) Then  ' @0x3d88
                                local_029e = local_0264
                            End If
                            global_01b4.prop_0e = ((0) - ((local_027c + var_seg6_0030) + ((local_029e - 1) * var_seg6_0026)))  ' @0x3da0
                            local_02a2 = ((local_0292 - 1) \ local_0264)  ' @0x3dd6
                            global_01b4.prop_0f = ((0) - ((local_0280 + var_seg6_0034) + (local_02a2 * var_seg6_002a)))  ' @0x3df0
                            global_01b4.prop_0c = (0)  ' @0x3e1e
                            global_01b4.prop_0d = (0)  ' @0x3e2c
                            local_028a = Labelform_Proc24(local_0296, 1)  ' @0x3e3a¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xbd0
                        End If
                    Next var_seg6_0296  ' @0x3e54
                    global_01b4.method_17()  ' @0x3e60¡Fmethod_17 ±À©w PrintForm¡]Tier B ¦WºÙ¡^
                Next var_seg6_025c  ' @0x3e7e
            End If
        End If
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Thebutton_Click(ByVal Index As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((local_02a6 = 0)) = False Then GoTo @0x3eba  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x3ea0
    Call printsubmenu_Click()  ' @0x3eae
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x3eb6
    If ((local_02a6 = 1)) = False Then GoTo @0x3f20  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    For var_seg6_02a8 = (0) To 7  ' @0x3ec8
        var_seg6_00aa(local_02a8) = ""  ' @0x3edc
    Next var_seg6_02a8  ' @0x3ef4
    var_seg6_00d0 = ""  ' @0x3f00
    var_seg6_0146.method_vt28()  ' @0x3f12
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x3f1c
    If ((local_02a6 = 2)) = False Then GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    global_00a2.method_vt30()  ' @0x3f2e¡Fvtable offset 0x30 method¡A¦WºÙ¥¼©w
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Labelform_Proc27()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    On Error GoTo @0xfffe  ' @0x3f42
    If ((Val(local_02ac) > 0#)) Then  ' @0x3f48
        local_02b0 = Timer()  ' @0x3f5c
        If (((Val(local_02ac) > global_0120.ctl_7.prop_18) Or (local_02ac < (0)))) Then  ' @0x3f66
            MsgBox "Invalid column number", 0, -1  ' @0x3f90
            local_02ac = ""  ' @0x3fb6
        End If
    End If
End Sub

Sub Labelform_Proc28(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If (((local_02b4 < 48) Or (local_02b4 > 57))) Then  ' @0x3fd8
        If ((local_02b4 <> 8)) Then  ' @0x3ff4
            local_02b4 = 0  ' @0x4002
        End If
    End If
End Sub

Function Labelform_Proc29() As String  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    global_0120.ctl_7.prop_1b = (0)  ' @0x401a
    For var_seg6_02ba = (0) To (global_0120.ctl_7.prop_18 - 1)  ' @0x402c
        global_0120.ctl_7.prop_1c = local_02ba  ' @0x404e
        If (InStr(UCase$(global_0120.ctl_7), "ZIP")) Then  ' @0x4060
            var_seg6_002e = local_02ba  ' @0x4086
            local_02be = 1  ' @0x4092
            GoTo Label_40b2  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x409c
        End If
    Next var_seg6_02ba  ' @0x40a6
    Label_40b2:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If (((local_02be <> 1) Or (var_seg6_002e < 2))) Then  ' @0x40b2
        local_02b6 = "error"  ' @0x40ce
    Else
        local_02b6 = var_seg6_002e  ' @0x40ea
    End If
End Function

