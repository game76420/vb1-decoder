VERSION 2.00
Begin Form PDesign
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   1
   Caption         =   "Label Design"
   ClientHeight    =   6840
   ClientLeft      =   60
   ClientTop       =   3330
   ClientWidth     =   9480
   Height          =   6840
   Icon            =   PDesign.FRX:0000
   KeyPreview      =   -1   'True
   Left            =   60
   LinkTopic       =   "Form1"
   ScaleMode       =   5
   Top             =   3330
   Width           =   9480
   Begin HScrollBar ScrollAngle
      Height          =   255
      LargeChange     =   20
      Left            =   1290
      Max             =   359
      TabIndex        =   17
      Top             =   1560
      Visible         =   0   'False
      Width           =   1905
   End
   Begin PictureBox Picture3
      Height          =   285
      Left            =   9300
      ScaleMode       =   5
      TabIndex        =   64
      TabStop         =   0   'False
      Top             =   2010
      Visible         =   0   'False
      Width           =   195
   End
   Begin PictureBox PicGuideV
      Height          =   615
      Index           =   0
      Left            =   1470
      ScaleMode       =   5
      TabIndex        =   61
      TabStop         =   0   'False
      Top             =   2010
      Visible         =   0   'False
      Width           =   15
   End
   Begin PictureBox PicGuideH
      Height          =   15
      Index           =   0
      Left            =   300
      ScaleMode       =   5
      TabIndex        =   60
      TabStop         =   0   'False
      Top             =   2730
      Visible         =   0   'False
      Width           =   705
   End
   Begin CommandButton ComStopDraw
      Caption         =   "&Done"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   285
      Left            =   2010
      TabIndex        =   16
      Top             =   1560
      Visible         =   0   'False
      Width           =   1185
   End
   Begin CommandButton Command1
      Caption         =   "Via&ble"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   285
      Left            =   90
      TabIndex        =   14
      Top             =   1560
      Width           =   765
   End
   Begin CommandButton ComDraw
      Caption         =   "Dra&w Box"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   285
      Left            =   840
      TabIndex        =   15
      Top             =   1560
      Visible         =   0   'False
      Width           =   1185
   End
   Begin HScrollBar PicScrollH
      Height          =   285
      Left            =   1020
      TabIndex        =   36
      Top             =   3960
      Visible         =   0   'False
      Width           =   1245
   End
   Begin Frame Frame6
      BackColor       =   &H00C0C0C0&
      Caption         =   "Select Color"
      ForeColor       =   &H00000080&
      Height          =   1215
      Left            =   2940
      TabIndex        =   51
      Top             =   2160
      Visible         =   0   'False
      Width           =   3795
      Begin Label ImagePalette
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   1
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         Height          =   405
         Index           =   0
         Left            =   60
         TabIndex        =   52
         Top             =   270
         Width           =   435
      End
   End
   Begin PictureBox Picture1
      BackColor       =   &H00C0C0C0&
      Height          =   285
      Left            =   -30
      ScaleMode       =   5
      TabIndex        =   56
      Top             =   1860
      Width           =   465
      Begin CommandButton ComGuideLines
         Caption         =   "G"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   255
         Left            =   0
         TabIndex        =   62
         Top             =   0
         Width           =   435
      End
   End
   Begin PictureBox PicHolder
      BackColor       =   &H00808080&
      BorderStyle     =   0
      DrawStyle       =   1
      Height          =   1665
      Left            =   420
      ScaleMode       =   5
      TabIndex        =   48
      TabStop         =   0   'False
      Top             =   2130
      Width           =   1905
      Begin PictureBox PicLabel
         Height          =   885
         Left            =   0
         MousePointer    =   2
         ScaleMode       =   5
         TabIndex        =   49
         TabStop         =   0   'False
         Top             =   0
         Width           =   1005
         Begin PictureBox StorePicture
            AutoSize        =   -1   'True
            BackColor       =   &H00FFFFFF&
            BorderStyle     =   0
            DrawStyle       =   1
            Height          =   165
            Left            =   750
            ScaleMode       =   5
            TabIndex        =   58
            TabStop         =   0   'False
            Top             =   120
            Visible         =   0   'False
            Width           =   165
         End
         Begin PictureBox PicPicture
            BackColor       =   &H00FFFFFF&
            Height          =   225
            Index           =   0
            Left            =   180
            MousePointer    =   10
            ScaleMode       =   1
            TabIndex        =   50
            Top             =   510
            Visible         =   0   'False
            Width           =   315
         End
         Begin Rotext PicAngles
            Index           =   0
         End
         Begin Image ImageCorners
            BorderStyle     =   1
            Height          =   105
            Index           =   0
            Left            =   180
            Picture         =   PDesign.FRX:0302
            Top             =   270
            Visible         =   0   'False
            Width           =   90
         End
         Begin Label PicBoxes
            BackColor       =   &H00E0FFFF&
            BackStyle       =   0
            BorderStyle     =   1
            Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
            Height          =   195
            Index           =   0
            Left            =   480
            MousePointer    =   10
            TabIndex        =   0
            Top             =   330
            Visible         =   0   'False
            Width           =   195
         End
         Begin Label PicLines
            AutoSize        =   -1   'True
            BackColor       =   &H00000000&
            BackStyle       =   0
            Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
            FontBold        =   0
            FontItalic      =   0
            FontName        =   "TimesNewRomanPS"
            FontSize        =   12
            FontStrikethru  =   0
            FontUnderline   =   0
            Height          =   270
            Index           =   0
            Left            =   660
            MousePointer    =   10
            TabIndex        =   53
            Top             =   150
            Visible         =   0   'False
            Width           =   60
         End
         Begin Label LabelFocus
            BackStyle       =   0
            BorderStyle     =   1
            Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
            Height          =   255
            Left            =   720
            MousePointer    =   10
            TabIndex        =   57
            Top             =   510
            Visible         =   0   'False
            Width           =   105
         End
      End
   End
   Begin Frame Frame3
      BackColor       =   &H00C0C0C0&
      Caption         =   "Fonts"
      ForeColor       =   &H00000080&
      Height          =   1905
      Left            =   3240
      TabIndex        =   1
      Top             =   -30
      Width           =   3165
      Begin Frame Frame7
         BackColor       =   &H00C0C0C0&
         Caption         =   "Move"
         ForeColor       =   &H00000080&
         Height          =   1095
         Left            =   2220
         TabIndex        =   66
         Top             =   750
         Width           =   855
         Begin SpinButton Spin2
            Height          =   435
            Left            =   270
            Top             =   300
            Width           =   285
         End
         Begin SpinButton Spin1
            Height          =   270
            Left            =   180
            Top             =   750
            Width           =   465
         End
      End
      Begin Frame Frame2
         BackColor       =   &H00C0C0C0&
         Caption         =   "Border"
         ForeColor       =   &H00000080&
         Height          =   1095
         Left            =   1110
         TabIndex        =   44
         Top             =   750
         Width           =   1035
         Begin OptionButton Option3
            BackColor       =   &H00C0C0C0&
            Caption         =   "Double"
            FontBold        =   0
            FontItalic      =   0
            FontName        =   "MS Sans Serif"
            FontSize        =   8.25
            FontStrikethru  =   0
            FontUnderline   =   0
            Height          =   225
            Left            =   150
            TabIndex        =   25
            Top             =   810
            Width           =   825
         End
         Begin OptionButton Option2
            BackColor       =   &H00C0C0C0&
            Caption         =   "Single"
            FontBold        =   0
            FontItalic      =   0
            FontName        =   "MS Sans Serif"
            FontSize        =   8.25
            FontStrikethru  =   0
            FontUnderline   =   0
            Height          =   225
            Left            =   150
            TabIndex        =   24
            Top             =   540
            Width           =   735
         End
         Begin OptionButton Option1
            BackColor       =   &H00C0C0C0&
            Caption         =   "None"
            FontBold        =   0
            FontItalic      =   0
            FontName        =   "MS Sans Serif"
            FontSize        =   8.25
            FontStrikethru  =   0
            FontUnderline   =   0
            Height          =   225
            Left            =   150
            TabIndex        =   23
            Top             =   270
            Value           =   -1   'True
            Width           =   795
         End
      End
      Begin ComboBox Combo1
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   300
         Left            =   120
         Sorted          =   -1   'True
         Style           =   2
         TabIndex        =   18
         Tag             =   "9"
         Text            =   ""
         Top             =   420
         Width           =   2100
      End
      Begin ComboBox Combo2
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   300
         Left            =   2310
         Style           =   2
         TabIndex        =   19
         Tag             =   "8"
         Text            =   ""
         Top             =   420
         Width           =   765
      End
      Begin Frame Frame4
         BackColor       =   &H00C0C0C0&
         Caption         =   "Style"
         ForeColor       =   &H00000080&
         Height          =   1095
         Left            =   120
         TabIndex        =   38
         Top             =   750
         Width           =   915
         Begin CheckBox Check3
            BackColor       =   &H00C0C0C0&
            Caption         =   "Under"
            FontBold        =   0
            FontItalic      =   0
            FontName        =   "MS Sans Serif"
            FontSize        =   8.25
            FontStrikethru  =   0
            FontUnderline   =   0
            ForeColor       =   &H00000000&
            Height          =   255
            Left            =   120
            TabIndex        =   22
            Top             =   810
            Width           =   735
         End
         Begin CheckBox Check1
            BackColor       =   &H00C0C0C0&
            Caption         =   "Bold"
            FontBold        =   0
            FontItalic      =   0
            FontName        =   "MS Sans Serif"
            FontSize        =   8.25
            FontStrikethru  =   0
            FontUnderline   =   0
            ForeColor       =   &H00000000&
            Height          =   255
            Left            =   120
            TabIndex        =   20
            Top             =   270
            Width           =   645
         End
         Begin CheckBox Check2
            BackColor       =   &H00C0C0C0&
            Caption         =   "Italic"
            FontBold        =   0
            FontItalic      =   0
            FontName        =   "MS Sans Serif"
            FontSize        =   8.25
            FontStrikethru  =   0
            FontUnderline   =   0
            ForeColor       =   &H00000000&
            Height          =   255
            Left            =   120
            TabIndex        =   21
            Top             =   540
            Width           =   645
         End
      End
      Begin Line Line32
         BorderColor     =   &H00E0FFFF&
         BorderWidth     =   2
         Index           =   4
         X1              =   2250
         X2              =   3090
         Y1              =   1860
         Y2              =   1860
      End
      Begin Line Line32
         BorderColor     =   &H00E0FFFF&
         BorderWidth     =   2
         Index           =   0
         X1              =   3090
         X2              =   3090
         Y1              =   870
         Y2              =   1860
      End
      Begin Line Line32
         BorderColor     =   &H00E0FFFF&
         BorderWidth     =   2
         Index           =   3
         X1              =   2160
         X2              =   2160
         Y1              =   870
         Y2              =   1860
      End
      Begin Line Line32
         BorderColor     =   &H00E0FFFF&
         BorderWidth     =   2
         Index           =   2
         X1              =   1050
         X2              =   1050
         Y1              =   870
         Y2              =   1860
      End
      Begin Line Line32
         BorderColor     =   &H00E0FFFF&
         BorderWidth     =   2
         Index           =   1
         X1              =   1140
         X2              =   2160
         Y1              =   1860
         Y2              =   1860
      End
      Begin Line Line58
         BorderColor     =   &H00E0FFFF&
         BorderWidth     =   2
         X1              =   150
         X2              =   1050
         Y1              =   1860
         Y2              =   1860
      End
      Begin Line Line57
         BorderColor     =   &H00E0FFFF&
         BorderWidth     =   2
         X1              =   2220
         X2              =   2220
         Y1              =   450
         Y2              =   720
      End
      Begin Line Line56
         BorderColor     =   &H00E0FFFF&
         BorderWidth     =   2
         X1              =   3090
         X2              =   3090
         Y1              =   450
         Y2              =   720
      End
      Begin Line Line55
         BorderColor     =   &H00E0FFFF&
         BorderWidth     =   2
         X1              =   2310
         X2              =   3090
         Y1              =   720
         Y2              =   720
      End
      Begin Line Line54
         BorderColor     =   &H00E0FFFF&
         BorderWidth     =   2
         X1              =   120
         X2              =   2220
         Y1              =   720
         Y2              =   720
      End
      Begin Label Label16
         BackColor       =   &H00C0C0C0&
         Caption         =   "Name"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   840
         TabIndex        =   40
         Top             =   210
         Width           =   615
      End
      Begin Label Label15
         BackColor       =   &H00C0C0C0&
         Caption         =   "Size"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   2490
         TabIndex        =   39
         Top             =   210
         Width           =   615
      End
   End
   Begin VScrollBar PicScroll
      Height          =   1425
      Left            =   2370
      TabIndex        =   37
      Top             =   2160
      Visible         =   0   'False
      Width           =   285
   End
   Begin Frame Frame5
      BackColor       =   &H00C0C0C0&
      Caption         =   "Functions"
      ForeColor       =   &H00000080&
      Height          =   1905
      Left            =   6420
      TabIndex        =   45
      Top             =   -30
      Width           =   3075
      Begin CommandButton ComField
         BackColor       =   &H00000000&
         Caption         =   "&Add Field"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   1860
         TabIndex        =   68
         Top             =   1560
         Visible         =   0   'False
         Width           =   1095
      End
      Begin CommandButton ComDatabase
         BackColor       =   &H00000000&
         Caption         =   "Use Database"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   120
         TabIndex        =   67
         Top             =   1560
         Width           =   1605
      End
      Begin CommandButton ComSetup
         BackColor       =   &H00000000&
         Caption         =   "Page Set&up"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   120
         TabIndex        =   35
         Top             =   1230
         Width           =   1605
      End
      Begin CommandButton ComW
         Caption         =   "OK"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   345
         Left            =   2580
         TabIndex        =   32
         Top             =   450
         Width           =   375
      End
      Begin CommandButton ComH
         Caption         =   "OK"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   345
         Left            =   2580
         TabIndex        =   34
         Top             =   1080
         Width           =   375
      End
      Begin TextBox TextH
         Alignment       =   2
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   315
         Left            =   1860
         TabIndex        =   33
         Top             =   1110
         Width           =   765
      End
      Begin TextBox TextW
         Alignment       =   2
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   315
         Left            =   1860
         TabIndex        =   31
         Top             =   480
         Width           =   735
      End
      Begin CommandButton ComNew
         BackColor       =   &H00000000&
         Caption         =   "Clear &For New"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   120
         TabIndex        =   26
         Top             =   240
         Width           =   1605
      End
      Begin CommandButton ComClose
         BackColor       =   &H00000000&
         Caption         =   "E&xit"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   960
         TabIndex        =   30
         Top             =   900
         Width           =   765
      End
      Begin CommandButton ComPrint
         BackColor       =   &H00000000&
         Caption         =   "&Print"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   120
         TabIndex        =   28
         Top             =   900
         Width           =   765
      End
      Begin CommandButton ComLoad
         BackColor       =   &H00000000&
         Caption         =   "&Load"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   960
         TabIndex        =   29
         Top             =   570
         Width           =   765
      End
      Begin CommandButton ComSave
         BackColor       =   &H00000000&
         Caption         =   "&Save"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   120
         TabIndex        =   27
         Top             =   570
         Width           =   765
      End
      Begin Line Line53
         BorderColor     =   &H00E0FFFF&
         BorderWidth     =   2
         X1              =   1860
         X2              =   2880
         Y1              =   1440
         Y2              =   1440
      End
      Begin Line Line52
         BorderColor     =   &H00E0FFFF&
         BorderWidth     =   2
         X1              =   1860
         X2              =   2880
         Y1              =   810
         Y2              =   810
      End
      Begin Label Label3
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         Caption         =   "Label Height"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   225
         Left            =   1860
         TabIndex        =   47
         Top             =   870
         Width           =   1155
      End
      Begin Label Label2
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         Caption         =   "Label Width"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   225
         Left            =   1800
         TabIndex        =   46
         Top             =   240
         Width           =   1185
      End
   End
   Begin Frame Frame1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Edit"
      ForeColor       =   &H00000080&
      Height          =   1575
      Left            =   -30
      TabIndex        =   43
      Top             =   -30
      Width           =   3255
      Begin CommandButton ComAddAngle
         BackColor       =   &H00000000&
         Caption         =   "An&gle Box"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   345
         Left            =   2250
         TabIndex        =   5
         Top             =   570
         Width           =   915
      End
      Begin CommandButton ComSnapToGuide
         BackColor       =   &H00000000&
         Caption         =   "S&nap to"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   870
         TabIndex        =   7
         Top             =   960
         Width           =   765
      End
      Begin CommandButton ComViewFont
         BackColor       =   &H00000000&
         Caption         =   "See font"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   870
         TabIndex        =   11
         Top             =   1260
         Width           =   765
      End
      Begin CommandButton ComBack
         BackColor       =   &H00000000&
         Caption         =   "To bac&k"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   2430
         TabIndex        =   13
         Top             =   1260
         Width           =   735
      End
      Begin CommandButton ComFront
         BackColor       =   &H00000000&
         Caption         =   "To fr&ont"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   1650
         TabIndex        =   12
         Top             =   1260
         Width           =   765
      End
      Begin CommandButton ComCenter
         BackColor       =   &H00000000&
         Caption         =   "C&enter"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   1650
         TabIndex        =   8
         Top             =   960
         Width           =   765
      End
      Begin CommandButton ComColor
         BackColor       =   &H00000000&
         Caption         =   "Colo&r"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   2430
         TabIndex        =   9
         Top             =   960
         Width           =   735
      End
      Begin CommandButton ComView
         BackColor       =   &H00000000&
         Caption         =   "Pre&view"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   120
         TabIndex        =   10
         Top             =   1260
         Width           =   735
      End
      Begin CommandButton ComAddPicture
         BackColor       =   &H00000000&
         Caption         =   "P&icture Box"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   345
         Left            =   1170
         TabIndex        =   4
         Top             =   570
         Width           =   975
      End
      Begin CommandButton ComDeleteText
         BackColor       =   &H00000000&
         Caption         =   "&Delete"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   285
         Left            =   120
         TabIndex        =   6
         Top             =   960
         Width           =   735
      End
      Begin TextBox LineText
         Height          =   285
         Left            =   120
         TabIndex        =   2
         Tag             =   "10"
         Text            =   "Text1"
         Top             =   240
         Width           =   3045
      End
      Begin CommandButton ComAddText
         BackColor       =   &H00000000&
         Caption         =   "&Text Box"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   345
         Left            =   120
         TabIndex        =   3
         Top             =   570
         Width           =   945
      End
   End
   Begin PictureBox RulerVHold
      BackColor       =   &H00808080&
      BorderStyle     =   0
      Height          =   4365
      Left            =   90
      ScaleMode       =   5
      TabIndex        =   42
      Top             =   2130
      Width           =   345
      Begin PictureBox RulerV
         AutoSize        =   -1   'True
         BorderStyle     =   0
         Height          =   14400
         Left            =   0
         Picture         =   PDesign.FRX:0750
         ScaleMode       =   1
         TabIndex        =   54
         TabStop         =   0   'False
         Top             =   -30
         Width           =   345
         Begin Shape Shape1
            BackColor       =   &H00000000&
            BackStyle       =   1
            Height          =   45
            Left            =   0
            Shape           =   2
            Top             =   30
            Width           =   225
         End
      End
   End
   Begin PictureBox RulerHHold
      BackColor       =   &H00808080&
      BorderStyle     =   0
      Height          =   315
      Left            =   390
      ScaleMode       =   5
      TabIndex        =   41
      Top             =   1830
      Width           =   8685
      Begin PictureBox RulerH
         AutoSize        =   -1   'True
         BorderStyle     =   0
         Height          =   330
         Left            =   0
         Picture         =   PDesign.FRX:658A
         ScaleMode       =   1
         TabIndex        =   55
         TabStop         =   0   'False
         Top             =   0
         Width           =   10845
         Begin Shape Shape2
            BackColor       =   &H00000000&
            BackStyle       =   1
            Height          =   195
            Left            =   60
            Shape           =   2
            Top             =   120
            Width           =   45
         End
      End
   End
   Begin Label LabelAngle
      Alignment       =   2
      BorderStyle     =   1
      Caption         =   "0"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   840
      TabIndex        =   65
      Top             =   1560
      Width           =   465
   End
   Begin Label Label1
      Alignment       =   1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Register Soon!  "
      ForeColor       =   &H00800000&
      Height          =   225
      Left            =   30
      TabIndex        =   59
      Top             =   1620
      Width           =   3195
   End
   Begin Line Line2
      BorderColor     =   &H00E0FFFF&
      BorderWidth     =   2
      X1              =   -120
      X2              =   9091
      Y1              =   6510
      Y2              =   6510
   End
   Begin Line Line1
      BorderColor     =   &H00E0FFFF&
      BorderWidth     =   2
      X1              =   9091
      X2              =   9091
      Y1              =   1860
      Y2              =   6510
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [PDesign] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [PDesign] [event-tail] ff23 000001220000000000000000c1230000f923000091210000c9210000000071228923000000000000000000000000 (raw, not a design property)
' [PDesign] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [ScrollAngle] [event-tail] ff9 492c00000000000000000000000000000000 (raw, not a design property)
' [Picture3] [event-tail] ff0  (raw, not a design property)
' [Picture3] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [PicGuideV] [event-tail] ff0  (raw, not a design property)
' [PicGuideV] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [PicGuideH] [event-tail] ff0  (raw, not a design property)
' [PicGuideH] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [ComStopDraw] [event-tail] ff11 f11e0000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 a11d0000000000000000000000000000000000000000 (raw, not a design property)
' [ComDraw] [event-tail] ff11 011b0000000000000000000000000000000000000000 (raw, not a design property)
' [PicScrollH] [event-tail] ff9 312b00000000000000000000000000000000 (raw, not a design property)
' [Frame6] [event-tail] ff0  (raw, not a design property)
' [ImagePalette] [event-tail] ff12 0000a1240000000000000000000000000000000000000000 (raw, not a design property)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [ComGuideLines] [event-tail] ff11 f91c0000000000000000000000000000000000000000 (raw, not a design property)
' [PicHolder] [event-tail] ff19 0000000000000000e92700000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [PicHolder] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [PicLabel] [event-tail] ff19 0000212800005928912800000000000000000000000000000000291f39297129000000000000 (raw, not a design property)
' [PicLabel] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [StorePicture] [event-tail] ff0  (raw, not a design property)
' [StorePicture] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [PicAngles] [VBX class Rotext: requires the original .VBX; class name inferred from stream]
' [ImageCorners] [event-tail] ff7 0000000000000000312400006924 (raw, not a design property)
' [PicBoxes] [event-tail] ff12 000000000000092741270000000000007927000000000000 (raw, not a design property)
' [PicLines] [event-tail] ff12 000000000000a929e129000000000000192a000000000000 (raw, not a design property)
' [LabelFocus] [event-tail] ff0  (raw, not a design property)
' [Frame3] [event-tail] ff0  (raw, not a design property)
' [Frame7] [event-tail] ff0  (raw, not a design property)
' [Spin2] [VBX class SpinButton: requires the original .VBX; class name inferred from stream]
' [Spin1] [VBX class SpinButton: requires the original .VBX; class name inferred from stream]
' [Frame2] [event-tail] ff0  (raw, not a design property)
' [Option3] [event-tail] ff12 f12500000000000000000000000000000000000000000000 (raw, not a design property)
' [Option2] [event-tail] ff12 b92500000000000000000000000000000000000000000000 (raw, not a design property)
' [Option1] [event-tail] ff12 812500000000000000000000000000000000000000000000 (raw, not a design property)
' [Combo1] [event-tail] ff11 0000d118000000000000000000000000000000000000 (raw, not a design property)
' [Combo2] [event-tail] ff11 00004119000000000000000000000000000000000000 (raw, not a design property)
' [Frame4] [event-tail] ff0  (raw, not a design property)
' [Check3] [event-tail] ff11 a1160000000000000000000000000000000000000000 (raw, not a design property)
' [Check1] [event-tail] ff11 f9150000000000000000000000000000000000000000 (raw, not a design property)
' [Check2] [event-tail] ff11 69160000000000000000000000000000000000000000 (raw, not a design property)
' [Line32] [event-tail] ff0  (raw, not a design property)
' [Line32] [duplicate-suppressed] X1 = 2250   ' [inferred: line endpoints] (same property already emitted)
' [Line32] [event-tail] ff0  (raw, not a design property)
' [Line32] [duplicate-suppressed] X1 = 3090   ' [inferred: line endpoints] (same property already emitted)
' [Line32] [event-tail] ff0  (raw, not a design property)
' [Line32] [duplicate-suppressed] X1 = 2160   ' [inferred: line endpoints] (same property already emitted)
' [Line32] [event-tail] ff0  (raw, not a design property)
' [Line32] [duplicate-suppressed] X1 = 1050   ' [inferred: line endpoints] (same property already emitted)
' [Line32] [event-tail] ff0  (raw, not a design property)
' [Line32] [duplicate-suppressed] X1 = 1140   ' [inferred: line endpoints] (same property already emitted)
' [Line58] [event-tail] ff0  (raw, not a design property)
' [Line58] [duplicate-suppressed] X1 = 150   ' [inferred: line endpoints] (same property already emitted)
' [Line57] [event-tail] ff0  (raw, not a design property)
' [Line57] [duplicate-suppressed] X1 = 2220   ' [inferred: line endpoints] (same property already emitted)
' [Line56] [event-tail] ff0  (raw, not a design property)
' [Line56] [duplicate-suppressed] X1 = 3090   ' [inferred: line endpoints] (same property already emitted)
' [Line55] [event-tail] ff0  (raw, not a design property)
' [Line55] [duplicate-suppressed] X1 = 2310   ' [inferred: line endpoints] (same property already emitted)
' [Line54] [event-tail] ff0  (raw, not a design property)
' [Line54] [duplicate-suppressed] X1 = 120   ' [inferred: line endpoints] (same property already emitted)
' [Label16] [event-tail] ff0  (raw, not a design property)
' [Label15] [event-tail] ff0  (raw, not a design property)
' [PicScroll] [event-tail] ff9 f92a00000000000000000000000000000000 (raw, not a design property)
' [Frame5] [event-tail] ff0  (raw, not a design property)
' [ComField] [event-tail] ff11 891c0000000000000000000000000000000000000000 (raw, not a design property)
' [ComDatabase] [event-tail] ff11 591a0000000000000000000000000000000000000000 (raw, not a design property)
' [ComSetup] [event-tail] ff11 811e0000000000000000000000000000000000000000 (raw, not a design property)
' [ComW] [event-tail] ff11 d11f0000000000000000000000000000000000000000 (raw, not a design property)
' [ComH] [event-tail] ff11 311d0000000000000000000000000000000000000000 (raw, not a design property)
' [TextH] [event-tail] ff17 000000000000992d000000000000000000000000d12d000000000000000000000000 (raw, not a design property)
' [TextW] [event-tail] ff17 000000000000092e000000000000000000000000412e000000000000000000000000 (raw, not a design property)
' [ComNew] [event-tail] ff11 d91d0000000000000000000000000000000000000000 (raw, not a design property)
' [ComClose] [event-tail] ff11 b1190000000000000000000000000000000000000000 (raw, not a design property)
' [ComPrint] [event-tail] ff11 111e0000000000000000000000000000000000000000 (raw, not a design property)
' [ComLoad] [event-tail] ff11 691d0000000000000000000000000000000000000000 (raw, not a design property)
' [ComSave] [event-tail] ff11 491e0000000000000000000000000000000000000000 (raw, not a design property)
' [Line53] [event-tail] ff0  (raw, not a design property)
' [Line53] [duplicate-suppressed] X1 = 1860   ' [inferred: line endpoints] (same property already emitted)
' [Line52] [event-tail] ff0  (raw, not a design property)
' [Line52] [duplicate-suppressed] X1 = 1860   ' [inferred: line endpoints] (same property already emitted)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [ComAddAngle] [event-tail] ff11 d9160000000000000000000000000000000000000000 (raw, not a design property)
' [ComSnapToGuide] [event-tail] ff11 b91e0000000000000000000000000000000000000000 (raw, not a design property)
' [ComViewFont] [event-tail] ff11 991f0000000000000000000000000000000000000000 (raw, not a design property)
' [ComBack] [event-tail] ff11 99180000000000000000000000000000000000000000 (raw, not a design property)
' [ComFront] [event-tail] ff11 c11c0000000000000000000000000000000000000000 (raw, not a design property)
' [ComCenter] [event-tail] ff11 79190000000000000000000000000000000000000000 (raw, not a design property)
' [ComColor] [event-tail] ff11 e9190000000000000000000000000000000000000000 (raw, not a design property)
' [ComView] [event-tail] ff11 611f0000000000000000000000000000000000000000 (raw, not a design property)
' [ComAddPicture] [event-tail] ff11 b9170000000000000000000000000000000000000000 (raw, not a design property)
' [ComDeleteText] [event-tail] ff11 911a0000000000000000000000000000000000000000 (raw, not a design property)
' [LineText] [event-tail] ff17 d9240000000011254925000000000000000000000000000000000000000000000000 (raw, not a design property)
' [ComAddText] [event-tail] ff11 29180000000000000000000000000000000000000000 (raw, not a design property)
' [RulerVHold] [event-tail] ff0  (raw, not a design property)
' [RulerVHold] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [RulerV] [event-tail] ff19 0000000000000000d92b00000000000000000000000000000000112c00000000000000000000 (raw, not a design property)
' [RulerV] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Shape1] [event-tail] ff0  (raw, not a design property)
' [RulerHHold] [event-tail] ff0  (raw, not a design property)
' [RulerHHold] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [RulerH] [event-tail] ff19 0000000000000000692b00000000000000000000000000000000a12b00000000000000000000 (raw, not a design property)
' [RulerH] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [LabelAngle] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Line2] [event-tail] ff0  (raw, not a design property)
' [Line2] [duplicate-suppressed] X1 = -120   ' [inferred: line endpoints] (same property already emitted)
' [Line1] [event-tail] ff0  (raw, not a design property)
' [Line1] [duplicate-suppressed] X1 = 9091   ' [inferred: line endpoints] (same property already emitted)

Sub PDesign_Proc0()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
End Sub

Sub Check1_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CheckBox¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0032) Then  ' @0xa
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    ElseIf (((global_0034 <> 0) And (global_0034 <> 3))) Then  ' @0x18
        global_0032 = 1  ' @0x32
        var_seg8_0038.prop_13 = (0)  ' @0x3a
        global_0032 = 0  ' @0x48
        Beep  ' @0x50
    Else
        global_003e.prop_08 = 11  ' @0x5e
        If (global_0040) Then  ' @0x6e
            For local_0042 = 1 To global_0044  ' @0x78
                var_seg8_004e(var_seg8_0046(local_0042)).prop_0a = (0)  ' @0x8a
            Next local_0042  ' @0xa6
            For local_0042 = 1 To global_0044  ' @0xb2
                If ((var_seg8_0038.prop_13 = 1)) Then  ' @0xc4
                    var_seg8_004e(var_seg8_0046(local_0042)).prop_0e = (-1)  ' @0xd8
                Else
                    var_seg8_004e(var_seg8_0046(local_0042)).prop_0e = (0)  ' @0xfc
                End If
                global_0052 = 1  ' @0x11c
            Next local_0042  ' @0x124
            For local_0042 = 1 To global_0044  ' @0x130
                var_seg8_004e(var_seg8_0046(local_0042)).prop_0a = (-1)  ' @0x142
            Next local_0042  ' @0x160
            global_003e.prop_08 = (0)  ' @0x16c
        Else
            Call PDesign_Proc90()  ' @0x184
            If ((global_0034 <> 3)) Then  ' @0x18c
                global_0034 = 0
            End If
            If ((global_0034 = 0)) = False Then GoTo @0x20a  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x1a0
            If ((var_seg8_0038.prop_13 = 1)) Then  ' @0x1ae
                var_seg8_004e(global_0054).prop_0e = (-1)  ' @0x1c2
            Else
                var_seg8_004e(global_0054).prop_0e = (0)  ' @0x1e0
            End If
            Call seg5_Proc11(var_seg8_0054)  ' @0x1fa
            GoTo Label_0274  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x206
            If ((global_0034 = 3)) = False Then GoTo Label_0274  ' «O¯d¼ÐÅÒ¡Gunreachable_part
            If ((var_seg8_0038.prop_13 = 1)) Then  ' @0x218
                var_seg8_005a(global_0056).prop_0e = (-1)  ' @0x22c
            Else
                var_seg8_005a(global_0056).prop_0e = (0)  ' @0x24a
            End If
            Call seg5_Proc1(var_seg8_0056)  ' @0x264
            Label_0274:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            global_003e.prop_08 = (0)  ' @0x274
            If (var_seg8_0060.prop_08) Then  ' @0x282
            End If
            global_0052 = 1  ' @0x2ac
        End If
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Check2_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CheckBox¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0032) Then  ' @0x2bc
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    ElseIf (((global_0034 <> 0) And (global_0034 <> 3))) Then  ' @0x2ca
        global_0032 = 1  ' @0x2e2
        var_seg8_0066.prop_13 = (0)  ' @0x2ea
        global_0032 = 0  ' @0x2f8
        Beep  ' @0x300
    Else
        global_003e.prop_08 = 11  ' @0x30e
        If (global_0040) Then  ' @0x31e
            For local_006a = 1 To global_0044  ' @0x328
                var_seg8_004e(var_seg8_0046(local_006a)).prop_0a = (0)  ' @0x33a
            Next local_006a  ' @0x356
            For local_006a = 1 To global_0044  ' @0x362
                If ((var_seg8_0066.prop_13 = 1)) Then  ' @0x374
                    var_seg8_004e(var_seg8_0046(local_006a)).prop_0f = (-1)  ' @0x388
                Else
                    var_seg8_004e(var_seg8_0046(local_006a)).prop_0f = (0)  ' @0x3ac
                End If
                global_0052 = 1  ' @0x3cc
            Next local_006a  ' @0x3d4
            For local_006a = 1 To global_0044  ' @0x3e0
                var_seg8_004e(var_seg8_0046(local_006a)).prop_0a = (-1)  ' @0x3f2
            Next local_006a  ' @0x410
            global_003e.prop_08 = (0)  ' @0x41c
        Else
            Call PDesign_Proc90()  ' @0x434
            If ((global_0034 <> 3)) Then  ' @0x43c
                global_0034 = 0
            End If
            If ((global_0034 = 0)) = False Then GoTo @0x4ba  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x450
            If ((var_seg8_0066.prop_13 = 1)) Then  ' @0x45e
                var_seg8_004e(global_0054).prop_0f = (-1)  ' @0x472
            Else
                var_seg8_004e(global_0054).prop_0f = (0)  ' @0x490
            End If
            Call seg5_Proc11(var_seg8_0054)  ' @0x4aa
            GoTo Label_0524  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x4b6
            If ((global_0034 = 3)) = False Then GoTo Label_0524  ' «O¯d¼ÐÅÒ¡Gunreachable_part
            If ((var_seg8_0066.prop_13 = 1)) Then  ' @0x4c8
                var_seg8_005a(global_0056).prop_0f = (-1)  ' @0x4dc
            Else
                var_seg8_005a(global_0056).prop_0f = (0)  ' @0x4fa
            End If
            Call seg5_Proc1(var_seg8_0056)  ' @0x514
            Label_0524:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            global_003e.prop_08 = (0)  ' @0x524
            If (var_seg8_0060.prop_08) Then  ' @0x532
            End If
            global_0052 = 1  ' @0x55c
        End If
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Check3_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CheckBox¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0032) Then  ' @0x56c
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    ElseIf (((global_0034 <> 0) And (global_0034 <> 3))) Then  ' @0x57a
        global_0032 = 1  ' @0x594
        var_seg8_006e.prop_13 = (0)  ' @0x59c
        global_0032 = 0  ' @0x5aa
        Beep  ' @0x5b2
    Else
        global_003e.prop_08 = 11  ' @0x5c0
        If (global_0040) Then  ' @0x5d0
            For local_0072 = 1 To global_0044  ' @0x5da
                var_seg8_004e(var_seg8_0046(local_0072)).prop_0a = (0)  ' @0x5ec
            Next local_0072  ' @0x608
            For local_0072 = 1 To global_0044  ' @0x614
                If ((var_seg8_006e.prop_13 = 1)) Then  ' @0x626
                    var_seg8_004e(var_seg8_0046(local_0072)).prop_11 = (-1)  ' @0x63a
                Else
                    var_seg8_004e(var_seg8_0046(local_0072)).prop_11 = (0)  ' @0x65e
                End If
                global_0052 = 1  ' @0x67e
            Next local_0072  ' @0x686
            For local_0072 = 1 To global_0044  ' @0x692
                var_seg8_004e(var_seg8_0046(local_0072)).prop_0a = (-1)  ' @0x6a4
            Next local_0072  ' @0x6c2
            global_003e.prop_08 = (0)  ' @0x6ce
        Else
            Call PDesign_Proc90()  ' @0x6e6
            If ((global_0034 <> 3)) Then  ' @0x6ee
                global_0034 = 0
            End If
            If ((global_0034 = 0)) = False Then GoTo @0x76c  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x702
            If ((var_seg8_006e.prop_13 = 1)) Then  ' @0x710
                var_seg8_004e(global_0054).prop_11 = (-1)  ' @0x724
            Else
                var_seg8_004e(global_0054).prop_11 = (0)  ' @0x742
            End If
            Call seg5_Proc11(var_seg8_0054)  ' @0x75c
            GoTo Label_07d6  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x768
            If ((global_0034 = 3)) = False Then GoTo Label_07d6  ' «O¯d¼ÐÅÒ¡Gunreachable_part
            If ((var_seg8_006e.prop_13 = 1)) Then  ' @0x77a
                var_seg8_005a(global_0056).prop_11 = (-1)  ' @0x78e
            Else
                var_seg8_005a(global_0056).prop_11 = (0)  ' @0x7ac
            End If
            Call seg5_Proc1(var_seg8_0056)  ' @0x7c6
            Label_07d6:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            global_003e.prop_08 = (0)  ' @0x7d6
            If (var_seg8_0060.prop_08) Then  ' @0x7e4
            End If
            global_0052 = 1  ' @0x80e
        End If
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub ComAddAngle_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0074 <> 21953)) Then  ' @0x81e
    End If
    If (((global_0076 >= 10) Or ((global_0074 <> 21953) And (global_0076 >= 2)))) Then  ' @0x834
        Beep
    Else
        global_003e.prop_08 = 11  ' @0x864
        local_0078 = global_0056  ' @0x874
        Call PDesign_Proc90()  ' @0x87e
        global_0076 = (global_0076 + 1)  ' @0x886
        global_0056 = global_0076  ' @0x894
        var_seg8_005a(global_0056).prop_0d = var_seg8_005a(local_0078).prop_0d  ' @0x89e
        var_seg8_005a(global_0056).prop_12 = var_seg8_005a(local_0078).prop_12  ' @0x8c0
        var_seg8_005a(global_0056).prop_11 = var_seg8_005a(local_0078).prop_11  ' @0x8e2
        var_seg8_005a(global_0056).prop_0e = var_seg8_005a(local_0078).prop_0e  ' @0x904
        var_seg8_005a(global_0056).prop_0f = var_seg8_005a(local_0078).prop_0f  ' @0x926
        var_seg8_005a(global_0056).prop_04 = var_seg8_005a(local_0078).prop_04  ' @0x948
        var_seg8_005a(global_0056).prop_17 = var_seg8_005a(local_0078).prop_17  ' @0x96a
        var_seg8_007a(global_0056) = "Blank Line"  ' @0x98c
        var_seg8_005a(global_0056).prop_0c = var_seg8_007a(global_0056)  ' @0x9ac
        global_0034 = 3  ' @0x9ca
        var_seg8_0060.prop_0b = var_seg8_007a(global_0056)  ' @0x9d2
        Call seg5_Proc15(var_seg8_0056)  ' @0x9e8
        Call PDesign_Proc59(var_seg8_0056)  ' @0x9f4
        Call seg5_Proc1(var_seg8_0056)  ' @0xa00
        Call PDesign_Proc101()  ' @0xa0c
        var_seg8_005a(global_0056).prop_0a = (-1)  ' @0xa14
        If (var_seg8_0060.prop_08) Then  ' @0xa2c
        End If
        global_0052 = 1  ' @0xa56
        global_003e.prop_08 = (0)  ' @0xa5e
    End If
End Sub

Sub ComAddPicture_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    On Error GoTo @0xfffe  ' @0xa74
    If ((global_0074 <> 21953)) Then  ' @0xa7a
    End If
    If (((global_0080 >= 10) Or ((global_0074 <> 21953) And (global_0080 >= 2)))) Then  ' @0xa90
        Beep
    Else
        global_0082 = 0  ' @0xac0
        global_0086.method_15(1)  ' @0xac8¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
        If ((var_seg8_0088 = "")) Then  ' @0xae8
            GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
        Else
            global_008a = 5  ' @0xb02
            global_003e.prop_08 = 11  ' @0xb0a
            global_008e.method_15(1)  ' @0xb1a¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
            If ((var_seg8_0090 <> "")) Then  ' @0xb3a
                Call PDesign_Proc90()  ' @0xb50
                global_0080 = (global_0080 + 1)  ' @0xb58
                global_0092 = global_0080  ' @0xb66
                var_seg8_0096(global_0092).prop_23 = (-1)  ' @0xb70
                var_seg8_0096(global_0092) = LoadPicture((var_seg8_0090 & var_seg8_0088))  ' @0xb88
                var_seg8_0096(global_0092).prop_06 = ((var_seg8_009c.prop_08 / 2) - (var_seg8_0096(global_0092).prop_08 / 2))  ' @0xbac
                var_seg8_0096(global_0092).prop_05 = ((var_seg8_009c.prop_07 / 2) - (var_seg8_0096(global_0092).prop_07 / 2))  ' @0xbe8
                Call PDesign_Proc61(var_seg8_0092)  ' @0xc24
                var_seg8_0096(global_0092).prop_23 = (0)  ' @0xc30
                If ((var_seg8_0088 = ".WMF")) Then  ' @0xc46
                    var_seg8_0096(global_0092).prop_07 = 1  ' @0xc60
                    var_seg8_0096(global_0092).prop_08 = 1  ' @0xc76
                End If
                var_seg8_0096(global_0092).prop_0a = (-1)  ' @0xc90
                var_seg8_00a0(global_0092) = (var_seg8_0090 & var_seg8_0088)  ' @0xca8
                global_0034 = 1  ' @0xcbe
                Call seg5_Proc13(var_seg8_0092)  ' @0xcc6
                global_0052 = 1  ' @0xcd2
            End If
            If (var_seg8_0060.prop_08) Then  ' @0xcde
            End If
        End If
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub ComAddText_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0074 <> 21953)) Then  ' @0xd10
    End If
    If ((global_00a6 >= 60)) Then  ' @0xd26
        Beep
    Else
        global_003e.prop_08 = 11  ' @0xd3e
        local_00a8 = global_0054  ' @0xd4e
        Call PDesign_Proc90()  ' @0xd58
        global_00a6 = (global_00a6 + 1)  ' @0xd60
        global_0054 = global_00a6  ' @0xd6e
        var_seg8_004e(global_0054).prop_0c = var_seg8_004e(local_00a8).prop_0c  ' @0xd78
        var_seg8_004e(global_0054).prop_0d = var_seg8_004e(local_00a8).prop_0d  ' @0xd9a
        var_seg8_004e(global_0054).prop_11 = var_seg8_004e(local_00a8).prop_11  ' @0xdbc
        var_seg8_004e(global_0054).prop_0e = var_seg8_004e(local_00a8).prop_0e  ' @0xdde
        var_seg8_004e(global_0054).prop_0f = var_seg8_004e(local_00a8).prop_0f  ' @0xe00
        var_seg8_004e(global_0054).prop_04 = var_seg8_004e(local_00a8).prop_04  ' @0xe22
        var_seg8_00aa(global_0054) = "Blank Line"  ' @0xe44
        var_seg8_004e(global_0054).prop_00 = var_seg8_00aa(global_0054)  ' @0xe64
        global_0034 = 0  ' @0xe82
        var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0xe8a
        Call PDesign_Proc60(var_seg8_0054)  ' @0xea0
        Call PDesign_Proc101()  ' @0xeac
        Call seg5_Proc11(var_seg8_0054)  ' @0xeb4
        var_seg8_004e(global_0054).prop_0a = (-1)  ' @0xec0
        If (var_seg8_0060.prop_08) Then  ' @0xed8
        End If
        global_0052 = 1  ' @0xf02
        global_003e.prop_08 = (0)  ' @0xf0a
    End If
End Sub

Sub ComBack_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0034) = False Then GoTo @0xf2e  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xf20
    GoTo Label_0fae  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xf2a¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        Call seg5_Proc23(var_seg8_0054)  ' @0xf3a
    Case Else
        Select Case seg5_Proc23(var_seg8_0054)
        Case 1
            Call seg5_Proc25(var_seg8_0092)  ' @0xf56
        Case Else
            Select Case seg5_Proc25(var_seg8_0092)
            Case 2
                Call seg5_Proc21(var_seg8_00b0)  ' @0xf72
            Case Else
                Select Case seg5_Proc21(var_seg8_00b0)
                Case 3
                    Call seg5_Proc19(var_seg8_0056)  ' @0xf8e
                Case Else
                    Beep  ' @0xfa2
                End Select
            End Select
        End Select
    End Select
    Label_0fae:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If (var_seg8_0060.prop_08) Then  ' @0xfae
    End If
End Sub

Sub Combo1_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]ComboBox¡]±À©w¡^¡Aindex 1¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0032) Then  ' @0xfe0
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    ElseIf (((global_0034 <> 0) And (global_0034 <> 3))) Then  ' @0xfee
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    Else
        var_seg8_00be.prop_0c = var_seg8_00b8.prop_15(var_seg8_00b8.prop_14)  ' @0x100c
        local_00c4 = GetTextMetrics(var_seg8_00be.prop_13, local_00b4)  ' @0x1028¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x760
        If ((Asc(local_00b4.field_string_1974) And 4)) Then  ' @0x1048
            GoTo Label_1116  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
        ElseIf ((global_0034 = 3)) Then  ' @0x1064
            MsgBox (((Chr$(34) + var_seg8_00b8.prop_15(var_seg8_00b8.prop_14)) + Chr$(34)) + " is not a True Type Font.  Rotating this font could produce unpredictable results."), 48, "ViaPrint"
        End If
        Label_1116:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        global_003e.prop_08 = 11  ' @0x1116
        If ((var_seg8_00c6((var_seg8_00b8.prop_14 + 1), 1) = "")) Then  ' @0x1126
            var_seg8_00cc = var_seg8_004e((0)).prop_0c  ' @0x1150
            local_00ce = var_seg8_004e((0)).prop_0d  ' @0x1166
            var_seg8_004e((0)).prop_0c = var_seg8_00b8.prop_15(var_seg8_00b8.prop_14)  ' @0x117c
            For local_00d0 = 1 To 15  ' @0x119e
                var_seg8_004e((0)).prop_0d = Val(var_seg8_00d2(local_00d0))  ' @0x11b0
                var_seg8_00d8 = LTrim$(var_seg8_004e((0)).prop_0d)  ' @0x11ce
                If ((var_seg8_00da <> var_seg8_00d8)) Then  ' @0x11e6
                    var_seg8_00dc((var_seg8_00b8.prop_14 + 1)) = (var_seg8_00dc((var_seg8_00b8.prop_14 + 1)) + 1)  ' @0x11f6
                    var_seg8_00c6((var_seg8_00b8.prop_14 + 1), var_seg8_00dc((var_seg8_00b8.prop_14 + 1))) = LTrim$(var_seg8_004e((0)).prop_0d)  ' @0x1228
                    var_seg8_00da = var_seg8_00c6((var_seg8_00b8.prop_14 + 1), var_seg8_00dc((var_seg8_00b8.prop_14 + 1)))  ' @0x1268
                End If
            Next local_00d0  ' @0x129e
            var_seg8_004e((0)).prop_0c = var_seg8_00cc  ' @0x12aa
            var_seg8_004e((0)).prop_0d = local_00ce  ' @0x12c0
        End If
        var_seg8_00e4.method_12()  ' @0x12da¡Fmethod_12 ±À©w Clear¡]Tier B ¦WºÙ¡^
        For local_00d0 = 1 To var_seg8_00dc((var_seg8_00b8.prop_14 + 1))  ' @0x12f8
            var_seg8_00e4.method_2(var_seg8_00c6((var_seg8_00b8.prop_14 + 1), local_00d0))  ' @0x131c¡Fmethod_2 ±À©w AddItem¡]Tier B ¦WºÙ¡^
        Next local_00d0  ' @0x1358
        If (global_0040) Then  ' @0x1364
            For local_00d0 = 1 To global_0044  ' @0x136e
                var_seg8_004e(var_seg8_0046(local_00d0)).prop_0a = (0)  ' @0x1380
            Next local_00d0  ' @0x139c
            For local_00d0 = 1 To global_0044  ' @0x13a8
                var_seg8_004e(var_seg8_0046(local_00d0)).prop_0c = var_seg8_00b8.prop_15(var_seg8_00b8.prop_14)  ' @0x13ba
                global_0052 = 1  ' @0x13e4
            Next local_00d0  ' @0x13ec
            For local_00d0 = 1 To global_0044  ' @0x13f8
                var_seg8_004e(var_seg8_0046(local_00d0)).prop_0a = (-1)  ' @0x140a
            Next local_00d0  ' @0x1428
            Call PDesign_Proc45()  ' @0x1434
            global_003e.prop_08 = (0)  ' @0x143c
        Else
            Call PDesign_Proc90()  ' @0x1454
            If ((global_0034 = 0)) = False Then GoTo @0x14f6  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x145c
            var_seg8_004e(global_0054).prop_0c = var_seg8_00b8.prop_15(var_seg8_00b8.prop_14)  ' @0x146a
            Call PDesign_Proc45()  ' @0x148e
            var_seg8_004e(global_0054).prop_0d = Val(var_seg8_00e4.prop_15(var_seg8_00e4.prop_14))  ' @0x1496
            var_seg8_004e(global_0054).method_4()  ' @0x14c0
            Call seg5_Proc11(var_seg8_0054)  ' @0x14e6
            GoTo Label_157e  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x14f2
            If ((global_0034 = 3)) = False Then GoTo Label_157e  ' «O¯d¼ÐÅÒ¡Gunreachable_part
            var_seg8_005a(global_0056).prop_0d = var_seg8_00b8.prop_15(var_seg8_00b8.prop_14)  ' @0x1504
            Call PDesign_Proc45()  ' @0x1528
            var_seg8_005a(global_0056).prop_12 = Val(var_seg8_00e4.prop_15(var_seg8_00e4.prop_14))  ' @0x1530
            Me.method_4()  ' @0x155a
            Call seg5_Proc1(var_seg8_0056)  ' @0x156e
            Label_157e:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            global_003e.prop_08 = (0)  ' @0x157e
        End If
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Combo2_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]ComboBox¡]±À©w¡^¡Aindex 1¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0032) Then  ' @0x1594
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    ElseIf (((global_0034 <> 0) And (global_0034 <> 3))) Then  ' @0x15a2
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    Else
        global_003e.prop_08 = 11  ' @0x15c0
        If (global_0040) Then  ' @0x15d0
            For local_00e8 = 1 To global_0044  ' @0x15da
                var_seg8_004e(var_seg8_0046(local_00e8)).prop_0a = (0)  ' @0x15ec
            Next local_00e8  ' @0x1608
            For local_00e8 = 1 To global_0044  ' @0x1614
                var_seg8_004e(var_seg8_0046(local_00e8)).prop_0d = Val(var_seg8_00e4.prop_15(var_seg8_00e4.prop_14))  ' @0x1626
                var_seg8_004e(var_seg8_0046(local_00e8)).prop_0c = var_seg8_00b8.prop_15(var_seg8_00b8.prop_14)  ' @0x1656
                global_0052 = 1  ' @0x1680
            Next local_00e8  ' @0x1688
            For local_00e8 = 1 To global_0044  ' @0x1694
                var_seg8_004e(var_seg8_0046(local_00e8)).prop_0a = (-1)  ' @0x16a6
            Next local_00e8  ' @0x16c4
            global_003e.prop_08 = (0)  ' @0x16d0
        Else
            Call PDesign_Proc90()  ' @0x16e8
            If ((global_0034 = 0)) = False Then GoTo @0x1782  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x16f0
            var_seg8_004e(global_0054).prop_0d = Val(var_seg8_00e4.prop_15(var_seg8_00e4.prop_14))  ' @0x16fe
            var_seg8_004e(global_0054).prop_0c = var_seg8_00b8.prop_15(var_seg8_00b8.prop_14)  ' @0x1728
            var_seg8_004e(global_0054).method_4()  ' @0x174c
            Call seg5_Proc11(var_seg8_0054)  ' @0x1772
            GoTo Label_17fc  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x177e
            If ((global_0034 = 3)) = False Then GoTo Label_17fc  ' «O¯d¼ÐÅÒ¡Gunreachable_part
            var_seg8_005a(global_0056).prop_12 = var_seg8_00e4.prop_15(var_seg8_00e4.prop_14)  ' @0x1790
            var_seg8_005a(global_0056).prop_0d = var_seg8_00b8.prop_15(var_seg8_00b8.prop_14)  ' @0x17b4
            Me.method_4()  ' @0x17d8
            Call seg5_Proc1(var_seg8_0056)  ' @0x17ec
            Label_17fc:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            global_003e.prop_08 = (0)  ' @0x17fc
        End If
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub ComCenter_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0074 <> 21953)) Then  ' @0x1812
    End If
    global_003e.prop_08 = 11  ' @0x1828
    If (global_0034) = False Then GoTo @0x1846  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x1838
    GoTo Label_19d2  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x1842¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        Call seg5_Proc10(var_seg8_0054)  ' @0x1852
        var_seg8_004e(global_0054).prop_05 = (((var_seg8_009c.prop_07 - var_seg8_004e(global_0054).prop_07) / 2) - 0.02#)  ' @0x185e
        Call seg5_Proc11(var_seg8_0054)  ' @0x18a2
    Case Else
        Select Case seg5_Proc11(var_seg8_0054)
        Case 1
            Call seg5_Proc12(var_seg8_0092)  ' @0x18be
            var_seg8_0096(global_0092).prop_05 = ((var_seg8_009c.prop_07 - var_seg8_0096(global_0092).prop_07) / 2)  ' @0x18ca
            Call seg5_Proc13(var_seg8_0092)  ' @0x18fe
        Case Else
            Select Case seg5_Proc13(var_seg8_0092)
            Case 2
                Call seg5_Proc3(var_seg8_00b0)  ' @0x191a
                var_seg8_00ec(global_00b0).prop_05 = ((var_seg8_009c.prop_07 - var_seg8_00ec(global_00b0).prop_07) / 2)  ' @0x1926
                Call seg5_Proc4(var_seg8_00b0)  ' @0x195a
            Case Else
                If ((seg5_Proc4(var_seg8_00b0) = 3)) Then GoTo @0x1974 Else GoTo @0x19c6
                Call seg5_Proc0(var_seg8_0056)  ' @0x1976
                var_seg8_005a(global_0056).prop_05 = ((var_seg8_009c.prop_07 - var_seg8_005a(global_0056).prop_07) / 2)  ' @0x1982
                Call seg5_Proc1(var_seg8_0056)  ' @0x19b6
                GoTo Label_19d2  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x19c2
            End Select
        End Select
    End Select
    Label_19d2:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_003e.prop_08 = (0)  ' @0x19d2
    If (var_seg8_0060.prop_08) Then  ' @0x19e0
    End If
End Sub

Sub ComClose_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0074 <> 21953)) Then  ' @0x1a12
    End If
    If ((global_0052 > 0)) = False Then GoTo Label_1ae2  ' «O¯d¼ÐÅÒ¡Gcrossing_then_to_else¡F@0x1a28
    global_003e.prop_08 = 11  ' @0x1a36
    local_00f2 = MsgBox((UCase$(var_seg8_00f0) & " Has Changed. Abandon Changes?"), 289, "")  ' @0x1a46
    If ((local_00f2 <> 1)) = False Then GoTo Label_1ae2  ' «O¯d¼ÐÅÒ¡Gexternal_entry_into_body¡F@0x1a8e
    If (var_seg8_0060.prop_08) Then  ' @0x1a9c
    End If
    global_003e.prop_08 = (0)  ' @0x1ac6
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x1ad4
    Label_1ae2:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_00f6.method_16()  ' @0x1ae2¡Fmethod_16 ±À©w Hide¡]Tier B ¦WºÙ¡^
    If (((global_0074 <> 21953) And (global_00f8 = 1))) Then  ' @0x1b00
        global_00fc.method_15(1)  ' @0x1b1a¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    End If
    global_003e.prop_08 = 11  ' @0x1b3e
    global_00f6.method_vt30()  ' @0x1b4e¡Fvtable offset 0x30 method¡A¦WºÙ¥¼©w
    If ((global_00f8 = 1)) Then  ' @0x1b56
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub ComColor_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0074 <> 21953)) Then  ' @0x1b74
    End If
    If (((global_0034 <> 0) And (global_0034 <> 2))) Then  ' @0x1b8a
        Beep
    Else
        global_003e.prop_08 = 11  ' @0x1baa
        global_00fe = 1  ' @0x1bba
        Call PDesign_Proc35(0)  ' @0x1bc2
        var_seg8_0102.prop_09 = (0)  ' @0x1bd0
        var_seg8_0108.prop_06 = (0)  ' @0x1bde
        var_seg8_010e.prop_06 = (0)  ' @0x1bec
        global_003e.prop_08 = (0)  ' @0x1bfa
        var_seg8_0114.prop_0a = (-1)  ' @0x1c08
    End If
End Sub

Sub ComDatabase_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0074 <> 21953)) Then  ' @0x1c20
        global_011a.method_15(1)  ' @0x1c30¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    End If
End Sub

Sub ComDeleteText_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0074 <> 21953)) Then  ' @0x1c62
    End If
    global_003e.prop_08 = 11  ' @0x1c78
    If (global_0034) = False Then GoTo @0x1c96  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x1c88
    GoTo Label_2cc4  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x1c92¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        If ((((global_0054 <> global_00a6) And (global_00a6 > 1)) And (global_0034 = 0))) = False Then GoTo @0x1f24  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x1ca2
        For local_011c = 1 To global_00a6  ' @0x1cc6
            var_seg8_004e(local_011c).prop_0a = (0)  ' @0x1cd8
        Next local_011c  ' @0x1cee
        For local_011c = global_0054 To (global_00a6 - 1)  ' @0x1cfa
            var_seg8_004e(local_011c).prop_0c = var_seg8_004e((local_011c + 1)).prop_0c  ' @0x1d12
            var_seg8_004e(local_011c).prop_0d = var_seg8_004e((local_011c + 1)).prop_0d  ' @0x1d38
            var_seg8_004e(local_011c).prop_11 = var_seg8_004e((local_011c + 1)).prop_11  ' @0x1d5e
            var_seg8_004e(local_011c).prop_0e = var_seg8_004e((local_011c + 1)).prop_0e  ' @0x1d84
            var_seg8_004e(local_011c).prop_0f = var_seg8_004e((local_011c + 1)).prop_0f  ' @0x1daa
            var_seg8_004e(local_011c).prop_04 = var_seg8_004e((local_011c + 1)).prop_04  ' @0x1dd0
            var_seg8_004e(local_011c).prop_06 = var_seg8_004e((local_011c + 1)).prop_06  ' @0x1df6
            var_seg8_004e(local_011c).prop_05 = var_seg8_004e((local_011c + 1)).prop_05  ' @0x1e1c
            var_seg8_00aa(local_011c) = var_seg8_00aa((local_011c + 1))  ' @0x1e42
            Call seg5_Proc10(local_011c)  ' @0x1e5c
        Next local_011c  ' @0x1e68
        var_seg8_004e(global_00a6).prop_0a = (0)  ' @0x1e74
        var_seg8_00aa(global_00a6) = "Blank Line"  ' @0x1e8a
        global_00a6 = (global_00a6 - 1)  ' @0x1eaa
        For local_011c = 1 To global_00a6  ' @0x1eb8
            var_seg8_004e(local_011c).prop_0a = (-1)  ' @0x1eca
        Next local_011c  ' @0x1ee2
        var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0x1eee
        Call PDesign_Proc101()  ' @0x1f04
        Call seg5_Proc11(var_seg8_0054)  ' @0x1f0c
        global_0052 = 1  ' @0x1f18
        GoTo Label_209a  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x1f20
        If ((((global_0054 = global_00a6) And (global_00a6 > 1)) And (global_0034 = 0))) = False Then GoTo Label_2092  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg8_004e(global_0054).prop_0a = (0)  ' @0x1f48
        var_seg8_004e(global_0054).prop_0c = var_seg8_004e((0)).prop_0c  ' @0x1f5e
        var_seg8_004e(global_0054).prop_0d = var_seg8_004e((0)).prop_0d  ' @0x1f7e
        var_seg8_004e(global_0054).prop_11 = var_seg8_004e((0)).prop_11  ' @0x1f9e
        var_seg8_004e(global_0054).prop_0e = var_seg8_004e((0)).prop_0e  ' @0x1fbe
        var_seg8_004e(global_0054).prop_0f = var_seg8_004e((0)).prop_0f  ' @0x1fde
        var_seg8_004e(global_0054).prop_04 = var_seg8_004e((0)).prop_04  ' @0x1ffe
        var_seg8_00aa(global_0054) = "Blank Line"  ' @0x201e
        global_00a6 = (global_00a6 - 1)  ' @0x203e
        global_0054 = (global_0054 - 1)  ' @0x204c
        Call PDesign_Proc101()  ' @0x205a
        Call seg5_Proc11(var_seg8_0054)  ' @0x2062
        var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0x206e
        global_0052 = 1  ' @0x2084
        GoTo Label_209a  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x208c
        Label_2092:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        Beep  ' @0x2092
        Label_209a:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        If ((global_0080 = 0)) Then  ' @0x209a
            var_seg8_0060.prop_08 = (-1)
        End If
        If (var_seg8_0060.prop_08) Then  ' @0x20b6
        End If
    Case Else
        Select Case var_seg8_0060.method_19()
        Case 1
            If ((((global_0092 <> global_0080) And (global_0080 > 1)) And (global_0034 = 1))) = False Then GoTo @0x2312  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x20f0
            Call seg5_Proc12(var_seg8_0092)  ' @0x2114
            For local_011c = 1 To global_0080  ' @0x2120
                var_seg8_0096(local_011c).prop_0a = (0)  ' @0x2132
            Next local_011c  ' @0x2148
            For local_011c = global_0092 To (global_0080 - 1)  ' @0x2154
                var_seg8_0096(local_011c).prop_06 = var_seg8_0096((local_011c + 1)).prop_06  ' @0x216c
                var_seg8_0096(local_011c).prop_05 = var_seg8_0096((local_011c + 1)).prop_05  ' @0x2192
                var_seg8_0096(local_011c).prop_07 = var_seg8_0096((local_011c + 1)).prop_07  ' @0x21b8
                var_seg8_0096(local_011c).prop_08 = var_seg8_0096((local_011c + 1)).prop_08  ' @0x21de
                var_seg8_0096(local_011c).prop_03 = var_seg8_0096((local_011c + 1)).prop_03  ' @0x2204
                var_seg8_00a0(local_011c) = var_seg8_00a0((local_011c + 1))  ' @0x222a
                Call PDesign_Proc92(local_011c)  ' @0x2244
                Call seg5_Proc12(local_011c)  ' @0x2250
            Next local_011c  ' @0x225c
            var_seg8_0096(global_0080).prop_03 = LoadPicture("")  ' @0x2268
            var_seg8_00a0(global_0080) = ""  ' @0x2290
            global_0080 = (global_0080 - 1)  ' @0x22a6
            For local_011c = 1 To global_0080  ' @0x22b4
                var_seg8_0096(local_011c).prop_0a = (-1)  ' @0x22c6
            Next local_011c  ' @0x22de
            global_0034 = 0  ' @0x22ea
            Call PDesign_Proc101()  ' @0x22f2
            Call seg5_Proc11(var_seg8_0054)  ' @0x22fa
            global_0052 = 1  ' @0x2306
            GoTo Label_23d6  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x230e
            If ((((global_0092 = global_0080) And (global_0080 > 0)) And (global_0034 = 1))) = False Then GoTo Label_23ce  ' «O¯d¼ÐÅÒ¡Gunreachable_part
            Call seg5_Proc12(var_seg8_0092)  ' @0x2336
            var_seg8_0096(global_0080).prop_0a = (0)  ' @0x2342
            var_seg8_0096(global_0080).prop_03 = LoadPicture("")  ' @0x2358
            var_seg8_00a0(global_0080) = ""  ' @0x2380
            global_0080 = (global_0080 - 1)  ' @0x2396
            global_0034 = 0  ' @0x23a4
            Call PDesign_Proc101()  ' @0x23ac
            Call seg5_Proc11(var_seg8_0054)  ' @0x23b4
            global_0052 = 1  ' @0x23c0
            GoTo Label_23d6  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x23c8
            Label_23ce:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            Beep  ' @0x23ce
            Label_23d6:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            If (var_seg8_0060.prop_08) Then  ' @0x23d6
            End If
        Case 2
            If ((((global_00b0 <> global_011e) And (global_011e > 1)) And (global_0034 = 2))) = False Then GoTo @0x2634  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x2410
            Call seg5_Proc3(var_seg8_00b0)  ' @0x2434
            For local_011c = 1 To global_011e  ' @0x2440
                var_seg8_00ec(local_011c).prop_0a = (0)  ' @0x2452
            Next local_011c  ' @0x2468
            For local_011c = global_00b0 To (global_011e - 1)  ' @0x2474
                var_seg8_00ec(local_011c).prop_06 = var_seg8_00ec((local_011c + 1)).prop_06  ' @0x248c
                var_seg8_00ec(local_011c).prop_05 = var_seg8_00ec((local_011c + 1)).prop_05  ' @0x24b2
                var_seg8_00ec(local_011c).prop_07 = var_seg8_00ec((local_011c + 1)).prop_07  ' @0x24d8
                var_seg8_00ec(local_011c).prop_08 = var_seg8_00ec((local_011c + 1)).prop_08  ' @0x24fe
                var_seg8_00ec(local_011c).prop_1f = var_seg8_00ec((local_011c + 1)).prop_1f  ' @0x2524
                var_seg8_00ec(local_011c).prop_03 = var_seg8_00ec((local_011c + 1)).prop_03  ' @0x254a
                Call seg5_Proc3(local_011c)  ' @0x2570
            Next local_011c  ' @0x257c
            var_seg8_00ec(global_011e).prop_1f = var_seg8_00ec((0)).prop_1f  ' @0x2588
            var_seg8_00ec(global_011e).prop_03 = var_seg8_00ec((0)).prop_03  ' @0x25a8
            global_011e = (global_011e - 1)  ' @0x25c8
            For local_011c = 1 To global_011e  ' @0x25d6
                var_seg8_00ec(local_011c).prop_0a = (-1)  ' @0x25e8
            Next local_011c  ' @0x2600
            global_0034 = 0  ' @0x260c
            Call PDesign_Proc101()  ' @0x2614
            Call seg5_Proc11(var_seg8_0054)  ' @0x261c
            global_0052 = 1  ' @0x2628
            GoTo Label_26fa  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x2630
            If ((((global_00b0 = global_011e) And (global_011e > 0)) And (global_0034 = 2))) = False Then GoTo Label_26f2  ' «O¯d¼ÐÅÒ¡Gunreachable_part
            Call seg5_Proc3(var_seg8_00b0)  ' @0x2658
            var_seg8_00ec(global_011e).prop_0a = (0)  ' @0x2664
            var_seg8_00ec(global_011e).prop_1f = var_seg8_00ec((0)).prop_1f  ' @0x267a
            var_seg8_00ec(global_011e).prop_03 = var_seg8_00ec((0)).prop_03  ' @0x269a
            global_011e = (global_011e - 1)  ' @0x26ba
            global_0034 = 0  ' @0x26c8
            Call PDesign_Proc101()  ' @0x26d0
            Call seg5_Proc11(var_seg8_0054)  ' @0x26d8
            global_0052 = 1  ' @0x26e4
            GoTo Label_26fa  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x26ec
            Label_26f2:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            Beep  ' @0x26f2
            Label_26fa:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            If (var_seg8_0060.prop_08) Then  ' @0x26fa
            End If
        Case 3
            If ((((global_0056 <> global_0076) And (global_0076 > 1)) And (global_0034 = 3))) = False Then GoTo @0x2a6c  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x2734
            For local_011c = 1 To global_0076  ' @0x2758
                var_seg8_005a(local_011c).prop_0a = (0)  ' @0x276a
            Next local_011c  ' @0x2780
            For local_011c = global_0056 To (global_0076 - 1)  ' @0x278c
                var_seg8_005a(local_011c).prop_0d = var_seg8_005a((local_011c + 1)).prop_0d  ' @0x27a4
                var_seg8_005a(local_011c).prop_12 = var_seg8_005a((local_011c + 1)).prop_12  ' @0x27ca
                var_seg8_005a(local_011c).prop_11 = var_seg8_005a((local_011c + 1)).prop_11  ' @0x27f0
                var_seg8_005a(local_011c).prop_0e = var_seg8_005a((local_011c + 1)).prop_0e  ' @0x2816
                var_seg8_005a(local_011c).prop_0f = var_seg8_005a((local_011c + 1)).prop_0f  ' @0x283c
                var_seg8_005a(local_011c).prop_04 = var_seg8_005a((local_011c + 1)).prop_04  ' @0x2862
                var_seg8_005a(local_011c).prop_06 = var_seg8_005a((local_011c + 1)).prop_06  ' @0x2888
                var_seg8_005a(local_011c).prop_05 = var_seg8_005a((local_011c + 1)).prop_05  ' @0x28ae
                var_seg8_005a(local_011c).prop_07 = var_seg8_005a((local_011c + 1)).prop_07  ' @0x28d4
                var_seg8_005a(local_011c).prop_08 = var_seg8_005a((local_011c + 1)).prop_08  ' @0x28fa
                var_seg8_005a(local_011c).prop_17 = var_seg8_005a((local_011c + 1)).prop_17  ' @0x2920
                var_seg8_007a(local_011c) = var_seg8_007a((local_011c + 1))  ' @0x2946
                Call seg5_Proc0(local_011c)  ' @0x2960
            Next local_011c  ' @0x296c
            var_seg8_005a(global_0076).prop_0a = (0)  ' @0x2978
            var_seg8_005a(global_0076).prop_17 = (0)  ' @0x298e
            var_seg8_007a(global_0076) = "Blank Line"  ' @0x29a4
            global_0076 = (global_0076 - 1)  ' @0x29c4
            For local_011c = 1 To global_0076  ' @0x29d2
                var_seg8_005a(local_011c).prop_0a = (-1)  ' @0x29e4
                var_seg8_005a(local_011c).method_4()  ' @0x29fc
            Next local_011c  ' @0x2a22
            global_0034 = 0  ' @0x2a2e
            var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0x2a36
            Call PDesign_Proc101()  ' @0x2a4c
            Call seg5_Proc11(var_seg8_0054)  ' @0x2a54
            global_0052 = 1  ' @0x2a60
            GoTo Label_2c8a  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x2a68
            If ((((global_0056 = global_0076) And (global_0076 > 0)) And (global_0034 = 3))) = False Then GoTo Label_2c82  ' «O¯d¼ÐÅÒ¡Gunreachable_part
            var_seg8_005a(global_0056).prop_0a = (0)  ' @0x2a90
            var_seg8_005a(global_0056).prop_0d = var_seg8_005a((0)).prop_0d  ' @0x2aa6
            var_seg8_005a(global_0056).prop_12 = var_seg8_005a((0)).prop_12  ' @0x2ac6
            var_seg8_005a(global_0056).prop_11 = var_seg8_005a((0)).prop_11  ' @0x2ae6
            var_seg8_005a(global_0056).prop_0e = var_seg8_005a((0)).prop_0e  ' @0x2b06
            var_seg8_005a(global_0056).prop_0f = var_seg8_005a((0)).prop_0f  ' @0x2b26
            var_seg8_005a(global_0056).prop_04 = var_seg8_005a((0)).prop_04  ' @0x2b46
            var_seg8_005a(global_0056).prop_06 = var_seg8_005a((0)).prop_06  ' @0x2b66
            var_seg8_005a(global_0056).prop_05 = var_seg8_005a((0)).prop_05  ' @0x2b86
            var_seg8_005a(global_0056).prop_07 = var_seg8_005a((0)).prop_07  ' @0x2ba6
            var_seg8_005a(global_0056).prop_08 = var_seg8_005a((0)).prop_08  ' @0x2bc6
            var_seg8_005a(global_0056).prop_17 = var_seg8_005a((0)).prop_17  ' @0x2be6
            var_seg8_007a(global_0056) = "Blank Line"  ' @0x2c06
            global_0076 = (global_0076 - 1)  ' @0x2c26
            global_0056 = (global_0056 - 1)  ' @0x2c34
            global_0034 = 0  ' @0x2c42
            var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0x2c4a
            Call PDesign_Proc101()  ' @0x2c60
            Call seg5_Proc11(var_seg8_0054)  ' @0x2c68
            global_0052 = 1  ' @0x2c74
            GoTo Label_2c8a  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x2c7c
            Label_2c82:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            Beep  ' @0x2c82
            Label_2c8a:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            If (var_seg8_0060.prop_08) Then  ' @0x2c8a
            End If
        Case Else
            GoTo Label_2cc4  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x2cb4
        End Select
    End Select
    Label_2cc4:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_003e.prop_08 = (0)  ' @0x2cc4
End Sub

Sub ComDraw_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0074 <> 21953)) Then  ' @0x2cda
    End If
    If ((global_011e = 60)) Then  ' @0x2cf0
        Beep
    Else
        global_003e.prop_08 = 11  ' @0x2d08
        global_011e = (global_011e + 1)  ' @0x2d18
        var_seg8_00ec(global_011e).prop_06 = var_seg8_004e(61).prop_06  ' @0x2d26
        var_seg8_00ec(global_011e).prop_05 = var_seg8_004e(61).prop_05  ' @0x2d48
        var_seg8_00ec(global_011e).prop_07 = var_seg8_004e(61).prop_07  ' @0x2d6a
        var_seg8_00ec(global_011e).prop_08 = var_seg8_004e(61).prop_08  ' @0x2d8c
        var_seg8_00ec(global_011e).prop_0a = (-1)  ' @0x2dae
        global_00b0 = global_011e  ' @0x2dc6
        global_0034 = 2  ' @0x2dd0
        global_0120 = 0  ' @0x2dd8
        global_0040 = 0  ' @0x2de0
        var_seg8_004e(61).prop_0a = (0)  ' @0x2de8
        Call PDesign_Proc37()  ' @0x2dfe
        Call PDesign_Proc40()  ' @0x2e06
        Call PDesign_Proc42()  ' @0x2e0e
        Call PDesign_Proc38()  ' @0x2e16
        Call PDesign_Proc41()  ' @0x2e1e
        Call PDesign_Proc33()  ' @0x2e26
        var_seg8_0108.prop_06 = (-1)  ' @0x2e2e
        var_seg8_010e.prop_06 = (-1)  ' @0x2e3e
        var_seg8_009c.prop_1a = 5  ' @0x2e4e
        var_seg8_009c.prop_21 = (-1)  ' @0x2e5c
        var_seg8_009c.method_4()  ' @0x2e6c
        Call seg5_Proc4(var_seg8_00b0)  ' @0x2e8a
        global_003e.prop_08 = (0)  ' @0x2e96
        If (var_seg8_0060.prop_08) = False Then GoTo @0x2ed0  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x2ea4
    End If
End Sub

Sub ComField_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0074 <> 21953)) Then  ' @0x2ef6
    End If
    If ((global_00a6 >= 60)) Then  ' @0x2f0c
        Beep
    Else
        global_012a.method_15(1)  ' @0x2f24¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
        If ((global_012c = 0)) Then  ' @0x2f44
            GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
        ElseIf ((global_012e = 2)) Then  ' @0x2f56
            If ((var_seg8_0132(global_012c).field_string_1ac0 = "M")) = False Then GoTo Label_2ff2  ' «O¯d¼ÐÅÒ¡Gtarget_outside_region¡F@0x2f64
            MsgBox (var_seg8_0138(global_012c) & " is a Memo field and cannot be used in ViaPrint."), 48, "ViaPrint"  ' @0x2f84
        Else
            Label_2ff2:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
            global_003e.prop_08 = 11  ' @0x2ff2
            If ((global_013e = 0)) Then  ' @0x3002
                local_0140 = global_0054  ' @0x3010
                Call PDesign_Proc90()  ' @0x301a
                global_00a6 = (global_00a6 + 1)  ' @0x3022
                global_0054 = global_00a6  ' @0x3030
                var_seg8_004e(global_0054).prop_0c = var_seg8_004e(local_0140).prop_0c  ' @0x303a
                var_seg8_004e(global_0054).prop_0d = var_seg8_004e(local_0140).prop_0d  ' @0x305c
                var_seg8_004e(global_0054).prop_11 = var_seg8_004e(local_0140).prop_11  ' @0x307e
                var_seg8_004e(global_0054).prop_0e = var_seg8_004e(local_0140).prop_0e  ' @0x30a0
                var_seg8_004e(global_0054).prop_0f = var_seg8_004e(local_0140).prop_0f  ' @0x30c2
                var_seg8_004e(global_0054).prop_04 = var_seg8_004e(local_0140).prop_04  ' @0x30e4
                If ((global_012e = 1)) Then  ' @0x3106
                    var_seg8_00aa(global_0054) = (("<<Field" & LTrim$(Str$(global_012c))) & ">>")  ' @0x3114¡FStr$¡]dispatch id45¡^
                Else
                    var_seg8_00aa(global_0054) = (("<<" & var_seg8_0138(global_012c)) & ">>")  ' @0x314e
                End If
                var_seg8_004e(global_0054).prop_00 = var_seg8_00aa(global_0054)  ' @0x3184
                global_0034 = 0  ' @0x31a2
                var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0x31aa
                Call PDesign_Proc60(var_seg8_0054)  ' @0x31c0
            Else
                If ((global_012e = 1)) Then  ' @0x31d2
                    var_seg8_00aa(global_0054) = (((var_seg8_00aa(global_0054) & " <<Field") & LTrim$(Str$(global_012c))) & ">>")  ' @0x31e0¡FStr$¡]dispatch id45¡^
                Else
                    var_seg8_00aa(global_0054) = (((var_seg8_00aa(global_0054) & " <<") & var_seg8_0138(global_012c)) & ">>")  ' @0x3228
                End If
                var_seg8_004e(global_0054).prop_00 = var_seg8_00aa(global_0054)  ' @0x326a
                global_0034 = 0  ' @0x3288
                var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0x3290
            End If
            Call PDesign_Proc101()  ' @0x32aa
            Call seg5_Proc11(var_seg8_0054)  ' @0x32b2
            var_seg8_004e(global_0054).prop_0a = (-1)  ' @0x32be
            If (var_seg8_0060.prop_08) Then  ' @0x32d6
            End If
            global_0052 = 1  ' @0x3300
            global_003e.prop_08 = (0)  ' @0x3308
        End If
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub ComFront_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0034) = False Then GoTo @0x332c  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x331e
    GoTo Label_33ac  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x3328¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        Call seg5_Proc24(var_seg8_0054)  ' @0x3338
    Case Else
        Select Case seg5_Proc24(var_seg8_0054)
        Case 1
            Call seg5_Proc26(var_seg8_0092)  ' @0x3354
        Case Else
            Select Case seg5_Proc26(var_seg8_0092)
            Case 2
                Call seg5_Proc22(var_seg8_00b0)  ' @0x3370
            Case Else
                Select Case seg5_Proc22(var_seg8_00b0)
                Case 3
                    Call seg5_Proc20(var_seg8_0056)  ' @0x338c
                Case Else
                    Beep  ' @0x33a0
                End Select
            End Select
        End Select
    End Select
    Label_33ac:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If (var_seg8_0060.prop_08) Then  ' @0x33ac
    End If
End Sub

Sub ComGuideLines_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (((var_seg8_0144((0)).prop_0a = (-1)) Or (var_seg8_014a((0)).prop_0a = (-1)))) Then  ' @0x33de
        var_seg8_0144((0)).prop_0a = (0)  ' @0x3412
        var_seg8_014a((0)).prop_0a = (0)  ' @0x3426
    Else
        var_seg8_0144((0)).prop_08 = (var_seg8_0102.prop_08 + 0.09#)  ' @0x3440
        var_seg8_014a((0)).prop_07 = (var_seg8_0102.prop_07 + 0.09#)  ' @0x3466
        var_seg8_0144((0)).prop_0a = (-1)  ' @0x348c
        var_seg8_014a((0)).prop_0a = (-1)  ' @0x34a2
    End If
    If (var_seg8_0060.prop_08) Then  ' @0x34bc
    End If
End Sub

Sub ComH_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0074 <> 21953)) Then  ' @0x34ee
    End If
    global_003e.prop_08 = 11  ' @0x3504
    var_seg8_014e = global_00f6.prop_33.prop_0b  ' @0x3514
    Call seg5_Proc8(var_seg8_014e, local_0150)  ' @0x3528
    If ((Val(var_seg8_014e) = var_seg8_0152)) Then  ' @0x3538
        global_003e.prop_08 = (0)  ' @0x354c
    Else
        If (local_0150) Then  ' @0x3564
            If (((Val(var_seg8_014e) >= 0.5#) And (Val(var_seg8_014e) <= 10#))) Then  ' @0x356e
                var_seg8_0154 = var_seg8_014e  ' @0x3596
                var_seg8_0152 = Val(var_seg8_0154)  ' @0x35a0
                Call seg5_Proc5()  ' @0x35ac
                Call PDesign_Proc0()  ' @0x35b4
            End If
        End If
        global_00f6.prop_33 = var_seg8_0154  ' @0x35c4
        If ((var_seg8_0060.prop_08 And (global_0032 = 0))) Then  ' @0x35d8
        End If
        global_003e.prop_08 = (0)  ' @0x360e
    End If
End Sub

Sub ComLoad_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0074 <> 21953)) Then  ' @0x3624
    End If
    On Error GoTo @0xfffe  ' @0x363a
    global_003e.prop_08 = 11  ' @0x3640
    If ((global_0052 > 0)) Then  ' @0x3650
        global_003e.prop_08 = (0)  ' @0x365e
        local_0156 = MsgBox((UCase$(var_seg8_00f0) & " Has Changed. Abandon Changes?"), 289, "")  ' @0x366c
        If ((local_0156 <> 1)) Then  ' @0x36b4
            If (var_seg8_0060.prop_08) Then  ' @0x36c2
            End If
            GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x36ec
        End If
        global_003e.prop_08 = 11  ' @0x36f6
    End If
    If (((global_0074 <> 21953) And (global_00f8 = 1))) Then  ' @0x370a
        global_00fc.method_15(1)  ' @0x3724¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    End If
    global_003e.prop_08 = 11  ' @0x3748
    global_0088 = ".LBL"  ' @0x3758
    global_008a = 7  ' @0x376c
    var_seg8_015a = var_seg8_0158  ' @0x3774
    global_008e.method_15(1)  ' @0x377e¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    If ((var_seg8_0090 <> "")) Then  ' @0x379e
        global_003e.prop_08 = 11  ' @0x37b4
        var_seg8_015c = var_seg8_0090  ' @0x37c4
        var_seg8_009c.method_vt28()  ' @0x37ce
        var_seg8_009c.method_4()  ' @0x37d8
        var_seg8_0144((0)).prop_0a = (0)  ' @0x37f6
        var_seg8_014a((0)).prop_0a = (0)  ' @0x380a
        For local_015e = 1 To 60  ' @0x381e
            var_seg8_004e(local_015e).prop_0a = (0)  ' @0x3830
            var_seg8_00ec(local_015e).prop_0a = (0)  ' @0x3846
            If ((local_015e <= 10)) Then  ' @0x385c
                var_seg8_0096(local_015e).prop_0a = (0)  ' @0x386a
            End If
            If ((local_015e <= 10)) Then  ' @0x3884
                var_seg8_005a(local_015e).prop_0a = (0)  ' @0x3892
            End If
            If ((local_015e <= 8)) Then  ' @0x38ac
                var_seg8_0162(local_015e).prop_08 = (0)  ' @0x38ba
            End If
        Next local_015e  ' @0x38d4
        var_seg8_009c.prop_06 = (0)  ' @0x38e0
        var_seg8_0108.prop_0e = (0)  ' @0x38ee
        var_seg8_010e.prop_0e = (0)  ' @0x38fc
        var_seg8_009c.method_4()  ' @0x390a
        For local_015e = 1 To 60  ' @0x3928
            var_seg8_004e(local_015e).prop_00 = ""  ' @0x393a
            var_seg8_004e(local_015e).method_4()  ' @0x3958
            If ((local_015e <= 10)) Then  ' @0x397e
                var_seg8_0096(local_015e).method_vt28()  ' @0x398c
                var_seg8_0096(local_015e).method_4()  ' @0x399e
            End If
        Next local_015e  ' @0x39c8
        local_0166 = FreeFile()  ' @0x39d4
        Open (var_seg8_015c & ".LBL") For mode_1 As #local_0166  ' @0x39dc
        Input #local_0166, global_0158  ' @0x39fa
        global_0158 = Mid$(var_seg8_0096(local_015e).method_vt28(), var_seg8_0096(local_015e).method_4(), (var_seg8_0158 - Len(var_seg8_0158)))  ' @0x3a0c
        For local_015e = 1 To 60  ' @0x3a2c
            Input #local_0166, var_seg8_00aa(local_015e)  ' @0x3a3e
            var_seg8_00aa(local_015e) = Mid$(var_seg8_009c.method_4(), var_seg8_004e(local_015e).method_4(), (var_seg8_00aa(local_015e) - Len(var_seg8_00aa(local_015e))))  ' @0x3a56
            Input #local_0166, var_seg8_0168  ' @0x3a88
            var_seg8_0168 = Mid$(var_seg8_009c.method_vt28(), var_seg8_009c.method_4(), (var_seg8_0168 - Len(var_seg8_0168)))  ' @0x3a9a
            var_seg8_00be.prop_0c = var_seg8_0168  ' @0x3aba
            var_seg8_004e(local_015e).prop_0c = var_seg8_0168  ' @0x3aca
            Input #file, var_seg8_0168  ' @0x3ae2
            var_seg8_004e(local_015e).prop_0d = Val(var_seg8_0168)  ' @0x3af4
            Input #file, var_seg8_0168  ' @0x3b0e
            var_seg8_004e(local_015e).prop_0e = Val(var_seg8_0168)  ' @0x3b20
            Input #file, var_seg8_0168  ' @0x3b3a
            var_seg8_004e(local_015e).prop_0f = Val(var_seg8_0168)  ' @0x3b4c
            Input #file, var_seg8_0168  ' @0x3b66
            var_seg8_004e(local_015e).prop_11 = Val(var_seg8_0168)  ' @0x3b78
            Input #file, var_seg8_0168  ' @0x3b92
            var_seg8_004e(local_015e).prop_04 = Val(var_seg8_0168)  ' @0x3ba4
            Input #file, var_seg8_0168  ' @0x3bbe
            var_seg8_004e(local_015e).prop_03 = Val(var_seg8_0168)  ' @0x3bd0
            Input #file, var_seg8_0168  ' @0x3bea
            var_seg8_004e(local_015e).prop_06 = Val(var_seg8_0168)  ' @0x3bfc
            Input #file, var_seg8_0168  ' @0x3c16
            var_seg8_004e(local_015e).prop_05 = Val(var_seg8_0168)  ' @0x3c28
            Input #file, var_seg8_0168  ' @0x3c42
            var_seg8_00ec(local_015e).prop_06 = Val(var_seg8_0168)  ' @0x3c54
            Input #file, var_seg8_0168  ' @0x3c6e
            var_seg8_00ec(local_015e).prop_05 = Val(var_seg8_0168)  ' @0x3c80
            Input #file, var_seg8_0168  ' @0x3c9a
            var_seg8_00ec(local_015e).prop_07 = Val(var_seg8_0168)  ' @0x3cac
            Input #file, var_seg8_0168  ' @0x3cc6
            var_seg8_00ec(local_015e).prop_08 = Val(var_seg8_0168)  ' @0x3cd8
            Input #file, var_seg8_0168  ' @0x3cf2
            var_seg8_00ec(local_015e).prop_1f = Val(var_seg8_0168)  ' @0x3d04
            Input #file, var_seg8_0168  ' @0x3d1e
            var_seg8_00ec(local_015e).prop_03 = Val(var_seg8_0168)  ' @0x3d30
        Next local_015e  ' @0x3d4a
        For local_015e = 1 To 10  ' @0x3d56
            Input #file, var_seg8_00a0(local_015e)  ' @0x3d66
            Input #file, var_seg8_0168  ' @0x3d7e
            var_seg8_0096(local_015e).prop_06 = Val(var_seg8_0168)  ' @0x3d90
            Input #file, var_seg8_0168  ' @0x3daa
            var_seg8_0096(local_015e).prop_05 = Val(var_seg8_0168)  ' @0x3dbc
            Input #file, var_seg8_0168  ' @0x3dd6
            var_seg8_0096(local_015e).prop_08 = Val(var_seg8_0168)  ' @0x3de8
            Input #file, var_seg8_0168  ' @0x3e02
            var_seg8_0096(local_015e).prop_07 = Val(var_seg8_0168)  ' @0x3e14
        Next local_015e  ' @0x3e2e
        For local_015e = 1 To 10  ' @0x3e3a
            Input #local_0166, var_seg8_007a(local_015e)  ' @0x3e4a
            var_seg8_007a(local_015e) = Mid$(PDesign_Proc102(), 0, (var_seg8_007a(local_015e) - Len(var_seg8_007a(local_015e))))  ' @0x3e62
            Input #local_0166, var_seg8_0168  ' @0x3e94
            var_seg8_005a(local_015e).prop_0d = Mid$(?, ?, (var_seg8_0168 - Len(var_seg8_0168)))  ' partial @0x3ea6
            Input #file, var_seg8_0168  ' @0x3ed4
            var_seg8_005a(local_015e).prop_12 = Val(var_seg8_0168)  ' @0x3ee6
            Input #file, var_seg8_0168  ' @0x3f00
            var_seg8_005a(local_015e).prop_0e = Val(var_seg8_0168)  ' @0x3f12
            Input #file, var_seg8_0168  ' @0x3f2c
            var_seg8_005a(local_015e).prop_0f = Val(var_seg8_0168)  ' @0x3f3e
            Input #file, var_seg8_0168  ' @0x3f58
            var_seg8_005a(local_015e).prop_11 = Val(var_seg8_0168)  ' @0x3f6a
            Input #file, var_seg8_0168  ' @0x3f84
            var_seg8_005a(local_015e).prop_04 = Val(var_seg8_0168)  ' @0x3f96
            Input #file, var_seg8_0168  ' @0x3fb0
            var_seg8_005a(local_015e).prop_06 = Val(var_seg8_0168)  ' @0x3fc2
            Input #file, var_seg8_0168  ' @0x3fdc
            var_seg8_005a(local_015e).prop_05 = Val(var_seg8_0168)  ' @0x3fee
            Input #file, var_seg8_0168  ' @0x4008
            var_seg8_005a(local_015e).prop_07 = Val(var_seg8_0168)  ' @0x401a
            Input #file, var_seg8_0168  ' @0x4034
            var_seg8_005a(local_015e).prop_08 = Val(var_seg8_0168)  ' @0x4046
            Input #file, var_seg8_0168  ' @0x4060
            var_seg8_005a(local_015e).prop_17 = Val(var_seg8_0168)  ' @0x4072
        Next local_015e  ' @0x408c
        Input #file, var_seg8_0168  ' @0x4098
        global_00a6 = Val(var_seg8_0168)  ' @0x40aa
        Input #file, var_seg8_0168  ' @0x40b8
        global_0080 = Val(var_seg8_0168)  ' @0x40ca
        Input #file, var_seg8_0168  ' @0x40d8
        global_011e = Val(var_seg8_0168)  ' @0x40ea
        Input #file, var_seg8_0168  ' @0x40f8
        global_0076 = Val(var_seg8_0168)  ' @0x410a
        Input #file, var_seg8_0168  ' @0x4118
        global_016a = Val(var_seg8_0168)  ' @0x412a
        Input #file, var_seg8_0168  ' @0x4138
        global_016c = Val(var_seg8_0168)  ' @0x414a
        Input #file, var_seg8_0168  ' @0x4158
        local_016e = Val(var_seg8_0168)  ' @0x416a
        Input #file, var_seg8_0168  ' @0x4176
        var_seg8_0170 = Val(var_seg8_0168)  ' @0x4188
        Input #file, var_seg8_0168  ' @0x4194
        var_seg8_0172 = Val(var_seg8_0168)  ' @0x41a6
        Input #file, var_seg8_0168  ' @0x41b2
        var_seg8_0174 = Val(var_seg8_0168)  ' @0x41c4
        Input #file, var_seg8_0168  ' @0x41d0
        var_seg8_0176 = Val(var_seg8_0168)  ' @0x41e2
        Input #file, var_seg8_0168  ' @0x41ee
        var_seg8_0178 = Val(var_seg8_0168)  ' @0x4200
        Input #file, var_seg8_0168  ' @0x420c
        var_seg8_0152 = Val(var_seg8_0168)  ' @0x421e
        Input #file, var_seg8_0168  ' @0x422a
        var_seg8_017a = Val(var_seg8_0168)  ' @0x423c
        Input #file, var_seg8_0168  ' @0x4248
        var_seg8_017c = Val(var_seg8_0168)  ' @0x425a
        Input #file, var_seg8_0168  ' @0x4266
        var_seg8_017e = Val(var_seg8_0168)  ' @0x4278
        Input #file, var_seg8_0168  ' @0x4284
        global_0180 = Val(var_seg8_0168)  ' @0x4296
        Close #local_0166  ' @0x42a4
        var_seg8_0184.prop_0b = LTrim$(Str$(var_seg8_0152))  ' @0x42ae¡FStr$¡]dispatch id45¡^
        var_seg8_018a.prop_0b = LTrim$(Str$(var_seg8_017a))  ' @0x42c2¡FStr$¡]dispatch id45¡^
        If ((global_0180 <> 0)) Then  ' @0x42d6
            global_00f6.prop_34 = (0)  ' @0x42e4
            global_00f6.prop_33 = (0)  ' @0x42f6
            global_00f6.prop_31 = (0)  ' @0x4308
            global_00f6.prop_32 = (0)  ' @0x431a
        End If
        If ((var_seg8_0152 <= var_seg8_018e)) Then  ' @0x4330
            var_seg8_0102.prop_08 = var_seg8_0152  ' @0x4340
            var_seg8_009c.prop_08 = var_seg8_0152  ' @0x4350
            var_seg8_0108.prop_07 = (0)  ' @0x4360
        Else
            var_seg8_0102.prop_08 = var_seg8_018e  ' @0x4374
            var_seg8_0108.prop_03 = var_seg8_0102.prop_06  ' @0x4384
            var_seg8_0108.prop_02 = ((var_seg8_0102.prop_05 + var_seg8_0102.prop_07) + 0.05#)  ' @0x4396
            var_seg8_0108.prop_05 = var_seg8_0102.prop_08  ' @0x43c0
            var_seg8_009c.prop_08 = var_seg8_0152  ' @0x43d2
            var_seg8_0108.prop_0e = (0)  ' @0x43e2
            var_seg8_0108.prop_0a = (0)  ' @0x43f0
            var_seg8_009c.prop_1a = 3  ' @0x43fe
            var_seg8_0108.prop_0b = var_seg8_009c.prop_19  ' @0x440c
            var_seg8_009c.prop_1a = 5  ' @0x441e
            var_seg8_0108.prop_0d = 165  ' @0x442c
            var_seg8_0108.prop_0c = 10  ' @0x443c
            var_seg8_0108.prop_07 = (-1)  ' @0x444a
        End If
        If ((var_seg8_017a <= var_seg8_0190)) Then  ' @0x445e
            var_seg8_0102.prop_07 = var_seg8_017a  ' @0x446e
            var_seg8_009c.prop_07 = var_seg8_017a  ' @0x447e
            var_seg8_010e.prop_07 = (0)  ' @0x448e
            var_seg8_0108.prop_02 = ((var_seg8_0102.prop_05 + var_seg8_0102.prop_07) + 0.05#)  ' @0x449c
        Else
            var_seg8_0102.prop_07 = var_seg8_0190  ' @0x44cc
            var_seg8_010e.prop_03 = ((var_seg8_0102.prop_06 + var_seg8_0102.prop_08) + 0.04#)  ' @0x44dc
            var_seg8_0108.prop_02 = ((var_seg8_0102.prop_05 + var_seg8_0102.prop_07) + 0.05#)  ' @0x4506
            var_seg8_010e.prop_02 = var_seg8_0102.prop_05  ' @0x4530
            var_seg8_010e.prop_04 = var_seg8_0102.prop_07  ' @0x4542
            var_seg8_009c.prop_07 = var_seg8_017a  ' @0x4554
            var_seg8_010e.prop_0e = (0)  ' @0x4564
            var_seg8_010e.prop_0a = (0)  ' @0x4572
            var_seg8_009c.prop_1a = 3  ' @0x4580
            var_seg8_010e.prop_0b = var_seg8_009c.prop_18  ' @0x458e
            var_seg8_009c.prop_1a = 5  ' @0x45a0
            var_seg8_010e.prop_0d = 165  ' @0x45ae
            var_seg8_010e.prop_0c = 10  ' @0x45be
            var_seg8_010e.prop_07 = (-1)  ' @0x45cc
            var_seg8_0108.prop_02 = ((var_seg8_0102.prop_05 + var_seg8_0102.prop_07) + 0.05#)  ' @0x45dc
        End If
        global_0032 = 1  ' @0x460a
        If ((global_016a = 1)) = False Then GoTo @0x4632  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x4612
        var_seg8_0194.prop_13 = 1  ' @0x4620
        GoTo Label_466e  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x462e
        If ((global_016a = 2)) = False Then GoTo Label_4654  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg8_019a.prop_13 = 1  ' @0x4640
        GoTo Label_466e  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x464e
        Label_4654:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        global_016a = 0  ' @0x4654
        var_seg8_01a0.prop_13 = 1  ' @0x465c
        Label_466e:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        global_0032 = 0  ' @0x466e
        If ((global_016a > 0)) Then  ' @0x4676
            var_seg8_009c.Line (var_seg8_01a4, var_seg8_01a6), ((var_seg8_009c.prop_07 - var_seg8_01a8), (var_seg8_009c.prop_08 - var_seg8_01aa)), 0 B
        End If
        If ((global_016a > 1)) Then  ' @0x46c4
            var_seg8_009c.Line (var_seg8_01ac, var_seg8_01ae), ((var_seg8_009c.prop_07 - var_seg8_01b0), (var_seg8_009c.prop_08 - var_seg8_01b2)), 0 B
        End If
        var_seg8_009c.method_4()  ' @0x4712
        global_0054 = 1  ' @0x4730
        global_0092 = global_0080  ' @0x4738
        global_00b0 = global_011e  ' @0x4742
        global_0056 = global_0076  ' @0x474c
        global_0034 = 0  ' @0x4756
        For local_015e = 1 To global_00a6  ' @0x475e
            Call seg5_Proc11(local_015e)  ' @0x4770
            Call seg5_Proc10(local_015e)  ' @0x477c
        Next local_015e  ' @0x4788
        For local_015e = 1 To global_0080  ' @0x4794
            Call PDesign_Proc92(local_015e)  ' @0x47a6
            global_003e.prop_08 = 11  ' @0x47b2
        Next local_015e  ' @0x47c2
        global_01b6.method_15(1)  ' @0x47ce¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
        global_003e.prop_08 = 11  ' @0x47ee
        For local_015e = 1 To global_011e  ' @0x47fe
            var_seg8_00ec(local_015e).prop_0a = (-1)  ' @0x4810
        Next local_015e  ' @0x4828
        For local_015e = 1 To global_0076  ' @0x4834
            var_seg8_005a(local_015e).prop_0a = (-1)  ' @0x4846
            Call seg5_Proc1(local_015e)  ' @0x485e
            Call seg5_Proc0(local_015e)  ' @0x486a
        Next local_015e  ' @0x4876
        var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0x4882
        Call seg5_Proc11(var_seg8_0054)  ' @0x4898
        Call PDesign_Proc101()  ' @0x48a4
        Call seg5_Proc18()  ' @0x48ac
        global_0052 = 0  ' @0x48b4
    Else
        global_0158 = var_seg8_015a  ' @0x48c2
    End If
    Do
        local_01b8 = InStr((local_01b8 + 1), var_seg8_015c, "\")  ' @0x48d4
        If ((local_01b8 > 0)) Then  ' @0x48fa
            local_01ba = local_01b8
        End If
    Loop While ((local_01b8 > 0))  ' @0x4910¡FLoop While §À±ø¥ó kind48 ¯u¸õ¦^ÀY
    global_01bc = 1  ' @0x491e
    global_00f0 = UCase$((Right$(var_seg8_015c, (Len(var_seg8_015c) - local_01ba)) & ".LBL"))  ' @0x4926
    global_00f6.prop_00 = ("ViaPrint Label Design: " & UCase$(var_seg8_00f0))  ' @0x4956
    If (var_seg8_0060.prop_08) Then  ' @0x498a
    End If
    Me.method_4()  ' @0x49b4
    global_003e.prop_08 = (0)  ' @0x49c8
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Command1_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_003e.prop_08 = 11  ' @0x49de
    global_01c0.method_15(1)  ' @0x49ee¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
End Sub

Sub ComNew_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0074 <> 21953)) Then  ' @0x4a16
    End If
    global_003e.prop_08 = 11  ' @0x4a2c
    If ((global_0052 > 0)) = False Then GoTo Label_4ae6  ' «O¯d¼ÐÅÒ¡Gcrossing_then_to_else¡F@0x4a3c
    global_003e.prop_08 = (0)  ' @0x4a4a
    local_01c2 = MsgBox((UCase$(var_seg8_00f0) & " Has Changed. Abandon Changes?"), 289, "")  ' @0x4a58
    If ((local_01c2 <> 1)) = False Then GoTo Label_4ae6  ' «O¯d¼ÐÅÒ¡Gexternal_entry_into_body¡F@0x4aa0
    If (var_seg8_0060.prop_08) Then  ' @0x4aae
    End If
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x4ad8
    Label_4ae6:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_003e.prop_08 = 11  ' @0x4ae6
    var_seg8_0144((0)).prop_0a = (0)  ' @0x4af6
    var_seg8_014a((0)).prop_0a = (0)  ' @0x4b0a
    For local_01c4 = 1 To 60  ' @0x4b1e
        var_seg8_004e(local_01c4).prop_0a = (0)  ' @0x4b30
        var_seg8_00ec(local_01c4).prop_0a = (0)  ' @0x4b46
        If ((local_01c4 <= 10)) Then  ' @0x4b5c
            var_seg8_0096(local_01c4).prop_0a = (0)  ' @0x4b6a
        End If
        If ((local_01c4 <= 10)) Then  ' @0x4b84
            var_seg8_005a(local_01c4).prop_0a = (0)  ' @0x4b92
        End If
        If ((local_01c4 <= 8)) Then  ' @0x4bac
            var_seg8_0162(local_01c4).prop_08 = (0)  ' @0x4bba
        End If
    Next local_01c4  ' @0x4bd4
    var_seg8_009c.method_vt28()  ' @0x4be0
    var_seg8_009c.prop_06 = (0)  ' @0x4bea
    var_seg8_0108.prop_0e = (0)  ' @0x4bf8
    var_seg8_010e.prop_0e = (0)  ' @0x4c06
    For local_01c4 = 1 To 60  ' @0x4c14
        var_seg8_00aa(local_01c4) = "Blank Line"  ' @0x4c26
        var_seg8_004e(local_01c4).prop_00 = ""  ' @0x4c46
        var_seg8_004e(local_01c4).prop_0c = var_seg8_004e((0)).prop_0c  ' @0x4c64
        var_seg8_004e(local_01c4).prop_0d = var_seg8_004e((0)).prop_0d  ' @0x4c84
        var_seg8_004e(local_01c4).prop_0e = var_seg8_004e((0)).prop_0e  ' @0x4ca4
        var_seg8_004e(local_01c4).prop_0f = var_seg8_004e((0)).prop_0f  ' @0x4cc4
        var_seg8_004e(local_01c4).prop_11 = var_seg8_004e((0)).prop_11  ' @0x4ce4
        var_seg8_004e(local_01c4).prop_04 = var_seg8_004e((0)).prop_04  ' @0x4d04
        var_seg8_004e(local_01c4).prop_06 = var_seg8_004e((0)).prop_06  ' @0x4d24
        var_seg8_004e(local_01c4).prop_05 = var_seg8_004e((0)).prop_05  ' @0x4d44
        var_seg8_00ec(local_01c4).prop_06 = var_seg8_00ec((0)).prop_06  ' @0x4d64
        var_seg8_00ec(local_01c4).prop_05 = var_seg8_00ec((0)).prop_05  ' @0x4d84
        var_seg8_00ec(local_01c4).prop_07 = var_seg8_00ec((0)).prop_07  ' @0x4da4
        var_seg8_00ec(local_01c4).prop_08 = var_seg8_00ec((0)).prop_08  ' @0x4dc4
        var_seg8_00ec(local_01c4).prop_1f = var_seg8_00ec((0)).prop_1f  ' @0x4de4
        var_seg8_00ec(local_01c4).prop_03 = var_seg8_00ec((0)).prop_03  ' @0x4e04
        If ((local_01c4 <= 10)) Then  ' @0x4e24
            var_seg8_0096(local_01c4).prop_03 = LoadPicture("")  ' @0x4e32
            var_seg8_0096(local_01c4).method_vt28()  ' @0x4e5a
            var_seg8_0096(local_01c4).prop_06 = var_seg8_0096((0)).prop_06  ' @0x4e6c
            var_seg8_0096(local_01c4).prop_05 = var_seg8_0096((0)).prop_05  ' @0x4e8c
            var_seg8_0096(local_01c4).prop_08 = var_seg8_0096((0)).prop_08  ' @0x4eac
            var_seg8_0096(local_01c4).prop_07 = var_seg8_0096((0)).prop_07  ' @0x4ecc
            var_seg8_0096(local_01c4).method_4()  ' @0x4eec
        End If
    Next local_01c4  ' @0x4f16
    For local_01c4 = 1 To 10  ' @0x4f22
        var_seg8_007a(local_01c4) = "Blank Line"  ' @0x4f32
        var_seg8_005a(local_01c4).prop_0c = ""  ' @0x4f52
        var_seg8_005a(local_01c4).prop_0d = var_seg8_005a((0)).prop_0d  ' @0x4f70
        var_seg8_005a(local_01c4).prop_12 = var_seg8_005a((0)).prop_12  ' @0x4f90
        var_seg8_005a(local_01c4).prop_0e = var_seg8_005a((0)).prop_0e  ' @0x4fb0
        var_seg8_005a(local_01c4).prop_0f = var_seg8_005a((0)).prop_0f  ' @0x4fd0
        var_seg8_005a(local_01c4).prop_11 = var_seg8_005a((0)).prop_11  ' @0x4ff0
        var_seg8_005a(local_01c4).prop_04 = var_seg8_005a((0)).prop_04  ' @0x5010
        var_seg8_005a(local_01c4).prop_06 = var_seg8_005a((0)).prop_06  ' @0x5030
        var_seg8_005a(local_01c4).prop_05 = var_seg8_005a((0)).prop_05  ' @0x5050
        var_seg8_005a(local_01c4).prop_07 = var_seg8_005a((0)).prop_07  ' @0x5070
        var_seg8_005a(local_01c4).prop_08 = var_seg8_005a((0)).prop_08  ' @0x5090
        var_seg8_005a(local_01c4).prop_17 = var_seg8_005a((0)).prop_17  ' @0x50b0
    Next local_01c4  ' @0x50d0
    global_00a6 = 1  ' @0x50dc
    global_0080 = 0  ' @0x50e4
    global_011e = 0  ' @0x50ec
    global_0076 = 0  ' @0x50f4
    global_0054 = 1  ' @0x50fc
    global_0092 = global_0080  ' @0x5104
    global_00b0 = global_011e  ' @0x510e
    global_0056 = global_0076  ' @0x5118
    global_0034 = 0  ' @0x5122
    global_0052 = 0  ' @0x512a
    var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0x5132
    var_seg8_004e(global_0054).prop_00 = var_seg8_00aa(global_0054)  ' @0x5148
    var_seg8_0060.prop_08 = (-1)  ' @0x5166
    global_0032 = 1  ' @0x5176
    global_016a = 0  ' @0x517e
    var_seg8_01a0.prop_13 = 1  ' @0x5186
    global_0032 = 0  ' @0x5194
    global_0040 = 0  ' @0x519c
    global_0044 = 0  ' @0x51a4
    global_01c6 = 0  ' @0x51ac
    global_0120 = 0  ' @0x51b4
    var_seg8_015c = "Untitled"  ' @0x51bc
    global_00f0 = var_seg8_015c  ' @0x51d4
    global_00f6.prop_00 = ("ViaPrint Label Design: " & UCase$(var_seg8_00f0))  ' @0x51de
    Call PDesign_Proc60(var_seg8_0054)  ' @0x5212
    Call seg5_Proc11(var_seg8_0054)  ' @0x521e
    Call PDesign_Proc101()  ' @0x522a
    var_seg8_004e(global_0054).prop_0a = (-1)  ' @0x5232
    global_0158 = ""  ' @0x524a
    var_seg8_01c8 = 11  ' @0x525a
    var_seg8_0170 = 8.5#  ' @0x5266
    Call PDesign_Proc0()  ' @0x5276
    global_003e.prop_08 = (0)  ' @0x527e
    If (var_seg8_0060.prop_08) Then  ' @0x528c
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub ComPrint_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (((global_0074 <> 21953) And (global_0180 > 19))) Then  ' @0x52be
        MsgBox "This Shareware version of ViaPrint cannot print this Avery® label.  If you're desperate like I get sometimes, you may note the sizes shown in the 'Page Setup' Window and enter them as a 'Custom' label for printing - so don't call this crippling!  It's... uh... a non-convenience!  Yeah, that's it!  <smile>  Please Register soon.  Thanks!  --Casey--", 48, "ViaPrint"  ' @0x52da
    Else
        If ((global_0074 <> 21953)) Then  ' @0x5464
            global_00fc.method_15(1)  ' @0x5474¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
        End If
        global_01cc.method_15(1)  ' @0x5498¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
        If (var_seg8_0060.prop_08) Then  ' @0x54b8
        End If
    End If
End Sub

Sub ComSave_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_0088 = ".LBL"  ' @0x54ea
    global_008a = 6  ' @0x54fe
    global_003e.prop_08 = 11  ' @0x5506
    global_008e.method_15(1)  ' @0x5516¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    If ((var_seg8_0090 <> "")) Then  ' @0x5536
        global_003e.prop_08 = (0)  ' @0x554c
        local_01ce = FreeFile()  ' @0x555a
        Open (var_seg8_0090 & ".LBL") For mode_8 As #local_01ce  ' @0x5562
        If ((LOF(local_01ce) > 0)) Then  ' @0x5580
            global_003e.prop_08 = (0)  ' @0x5592
            local_01d0 = MsgBox((UCase$(var_seg8_0090) & " already exists.  Overwrite it?"), 289, "File Exists")  ' @0x55a0
            If ((local_01d0 <> 1)) Then  ' @0x55f2
                Close #local_01ce
                GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x5608
            End If
        End If
        global_003e.prop_08 = 11  ' @0x5612
        Close #local_01ce  ' @0x5622
        var_seg8_015c = var_seg8_0090  ' @0x562c
        Do
            local_01d2 = InStr((local_01d2 + 1), var_seg8_015c, "\")  ' @0x563a
            If ((local_01d2 > 0)) Then  ' @0x5660
                local_01d4 = local_01d2
            End If
        Loop While ((local_01d2 > 0))  ' @0x5676¡FLoop While §À±ø¥ó kind48 ¯u¸õ¦^ÀY
        global_00f0 = UCase$((Right$(var_seg8_015c, (Len(var_seg8_015c) - local_01d4)) & ".LBL"))  ' @0x5684
        global_00f6.prop_00 = ("ViaPrint Label Design: " & UCase$(var_seg8_00f0))  ' @0x56b4
        local_01ce = FreeFile()  ' @0x56e8
        Open (var_seg8_015c & ".LBL") For mode_2 As #local_01ce  ' @0x56f0
        print_file.Print ((Chr$(34) & var_seg8_0158) & Chr$(34))  ' @0x570e
        For local_01d6 = 1 To 60  ' @0x5732
            print_file.Print ((Chr$(34) & var_seg8_00aa(local_01d6)) & Chr$(34))  ' @0x5744
            print_file.Print ((Chr$(34) + var_seg8_004e(local_01d6).prop_0c) + Chr$(34))  ' @0x576e
            print_file.Print var_seg8_004e(local_01d6).prop_0d  ' @0x57a2
            print_file.Print var_seg8_004e(local_01d6).prop_0e  ' @0x57c4
            print_file.Print var_seg8_004e(local_01d6).prop_0f  ' @0x57e6
            print_file.Print var_seg8_004e(local_01d6).prop_11  ' @0x5808
            print_file.Print var_seg8_004e(local_01d6).prop_04  ' @0x582a
            print_file.Print var_seg8_004e(local_01d6).prop_03  ' @0x584c
            print_file.Print var_seg8_004e(local_01d6).prop_06  ' @0x586e
            print_file.Print var_seg8_004e(local_01d6).prop_05  ' @0x5890
            print_file.Print var_seg8_00ec(local_01d6).prop_06  ' @0x58b2
            print_file.Print var_seg8_00ec(local_01d6).prop_05  ' @0x58d4
            print_file.Print var_seg8_00ec(local_01d6).prop_07  ' @0x58f6
            print_file.Print var_seg8_00ec(local_01d6).prop_08  ' @0x5918
            print_file.Print var_seg8_00ec(local_01d6).prop_1f  ' @0x593a
            print_file.Print var_seg8_00ec(local_01d6).prop_03  ' @0x595c
        Next local_01d6  ' @0x597e
        For local_01d6 = 1 To 10  ' @0x598a
            print_file.Print var_seg8_00a0(local_01d6)  ' @0x599a
            print_file.Print var_seg8_0096(local_01d6).prop_06  ' @0x59b4
            print_file.Print var_seg8_0096(local_01d6).prop_05  ' @0x59d6
            print_file.Print var_seg8_0096(local_01d6).prop_08  ' @0x59f8
            print_file.Print var_seg8_0096(local_01d6).prop_07  ' @0x5a1a
        Next local_01d6  ' @0x5a3c
        For local_01d6 = 1 To 10  ' @0x5a48
            print_file.Print ((Chr$(34) & var_seg8_007a(local_01d6)) & Chr$(34))  ' @0x5a58
            print_file.Print ((Chr$(34) + var_seg8_005a(local_01d6).prop_0d) + Chr$(34))  ' @0x5a82
            print_file.Print var_seg8_005a(local_01d6).prop_12  ' @0x5ab6
            print_file.Print var_seg8_005a(local_01d6).prop_0e  ' @0x5ad8
            print_file.Print var_seg8_005a(local_01d6).prop_0f  ' @0x5afa
            print_file.Print var_seg8_005a(local_01d6).prop_11  ' @0x5b1c
            print_file.Print var_seg8_005a(local_01d6).prop_04  ' @0x5b3e
            print_file.Print var_seg8_005a(local_01d6).prop_06  ' @0x5b60
            print_file.Print var_seg8_005a(local_01d6).prop_05  ' @0x5b82
            print_file.Print var_seg8_005a(local_01d6).prop_07  ' @0x5ba4
            print_file.Print var_seg8_005a(local_01d6).prop_08  ' @0x5bc6
            print_file.Print var_seg8_005a(local_01d6).prop_17  ' @0x5be8
        Next local_01d6  ' @0x5c0a
        print_file.Print Str$(global_00a6)  ' @0x5c16¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(global_0080)  ' @0x5c2c¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(global_011e)  ' @0x5c42¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(global_0076)  ' @0x5c58¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(global_016a)  ' @0x5c6e¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(global_016c)  ' @0x5c84¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(local_01d8)  ' @0x5c9a¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(var_seg8_0170)  ' @0x5cb0¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(var_seg8_0172)  ' @0x5cc6¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(var_seg8_0174)  ' @0x5cdc¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(var_seg8_0176)  ' @0x5cf2¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(var_seg8_0178)  ' @0x5d08¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(var_seg8_0152)  ' @0x5d1e¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(var_seg8_017a)  ' @0x5d34¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(var_seg8_017c)  ' @0x5d4a¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(var_seg8_017e)  ' @0x5d60¡FStr$¡]dispatch id45¡^
        print_file.Print Str$(global_0180)  ' @0x5d76¡FStr$¡]dispatch id45¡^
        Close #local_01ce  ' @0x5d8c
        global_003e.prop_08 = (0)  ' @0x5d96
        global_0052 = 0  ' @0x5da4
        global_00f6.prop_00 = ("ViaPrint Label Design: " & UCase$(var_seg8_00f0))  ' @0x5dac
    End If
    If (var_seg8_0060.prop_08) Then  ' @0x5de4
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub ComSetup_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg8_0144((0)).prop_0a = (0)  ' @0x5e16
    var_seg8_014a((0)).prop_0a = (0)  ' @0x5e2a
    global_01dc.method_15(1)  ' @0x5e3e¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    If (var_seg8_0060.prop_08) = False Then GoTo @0x5e8a  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x5e5e
End Sub

Sub ComSnapToGuide_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0034) = False Then GoTo @0x5ebe  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x5eb0
    GoTo Label_634e  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x5eba¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        Call seg5_Proc10(local_01de)  ' @0x5eca
        If (((var_seg8_014a((0)).prop_0a = (-1)) And (((var_seg8_014a((0)).prop_06 - var_seg8_01e2.prop_06) + Abs(var_seg8_009c.prop_06)) < var_seg8_009c.prop_08))) Then  ' @0x5ed6
            local_01e6 = var_seg8_004e(global_0054).prop_08  ' @0x5f26
            local_01e6 = (local_01e6 / 6#)  ' @0x5f3e
            var_seg8_004e(global_0054).prop_06 = (((var_seg8_014a((0)).prop_06 - var_seg8_01e2.prop_06) + Abs(var_seg8_009c.prop_06)) - (var_seg8_004e(global_0054).prop_08 - local_01e6))  ' @0x5f4c
        End If
        If (((var_seg8_0144((0)).prop_0a = (-1)) And (((var_seg8_0144((0)).prop_05 - var_seg8_01ea.prop_05) + Abs(var_seg8_009c.prop_05)) < (var_seg8_009c.prop_07 - 0.2#)))) Then  ' @0x5fa6
            var_seg8_004e(global_0054).prop_05 = (((var_seg8_0144((0)).prop_05 - var_seg8_01ea.prop_05) + Abs(var_seg8_009c.prop_05)) - 0.03#)  ' @0x6004
        End If
        Call seg5_Proc11(var_seg8_0054)  ' @0x604e
    Case Else
        Select Case seg5_Proc11(var_seg8_0054)
        Case 1
            Call seg5_Proc12(var_seg8_0092)  ' @0x606a
            If (((var_seg8_014a((0)).prop_0a = (-1)) And (((var_seg8_014a((0)).prop_06 - var_seg8_01e2.prop_06) + Abs(var_seg8_009c.prop_06)) < var_seg8_009c.prop_08))) Then  ' @0x6076
                var_seg8_0096(global_0092).prop_06 = (((var_seg8_014a((0)).prop_06 - var_seg8_01e2.prop_06) + Abs(var_seg8_009c.prop_06)) - var_seg8_0096(global_0092).prop_08)  ' @0x60c6
            End If
            If (((var_seg8_0144((0)).prop_0a = (-1)) And (((var_seg8_0144((0)).prop_05 - var_seg8_01ea.prop_05) + Abs(var_seg8_009c.prop_05)) < (var_seg8_009c.prop_07 - 0.2#)))) Then  ' @0x6118
                var_seg8_0096(global_0092).prop_05 = (((var_seg8_0144((0)).prop_05 - var_seg8_01ea.prop_05) + Abs(var_seg8_009c.prop_05)) - 0.03#)  ' @0x6176
            End If
            Call seg5_Proc13(var_seg8_0092)  ' @0x61c0
        Case Else
            If ((seg5_Proc13(var_seg8_0092) = 2)) Then GoTo @0x61da Else GoTo @0x6342
            Call seg5_Proc3(var_seg8_00b0)  ' @0x61dc
            If (((var_seg8_014a((0)).prop_0a = (-1)) And (((var_seg8_014a((0)).prop_06 - var_seg8_01e2.prop_06) + Abs(var_seg8_009c.prop_06)) < var_seg8_009c.prop_08))) Then  ' @0x61e8
                var_seg8_00ec(global_00b0).prop_06 = (((var_seg8_014a((0)).prop_06 - var_seg8_01e2.prop_06) + Abs(var_seg8_009c.prop_06)) - var_seg8_00ec(global_00b0).prop_08)  ' @0x6238
            End If
            If (((var_seg8_0144((0)).prop_0a = (-1)) And (((var_seg8_0144((0)).prop_05 - var_seg8_01ea.prop_05) + Abs(var_seg8_009c.prop_05)) < (var_seg8_009c.prop_07 - 0.2#)))) Then  ' @0x628a
                var_seg8_00ec(global_00b0).prop_05 = (((var_seg8_0144((0)).prop_05 - var_seg8_01ea.prop_05) + Abs(var_seg8_009c.prop_05)) - 0.03#)  ' @0x62e8
            End If
            Call seg5_Proc4(var_seg8_00b0)  ' @0x6332
            GoTo Label_634e  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x633e
        End Select
    End Select
    Label_634e:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If (var_seg8_0060.prop_08) Then  ' @0x634e
    End If
End Sub

Sub ComStopDraw_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    Call PicLabel_MouseDown(local_01ee, local_01ee, local_01f0, local_01f0)  ' @0x6380
End Sub

Sub ComView_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_01f2 = 1  ' @0x63a0
    global_003e.prop_08 = 11  ' @0x63a8
    global_01f6.method_15(1)  ' @0x63b8¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    If (var_seg8_0060.prop_08) Then  ' @0x63d8
    End If
End Sub

Sub ComViewFont_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (((global_0034 <> 0) And (global_0034 <> 3))) Then  ' @0x640a
        Beep
    Else
        global_003e.prop_08 = 11  ' @0x642a
        global_01fa.method_15(1)  ' @0x643a¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
        global_003e.prop_08 = (0)  ' @0x645a
        If ((RTrim$(var_seg8_01fc) <> "")) Then  ' @0x6468
            If ((global_0034 = 0)) = False Then GoTo @0x64c4  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x6480
            var_seg8_00aa(global_0054) = var_seg8_01fc  ' @0x648e
            var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0x649e
            Call seg5_Proc11(var_seg8_0054)  ' @0x64b4
            GoTo Label_650c  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x64c0
            If ((global_0034 = 3)) = False Then GoTo Label_650c  ' «O¯d¼ÐÅÒ¡Gunreachable_part
            var_seg8_007a(global_0056) = var_seg8_01fc  ' @0x64d2
            var_seg8_0060.prop_0b = var_seg8_007a(global_0056)  ' @0x64e2
            Call seg5_Proc1(var_seg8_0056)  ' @0x64f8
        End If
        Label_650c:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        If (var_seg8_0060.prop_08) Then  ' @0x650c
        End If
    End If
End Sub

Sub ComW_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_003e.prop_08 = 11  ' @0x653e
    var_seg8_01fe = global_00f6.prop_34.prop_0b  ' @0x654e
    Call seg5_Proc8(var_seg8_01fe, local_0200)  ' @0x6562
    If ((Val(var_seg8_01fe) = var_seg8_017a)) Then  ' @0x6572
        global_003e.prop_08 = (0)  ' @0x6586
    Else
        If (local_0200) Then  ' @0x659e
            If (((Val(var_seg8_01fe) >= 1#) And (Val(var_seg8_01fe) <= 7.5#))) Then  ' @0x65a8
                var_seg8_0154 = var_seg8_01fe  ' @0x65d0
                var_seg8_017a = Val(var_seg8_0154)  ' @0x65da
                Call seg5_Proc6()  ' @0x65e6
                Call PDesign_Proc0()  ' @0x65ee
            End If
            global_00f6.prop_34 = var_seg8_0154  ' @0x65fa
        End If
        If ((var_seg8_0060.prop_08 And (global_0032 = 0))) Then  ' @0x6612
        End If
        global_003e.prop_08 = (0)  ' @0x6648
    End If
End Sub

Sub PDesign_Proc31()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    For local_0202 = 1 To global_0076  ' @0x665e
        var_seg8_005a(local_0202).prop_0a = (0)  ' @0x6670
    Next local_0202  ' @0x6686
End Sub

Sub PDesign_Proc32()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    For local_0204 = 1 To global_011e  ' @0x669a
        var_seg8_00ec(local_0204).prop_09 = (0)  ' @0x66ac
    Next local_0204  ' @0x66c2
End Sub

Sub PDesign_Proc33()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    var_seg8_0208.prop_09 = (0)  ' @0x66d6
    var_seg8_020e.prop_09 = (0)  ' @0x66e4
End Sub

Sub PDesign_Proc34()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    For local_0212 = 1 To global_00a6  ' @0x66fa
        var_seg8_004e(local_0212).prop_09 = (0)  ' @0x670c
    Next local_0212  ' @0x6722
    var_seg8_014a((0)).prop_09 = (0)  ' @0x672e
    var_seg8_0144((0)).prop_09 = (0)  ' @0x6742
End Sub

Sub PDesign_Proc35(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg8_0218.prop_09 = (0)  ' @0x675e
    If (((local_0214 = 0) And (global_0044 > 1))) Then  ' @0x676c
        var_seg8_021e.prop_09 = (0)
    End If
    var_seg8_0224.prop_09 = (0)  ' @0x6790
    var_seg8_022a.prop_08 = (0)  ' @0x679e
    var_seg8_0230.prop_08 = (0)  ' @0x67ac
    var_seg8_0124.prop_08 = (0)  ' @0x67ba
    var_seg8_0236.prop_08 = (0)  ' @0x67c8
    var_seg8_023c.prop_08 = (0)  ' @0x67d6
    var_seg8_0242.prop_08 = (0)  ' @0x67e4
    var_seg8_0248.prop_08 = (0)  ' @0x67f2
    var_seg8_024e.prop_08 = (0)  ' @0x6800
    var_seg8_0254.prop_08 = (0)  ' @0x680e
    var_seg8_025a.prop_08 = (0)  ' @0x681c
    var_seg8_0260.prop_08 = (0)  ' @0x682a
    If (((local_0214 = 0) And (global_0044 > 1))) Then  ' @0x6838
        var_seg8_00b8.prop_08 = (0)
    End If
    If (((local_0214 = 0) And (global_0044 > 1))) Then  ' @0x685c
        var_seg8_00e4.prop_08 = (0)
    End If
    If (((local_0214 = 0) And (global_0044 > 1))) Then  ' @0x6880
        var_seg8_0038.prop_09 = (0)
    End If
    If (((local_0214 = 0) And (global_0044 > 1))) Then  ' @0x68a4
        var_seg8_0066.prop_09 = (0)
    End If
    If (((local_0214 = 0) And (global_0044 > 1))) Then  ' @0x68c8
        var_seg8_006e.prop_09 = (0)
    End If
    var_seg8_01a0.prop_09 = (0)  ' @0x68ec
    var_seg8_0194.prop_09 = (0)  ' @0x68fa
    var_seg8_019a.prop_09 = (0)  ' @0x6908
    var_seg8_0266.prop_08 = (0)  ' @0x6916
    var_seg8_026c.prop_08 = (0)  ' @0x6924
    var_seg8_0272.prop_08 = (0)  ' @0x6932
    var_seg8_0278.prop_08 = (0)  ' @0x6940
    var_seg8_027e.prop_08 = (0)  ' @0x694e
    var_seg8_018a.prop_08 = (0)  ' @0x695c
    var_seg8_0184.prop_08 = (0)  ' @0x696a
    var_seg8_0284.prop_08 = (0)  ' @0x6978
    var_seg8_028a.prop_08 = (0)  ' @0x6986
    var_seg8_0290.prop_08 = (0)  ' @0x6994
End Sub

Sub PDesign_Proc36()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    For local_0294 = 1 To global_0080  ' @0x69aa
        var_seg8_0096(local_0294).prop_09 = (0)  ' @0x69bc
    Next local_0294  ' @0x69d2
End Sub

Sub PDesign_Proc37()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    For local_0296 = 1 To global_0076  ' @0x69e6
        var_seg8_005a(local_0296).prop_0a = (-1)  ' @0x69f8
    Next local_0296  ' @0x6a10
End Sub

Sub PDesign_Proc38()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    For local_0298 = 1 To global_011e  ' @0x6a24
        var_seg8_00ec(local_0298).prop_09 = (-1)  ' @0x6a36
    Next local_0298  ' @0x6a4e
End Sub

Sub PDesign_Proc39()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    var_seg8_0208.prop_09 = (-1)  ' @0x6a62
    var_seg8_020e.prop_09 = (-1)  ' @0x6a72
End Sub

Sub PDesign_Proc40()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    For local_029a = 1 To global_00a6  ' @0x6a8a
        var_seg8_004e(local_029a).prop_09 = (-1)  ' @0x6a9c
    Next local_029a  ' @0x6ab4
    var_seg8_014a((0)).prop_09 = (-1)  ' @0x6ac0
    var_seg8_0144((0)).prop_09 = (-1)  ' @0x6ad6
End Sub

Sub PDesign_Proc41()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    var_seg8_0218.prop_09 = (-1)  ' @0x6af4
    var_seg8_021e.prop_09 = (-1)  ' @0x6b04
    var_seg8_0224.prop_09 = (-1)  ' @0x6b14
    var_seg8_0060.prop_08 = (-1)  ' @0x6b24
    var_seg8_022a.prop_08 = (-1)  ' @0x6b34
    var_seg8_0230.prop_08 = (-1)  ' @0x6b44
    var_seg8_0124.prop_08 = (-1)  ' @0x6b54
    var_seg8_0236.prop_08 = (-1)  ' @0x6b64
    var_seg8_023c.prop_08 = (-1)  ' @0x6b74
    var_seg8_0242.prop_08 = (-1)  ' @0x6b84
    var_seg8_0248.prop_08 = (-1)  ' @0x6b94
    var_seg8_024e.prop_08 = (-1)  ' @0x6ba4
    var_seg8_0254.prop_08 = (-1)  ' @0x6bb4
    var_seg8_025a.prop_08 = (-1)  ' @0x6bc4
    var_seg8_0260.prop_08 = (-1)  ' @0x6bd4
    var_seg8_00b8.prop_08 = (-1)  ' @0x6be4
    var_seg8_00e4.prop_08 = (-1)  ' @0x6bf4
    var_seg8_0038.prop_09 = (-1)  ' @0x6c04
    var_seg8_0066.prop_09 = (-1)  ' @0x6c14
    var_seg8_006e.prop_09 = (-1)  ' @0x6c24
    var_seg8_01a0.prop_09 = (-1)  ' @0x6c34
    var_seg8_0194.prop_09 = (-1)  ' @0x6c44
    var_seg8_019a.prop_09 = (-1)  ' @0x6c54
    var_seg8_0266.prop_08 = (-1)  ' @0x6c64
    var_seg8_026c.prop_08 = (-1)  ' @0x6c74
    var_seg8_0272.prop_08 = (-1)  ' @0x6c84
    var_seg8_0278.prop_08 = (-1)  ' @0x6c94
    var_seg8_027e.prop_08 = (-1)  ' @0x6ca4
    var_seg8_018a.prop_08 = (-1)  ' @0x6cb4
    var_seg8_0184.prop_08 = (-1)  ' @0x6cc4
    var_seg8_0284.prop_08 = (-1)  ' @0x6cd4
    var_seg8_028a.prop_08 = (-1)  ' @0x6ce4
    var_seg8_0290.prop_08 = (-1)  ' @0x6cf4
End Sub

Sub PDesign_Proc42()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    For local_029c = 1 To global_0080  ' @0x6d0c
        var_seg8_0096(local_029c).prop_09 = (-1)  ' @0x6d1e
    Next local_029c  ' @0x6d36
End Sub

Sub PDesign_Proc43()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    For local_029e = 1 To global_011e  ' @0x6d4a
        var_seg8_00ec(local_029e).prop_0a = (0)  ' @0x6d5c
    Next local_029e  ' @0x6d72
End Sub

Sub PDesign_Proc44()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    For local_02a0 = 1 To global_00a6  ' @0x6d86
        var_seg8_004e(local_02a0).prop_0a = (0)  ' @0x6d98
    Next local_02a0  ' @0x6dae
End Sub

Sub PDesign_Proc45()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    If ((global_0034 = 0)) = False Then GoTo @0x6f1e  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x6dc2
    For local_02a2 = 0 To (var_seg8_00e4.prop_13 - 1)  ' @0x6dd0
        If ((Val(var_seg8_00e4.prop_15(local_02a2)) = var_seg8_004e(global_0054).prop_0d)) Then  ' @0x6dee
            global_0032 = 1  ' @0x6e1c
            var_seg8_00e4.prop_14 = local_02a2  ' @0x6e24
            local_02a4 = 1  ' @0x6e34
            global_0032 = 0  ' @0x6e3c
            GoTo Label_6e5a  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x6e44
        End If
    Next local_02a2  ' @0x6e4e
    Label_6e5a:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If ((local_02a4 = 0)) Then  ' @0x6e5a
        For local_02a2 = 0 To (var_seg8_00e4.prop_13 - 1)  ' @0x6e68
            If ((var_seg8_004e(global_0054).prop_0d < Val(var_seg8_00e4.prop_15(local_02a2)))) Then  ' @0x6e86
                local_02a6 = local_02a2  ' @0x6eb4
                GoTo Label_6ed4  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x6ebe
            End If
        Next local_02a2  ' @0x6ec8
        Label_6ed4:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        If ((local_02a6 = 0)) Then  ' @0x6ed4
            local_02a6 = (var_seg8_00e4.prop_13 - 1)
        End If
        global_0032 = 1  ' @0x6ef6
        var_seg8_00e4.prop_14 = local_02a6  ' @0x6efe
        global_0032 = 0  ' @0x6f0e
    End If
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x6f1a
    If ((global_0034 = 3)) = False Then GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    For local_02a2 = 0 To (var_seg8_00e4.prop_13 - 1)  ' @0x6f2c
        If ((Val(var_seg8_00e4.prop_15(local_02a2)) = var_seg8_005a(global_0056).prop_12)) Then  ' @0x6f4a
            global_0032 = 1  ' @0x6f78
            var_seg8_00e4.prop_14 = local_02a2  ' @0x6f80
            local_02a4 = 1  ' @0x6f90
            global_0032 = 0  ' @0x6f98
            GoTo Label_6fb6  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x6fa0
        End If
    Next local_02a2  ' @0x6faa
    Label_6fb6:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If ((local_02a4 = 0)) Then  ' @0x6fb6
        For local_02a2 = 0 To (var_seg8_00e4.prop_13 - 1)  ' @0x6fc4
            If ((var_seg8_005a(global_0056).prop_12 < Val(var_seg8_00e4.prop_15(local_02a2)))) Then  ' @0x6fe2
                local_02a6 = local_02a2  ' @0x7010
                GoTo Label_7030  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x701a
            End If
        Next local_02a2  ' @0x7024
        Label_7030:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        If ((local_02a6 = 0)) Then  ' @0x7030
            local_02a6 = (var_seg8_00e4.prop_13 - 1)
        End If
        global_0032 = 1  ' @0x7052
        var_seg8_00e4.prop_14 = local_02a6  ' @0x705a
        global_0032 = 0  ' @0x706a
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Form_Activate()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_02a8 = 2000  ' @0x7082
    If (var_seg8_0060.prop_08) Then  ' @0x708c
    End If
    global_003e.prop_08 = (0)  ' @0x70b6
End Sub

Sub Form_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (var_seg8_0060.prop_08) Then  ' @0x70cc
    End If
End Sub

Sub Form_DragOver(Source As Object, ByVal X As Single, ByVal Y As Single, ByVal State As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If (global_02b4) Then  ' @0x70fe
        local_02ac.method_20(2)  ' @0x7108
        Call PDesign_Proc91()  ' @0x7128
    End If
End Sub

Sub Form_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((local_02b6 = var_seg8_02ba)) Then  ' @0x713c
        Call seg5_Proc17()  ' @0x714c
        local_02b6 = 0  ' @0x7154
    End If
    If ((local_02b6 = var_seg8_02bc)) Then  ' @0x7160
        If (var_seg8_0060.prop_08) Then  ' @0x7170
            var_seg8_0060.method_19()  ' @0x719a
        End If
        local_02b6 = 0  ' @0x71b8
    End If
    If (((local_02b8 = 2) And (global_0034 = 0))) Then  ' @0x71c4
        If ((local_02b6 = Asc("B"))) = False Then GoTo @0x723a  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x71dc
        If ((var_seg8_0038.prop_13 = (0))) Then  ' @0x71f4
            var_seg8_0038.prop_13 = 1  ' @0x7208
        Else
            var_seg8_0038.prop_13 = (0)  ' @0x721c
        End If
        local_02b6 = 0  ' @0x722e
        GoTo Label_72fa  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x7236
        If ((local_02b6 = Asc("I"))) = False Then GoTo @0x7298  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        If ((var_seg8_0066.prop_13 = (0))) Then  ' @0x7252
            var_seg8_0066.prop_13 = 1  ' @0x7266
        Else
            var_seg8_0066.prop_13 = (0)  ' @0x727a
        End If
        local_02b6 = 0  ' @0x728c
        GoTo Label_72fa  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x7294
        If ((local_02b6 = Asc("U"))) = False Then GoTo Label_72fa  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        If ((var_seg8_006e.prop_13 = (0))) Then  ' @0x72b0
            var_seg8_006e.prop_13 = 1  ' @0x72c4
        Else
            var_seg8_006e.prop_13 = (0)  ' @0x72d8
        End If
        local_02b6 = 0  ' @0x72ea
    End If
    Label_72fa:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If (global_0040) Then  ' @0x72fa
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    ElseIf (((local_02b8 = 2) And (global_0034 = 0))) Then  ' @0x730e
        If ((local_02b6 = 9)) = False Then GoTo Label_73ec  ' «O¯d¼ÐÅÒ¡Gtarget_outside_region¡F@0x7326
        Call seg5_Proc10(var_seg8_0054)  ' @0x7334
        global_0054 = (global_0054 + 1)  ' @0x7340
        If ((global_0054 > global_00a6)) Then  ' @0x734e
            global_0054 = 1
        End If
        Call seg5_Proc11(var_seg8_0054)  ' @0x7364
        var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0x7370
        Call PDesign_Proc101()  ' @0x7386
        If (var_seg8_0060.prop_08) Then  ' @0x738e
            var_seg8_0060.method_19()  ' @0x73b8
        End If
        local_02b6 = 0  ' @0x73d6
    ElseIf ((local_02b8 = 2)) Then  ' @0x73ec
        If (local_02b6) = False Then GoTo @0x7408  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x73fa
        GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x7404¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
        Select Case local_02b6
        Case var_seg8_02be
            Call PDesign_Proc62()  ' @0x7416
            local_02b6 = 0  ' @0x741e
        Case Else
            Select Case PDesign_Proc62()
            Case var_seg8_02c0
                Call PDesign_Proc65()  ' @0x7438
                local_02b6 = 0  ' @0x7440
            Case Else
                Select Case PDesign_Proc65()
                Case var_seg8_02c2
                    Call PDesign_Proc63()  ' @0x745a
                    local_02b6 = 0  ' @0x7462
                Case Else
                    If ((PDesign_Proc63() = var_seg8_02c4)) Then GoTo @0x747a Else GoTo @0x7490
                    Call PDesign_Proc64()  ' @0x747c
                    local_02b6 = 0  ' @0x7484
                    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x748c
                End Select
            End Select
        End Select
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Form_KeyPress(KeyAscii As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((local_02c6 = 13)) Then  ' @0x74a8
        If ((global_0054 < 61)) Then  ' @0x74b8
            If ((global_0034 = 0)) Then  ' @0x74c8
                If ((((global_0120 = 0) And (var_seg8_0218.prop_09 = (-1))) And (global_003e.prop_07.prop_06 = "10"))) Then  ' @0x74d6
                    local_02c8 = global_0054  ' @0x7516
                    Call ComAddText_Click()  ' @0x7520
                    Call seg5_Proc10(var_seg8_0054)  ' @0x7528
                    var_seg8_004e(global_0054).prop_05 = var_seg8_004e(local_02c8).prop_05  ' @0x7534
                    var_seg8_004e(global_0054).prop_06 = (var_seg8_004e(local_02c8).prop_06 + var_seg8_004e(local_02c8).prop_08)  ' @0x7556
                    local_02c6 = 0  ' @0x758a
                    Call seg5_Proc11(var_seg8_0054)  ' @0x7592
                    If (var_seg8_0060.prop_08) Then  ' @0x759e
                        var_seg8_0060.method_19()  ' @0x75c8
                    End If
                End If
            End If
        End If
    End If
End Sub

Sub Form_Load()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_003e.prop_03 > 7200)) Then  ' @0x75fe
        global_00f6.prop_19 = 1  ' @0x7614
        global_00f6.prop_08 = 8900  ' @0x7622
        global_00f6.prop_07 = 11900  ' @0x7632
        global_00f6.prop_19 = 5  ' @0x7642
        var_seg8_018e = 4.25#  ' @0x7650
        var_seg8_0190 = 7.5#  ' @0x7660
        var_seg8_01ea.prop_07 = var_seg8_0190  ' @0x7670
        var_seg8_01e2.prop_08 = var_seg8_018e  ' @0x7680
        var_seg8_02d0 = var_seg8_02cc.prop_03  ' @0x7690
        var_seg8_02d8 = var_seg8_02d4.prop_04  ' @0x76a0
        var_seg8_02cc.prop_03 = 7.79#  ' @0x76b0
        var_seg8_02d4.prop_04 = 5.76#  ' @0x76c6
        var_seg8_02cc.prop_05 = var_seg8_02cc.prop_03  ' @0x76dc
        var_seg8_02cc.prop_06 = var_seg8_02d4.prop_04  ' @0x76ee
        var_seg8_02d4.prop_06 = var_seg8_02d4.prop_04  ' @0x7700
        var_seg8_02d4.prop_05 = var_seg8_02cc.prop_03  ' @0x7712
        global_00f6.prop_19 = 1  ' @0x7724
        local_02da = (((var_seg8_0218.prop_07 + var_seg8_021e.prop_07) + var_seg8_0224.prop_07) + 150)  ' @0x7732
        local_02da = ((global_00f6.prop_07 - local_02da) / 2)  ' @0x775e
        var_seg8_0218.prop_05 = (var_seg8_0218.prop_05 + local_02da)  ' @0x777e
        var_seg8_021e.prop_05 = (var_seg8_021e.prop_05 + local_02da)  ' @0x7798
        var_seg8_0224.prop_05 = (var_seg8_0224.prop_05 + local_02da)  ' @0x77b2
        var_seg8_0208.prop_04 = ((var_seg8_0208.prop_04 + local_02da) - 40)  ' @0x77cc
        var_seg8_020e.prop_04 = ((var_seg8_020e.prop_04 + local_02da) - 40)  ' @0x77ee
        var_seg8_02de.prop_04 = ((var_seg8_02de.prop_04 + local_02da) - 40)  ' @0x7810
        var_seg8_02e4.prop_05 = ((var_seg8_02e4.prop_05 + local_02da) - 40)  ' @0x7832
        var_seg8_02ea.prop_05 = ((var_seg8_02ea.prop_05 + local_02da) - 40)  ' @0x7854
        var_seg8_02f0.prop_02 = ((var_seg8_02f0.prop_02 + local_02da) - 40)  ' @0x7876
        global_00f6.prop_19 = 5  ' @0x7898
    Else
        var_seg8_018e = 3#  ' @0x78ac
        var_seg8_0190 = 6#  ' @0x78b4
    End If
    global_02f8 = global_02f6.prop_02  ' @0x78c0
    global_00f6.prop_05 = ((global_003e.prop_02 - global_00f6.prop_07) / 2)  ' @0x78d0
    global_00f6.prop_06 = ((global_003e.prop_03 - global_00f6.prop_08) / 2)  ' @0x78f4
    For local_02fa = 1 To 60  ' @0x7918
        var_seg8_00aa(local_02fa) = "Blank Line"  ' @0x792a
    Next local_02fa  ' @0x794a
    For local_02fa = 1 To 10  ' @0x7956
        var_seg8_007a(local_02fa) = "Blank Line"  ' @0x7966
    Next local_02fa  ' @0x7986
    For local_02fa = 0 To 15  ' @0x7992
        If ((local_02fa > 0)) Then  ' @0x79a4
            var_seg8_02fe(local_02fa).method_vt2c()  ' @0x79b2
        End If
        var_seg8_02fe(local_02fa).prop_03 = QBColor(local_02fa)  ' @0x79c6
        If ((local_02fa < 8)) Then  ' @0x79e0
            var_seg8_02fe(local_02fa).prop_05 = (var_seg8_02fe((0)).prop_05 + (local_02fa * (var_seg8_02fe((0)).prop_07 + 30)))  ' @0x79ee
        Else
            var_seg8_02fe(local_02fa).prop_06 = (var_seg8_02fe((0)).prop_06 + (var_seg8_02fe((0)).prop_08 + 30))  ' @0x7a38
            var_seg8_02fe(local_02fa).prop_05 = (var_seg8_02fe((0)).prop_05 + ((local_02fa - 8) * (var_seg8_02fe((0)).prop_07 + 30)))  ' @0x7a72
        End If
        var_seg8_02fe(local_02fa).prop_0a = (-1)  ' @0x7ac0
    Next local_02fa  ' @0x7ad8
    For local_02fa = 1 To 8  ' @0x7ae4
        var_seg8_0162(local_02fa).method_vt2c()  ' @0x7af4
        var_seg8_0162(local_02fa).prop_02 = var_seg8_0162((0)).prop_02  ' @0x7b04
    Next local_02fa  ' @0x7b24
    For local_02fa = 1 To 61  ' @0x7b30
        var_seg8_004e(local_02fa).method_vt2c()  ' @0x7b42
        var_seg8_004e(local_02fa).prop_00 = ""  ' @0x7b52
        If ((local_02fa <= 11)) Then  ' @0x7b70
            var_seg8_0096(local_02fa).method_vt2c()  ' @0x7b80
            var_seg8_0096(local_02fa).method_vt28()  ' @0x7b90
        End If
    Next local_02fa  ' @0x7ba6
    For local_02fa = 1 To 11  ' @0x7bb2
        var_seg8_005a(local_02fa).method_vt2c()  ' @0x7bc4
        var_seg8_005a(local_02fa).prop_0c = ""  ' @0x7bd4
    Next local_02fa  ' @0x7bf2
    For local_02fa = 1 To 61  ' @0x7bfe
        var_seg8_00ec(local_02fa).method_vt2c()  ' @0x7c10
        var_seg8_00ec(local_02fa).prop_00 = ""  ' @0x7c20
    Next local_02fa  ' @0x7c3e
    var_seg8_001a(1) = "Please Register Soon!  "  ' @0x7c4a
    var_seg8_001a(2) = "Thanks For Trying ViaPrint! "  ' @0x7c74
    var_seg8_001a(3) = "Just Call 1-800-854-4902!  "  ' @0x7ca4
    var_seg8_001a(4) = "Registration Is Easy!  "  ' @0x7cd2
    var_seg8_001a(5) = "That's 1-800-854-4902!  "  ' @0x7cfc
    If ((global_0074 = 21953)) Then  ' @0x7d28
        var_seg8_02e4.prop_00 = ""
    End If
    var_seg8_00d2(current_flag, 15)  ' partial @0x7d4c¡Fbare_array_fragment¡A­° partial¡]²Ä¤Q¤T½ü E¡^¡Fbare ´Ý¯d¥¼¥X²{¦b¤U¥y´è¬V¡A­° partial¡]²Ä¤Q¤G½ü E¡^
    var_seg8_00d2(1) = Str$(5)  ' @0x7d5c¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(2) = Str$(6)  ' @0x7d6a¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(3) = Str$(7)  ' @0x7d78¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(4) = Str$(8)  ' @0x7d86¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(5) = Str$(9)  ' @0x7d94¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(6) = Str$(10)  ' @0x7da2¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(7) = Str$(11)  ' @0x7db0¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(8) = Str$(12)  ' @0x7dc0¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(9) = Str$(14)  ' @0x7dd0¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(10) = Str$(16)  ' @0x7de0¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(11) = Str$(18)  ' @0x7df0¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(12) = Str$(24)  ' @0x7e02¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(13) = Str$(36)  ' @0x7e14¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(14) = Str$(48)  ' @0x7e26¡FStr$¡]dispatch id45¡^
    var_seg8_00d2(15) = Str$(72)  ' @0x7e38¡FStr$¡]dispatch id45¡^
    var_seg8_0302(current_flag, 29)  ' partial @0x7e4a¡Fbare_array_fragment¡A­° partial¡]²Ä¤Q¤T½ü E¡^¡Fbare ´Ý¯d¥¼¥X²{¦b¤U¥y´è¬V¡A­° partial¡]²Ä¤Q¤G½ü E¡^
    var_seg8_0302(0) = "Custom"  ' @0x7e5a
    var_seg8_0302(1) = "Avery® 5165 (11 x 8.5 Full Page / Flyer)"  ' @0x7e74
    var_seg8_0302(2) = "Avery® 5197... (1.5 x 4 5-1/4 Diskette)"  ' @0x7eb0
    var_seg8_0302(3) = "Avery® 5196... (2.75 x 2.75 3-1/2 Inch Diskette)"  ' @0x7eea
    var_seg8_0302(4) = "Avery® 5267 (.5 x 1.75 Return Address)"  ' @0x7f2e
    var_seg8_0302(5) = "Avery® 5160/5260 (1 x 2.625 Address)"  ' @0x7f68
    var_seg8_0302(6) = "Avery® 5161/5261 (1 x 4 Address)"  ' @0x7fa0
    var_seg8_0302(7) = "Avery® 5162/5262 (1.333 x 4 Address)"  ' @0x7fd4
    var_seg8_0302(8) = "Avery® 5163 (2 x 4 Address/Shipping)"  ' @0x800c
    var_seg8_0302(9) = "Avery® 5164 (3.333 x 4 Address/Shipping)"  ' @0x8044
    var_seg8_0302(10) = "Avery® 5667 (.5 x 1.75 Clear Return Address)"  ' @0x8080
    var_seg8_0302(11) = "Avery® 5660 (1 x 2.833 Clear Address)"  ' @0x80c0
    var_seg8_0302(12) = "Avery® 5661 (1 x 4.25 Clear Address)"  ' @0x80fa
    var_seg8_0302(13) = "Avery® 5662 (1.333 x 4.25 Clear Address)"  ' @0x8134
    var_seg8_0302(14) = "Avery® 5663 (2 x 4.25 Clear Address)"  ' @0x8172
    var_seg8_0302(15) = "Avery® 5664 (3.333 x 4.25 Clear Address/Shipping)"  ' @0x81ac
    var_seg8_0302(16) = "Avery® 5266 (.667 x 3.438 File Folder)"  ' @0x81f2
    var_seg8_0302(17) = "Avery® 5293 (1.625 Diameter Round Label)"  ' @0x822e
    var_seg8_0302(18) = "Avery® 5294 (2.5 Diameter Round Label)"  ' @0x826c
    var_seg8_0302(19) = "Avery® 5295 (3.333 Diameter Round Label)"  ' @0x82a8
    var_seg8_0302(20) = "Avery® 5198 (1.667 x 3.5 Audio Cassette)"  ' @0x82e6
    var_seg8_0302(21) = "Avery® 5199 (1.833 x 3.063 Video Cassette FACE)"  ' @0x8324
    var_seg8_0302(22) = "Avery®      (.667 x 5.813 Video Cassette SPINE)"  ' @0x8368
    var_seg8_0302(23) = "Avery® 5095... (2.333 x 3.375 Name Badge)"  ' @0x83ac
    var_seg8_0302(24) = "Avery® 5371 (2 x 3.5 Business Card)"  ' @0x83ea
    var_seg8_0302(25) = "Avery® 5383... (2.167 x 3.5 Name Tag)"  ' @0x8422
    var_seg8_0302(26) = "Avery® 5384 (3 x 4 Name Tag)"  ' @0x845c
    var_seg8_0302(27) = "Avery® 5385 (2.167 x 4 Rotary Index Card)"  ' @0x848e
    var_seg8_0302(28) = "Avery® 5386/5388 (3 x 5 Rotary Index Card)"  ' @0x84cc
    var_seg8_0302(29) = "Avery® 5389 (4 x 6 Index/Post Card)"  ' @0x850c
    global_0180 = 0  ' @0x8544
    var_seg8_0152 = 1#  ' @0x854c
    var_seg8_017a = 3.75#  ' @0x8554
    var_seg8_0184.prop_0b = LTrim$(Str$(var_seg8_0152))  ' @0x8564¡FStr$¡]dispatch id45¡^
    var_seg8_018a.prop_0b = LTrim$(Str$(var_seg8_017a))  ' @0x8578¡FStr$¡]dispatch id45¡^
    global_016c = 2  ' @0x858c
    var_seg8_0172 = 0.5#  ' @0x8594
    var_seg8_0174 = 0.5#  ' @0x85a4
    var_seg8_0178 = 0.5#  ' @0x85b4
    var_seg8_0176 = 0.5#  ' @0x85c4
    var_seg8_01c8 = 11  ' @0x85d4
    var_seg8_0170 = 8.5#  ' @0x85e0
    var_seg8_017c = 0#  ' @0x85f0
    var_seg8_017e = 0#  ' @0x85f8
    global_00a6 = (global_00a6 + 1)  ' @0x8600
    global_0054 = global_00a6  ' @0x860e
    var_seg8_004e(global_0054).prop_00 = var_seg8_00aa(global_0054)  ' @0x8618
    For local_02fa = 0 To (global_003e.prop_04 - 1)  ' @0x8636
        var_seg8_00b8.method_2(global_003e.prop_05(local_02fa))  ' @0x8654¡Fmethod_2 ±À©w AddItem¡]Tier B ¦WºÙ¡^
    Next local_02fa  ' @0x8688
    If (var_seg8_004e(global_0054).prop_0e) Then  ' @0x8694
        var_seg8_0038.prop_13 = 1
    End If
    If (var_seg8_004e(global_0054).prop_0f) Then  ' @0x86b6
        var_seg8_0066.prop_13 = 1
    End If
    If (var_seg8_004e(global_0054).prop_11) Then  ' @0x86d8
        var_seg8_006e.prop_13 = 1
    End If
    var_seg8_00dc(current_flag, var_seg8_00b8.prop_13)  ' partial @0x86fa¡F°ïÅ|´Ý¯d 1 ­Ó¹Bºâ¦¡¡]¸ó±Ô­z©µÄò©Î¿ò¥¢¥¼°Ï¤À¡^¡Fbare ´Ý¯d¥¼³Q¤U¤@±Ô­z®ø¶O¡A­° partial¡]²Ä¤Q¤@½ü D ¸Û¹ê­°¯Å¡^
    var_seg8_004e((0)).prop_0c = var_seg8_00b8.prop_15((0))  ' @0x872a
    For local_02fa = 1 To 15  ' @0x8748
        var_seg8_004e((0)).prop_0d = Val(var_seg8_00d2(local_02fa))  ' @0x875a
        var_seg8_0308 = LTrim$(var_seg8_004e((0)).prop_0d)  ' @0x8778
        If ((var_seg8_030a <> var_seg8_0308)) Then  ' @0x8790
            var_seg8_00dc(1) = (var_seg8_00dc(1) + 1)  ' @0x87a0
            var_seg8_00c6(1, var_seg8_00dc(1)) = LTrim$(var_seg8_004e((0)).prop_0d)  ' @0x87b6
            var_seg8_030a = var_seg8_00c6(1, var_seg8_00dc(1))  ' @0x87da
        End If
    Next local_02fa  ' @0x87f4
    global_0032 = 1  ' @0x8800
    var_seg8_00b8.prop_14 = (0)  ' @0x8808
    global_0032 = 0  ' @0x8816
    var_seg8_004e((0)).prop_0c = var_seg8_00b8.prop_15(var_seg8_00b8.prop_14)  ' @0x881e
    var_seg8_004e((0)).prop_0d = Val(var_seg8_00c6((var_seg8_00b8.prop_14 + 1), 4))  ' @0x8840
    var_seg8_004e(global_0054).prop_0c = var_seg8_004e((0)).prop_0c  ' @0x886c
    var_seg8_004e(global_0054).prop_0d = var_seg8_004e((0)).prop_0d  ' @0x888c
    var_seg8_005a((0)).prop_0d = var_seg8_004e((0)).prop_0c  ' @0x88ac
    var_seg8_005a((0)).prop_12 = var_seg8_004e((0)).prop_0d  ' @0x88ca
    For local_02fa = 1 To var_seg8_00dc((var_seg8_00b8.prop_14 + 1))  ' @0x88e8
        var_seg8_00e4.method_2(var_seg8_00c6((var_seg8_00b8.prop_14 + 1), local_02fa))  ' @0x890c¡Fmethod_2 ±À©w AddItem¡]Tier B ¦WºÙ¡^
    Next local_02fa  ' @0x8948
    Call PDesign_Proc45()  ' @0x8954
    global_0034 = 0  ' @0x895c
    var_seg8_0102.prop_08 = var_seg8_0152  ' @0x8964
    var_seg8_0102.prop_07 = var_seg8_017a  ' @0x8974
    var_seg8_009c.prop_08 = var_seg8_0152  ' @0x8984
    var_seg8_009c.prop_07 = var_seg8_017a  ' @0x8994
    var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0x89a4
    Call PDesign_Proc60(var_seg8_0054)  ' @0x89ba
    Call seg5_Proc11(var_seg8_0054)  ' @0x89c6
    var_seg8_004e(global_0054).prop_0a = (-1)  ' @0x89d2
    var_seg8_030e.prop_05 = (-40)  ' @0x89ea
    var_seg8_0314.prop_04 = (-40)  ' @0x89fc
    var_seg8_015c = "Untitled"  ' @0x8a0e
    global_00f0 = (var_seg8_015c & ".LBL")  ' @0x8a26
    global_00f6.prop_00 = ("ViaPrint Label Design: " & UCase$(var_seg8_00f0))  ' @0x8a40
    global_0318 = var_seg8_009c.prop_01  ' @0x8a74
    var_seg8_01a4 = 0.11#  ' @0x8a84
    var_seg8_01a6 = 0.11#  ' @0x8a94
    var_seg8_01a8 = 0.15#  ' @0x8aa4
    var_seg8_01aa = 0.15#  ' @0x8ab4
    var_seg8_01ac = 0.15#  ' @0x8ac4
    var_seg8_01ae = 0.15#  ' @0x8ad4
    var_seg8_01b0 = 0.18#  ' @0x8ae4
    var_seg8_01b2 = 0.18#  ' @0x8af4
    global_031a = 1  ' @0x8b04
    var_seg8_031e.prop_05 = 8  ' @0x8b0c
    Call seg5_Proc6()  ' @0x8b1a
    Call seg5_Proc5()  ' @0x8b22
    var_seg8_0322 = 0.125#  ' @0x8b2a
    global_0324 = 1  ' @0x8b3a
    var_seg8_009c.method_4()  ' @0x8b42
    global_0052 = 0  ' @0x8b60
    If ((global_0074 <> 21953)) Then  ' @0x8b68
        var_seg8_0328.prop_00 = "ViaPrint Ultra Ad!"  ' @0x8b78
    End If
End Sub

Sub Form_Unload(Cancel As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    For local_032e = 60 To 1 Step (-1)  ' @0x8bac
        var_seg8_004e(local_032e).method_vt30()  ' @0x8bc2¡Fvtable offset 0x30 method¡A¦WºÙ¥¼©w
        If ((local_032e <= 10)) Then  ' @0x8bd2
            var_seg8_0096(local_032e).method_vt30()  ' @0x8be0¡Fvtable offset 0x30 method¡A¦WºÙ¥¼©w
        End If
    Next local_032e  ' @0x8bf4
    If ((global_0330 <> 0)) Then  ' @0x8c00
        local_0334 = DeleteMetaFile(global_0330)  ' @0x8c0e¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x8e8
    End If
End Sub

Sub ImageCorners_MouseDown(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Image¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((global_0034 = 0)) = False Then GoTo @0x8c4c  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x8c30
    Beep  ' @0x8c3e
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x8c42
    GoTo Label_8ca4  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x8c48
    If ((global_0034 = 1)) = False Then GoTo @0x8c6a  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    Call seg5_Proc12(var_seg8_0092)  ' @0x8c5a
    GoTo Label_8ca4  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x8c66
    If ((global_0034 = 2)) = False Then GoTo @0x8c88  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    Call seg5_Proc3(var_seg8_00b0)  ' @0x8c78
    GoTo Label_8ca4  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x8c84
    If ((global_0034 = 3)) = False Then GoTo Label_8ca4  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    Beep  ' @0x8c96
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x8c9a
    Label_8ca4:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    Call PDesign_Proc31()  ' @0x8ca4
    Call PDesign_Proc34()  ' @0x8cac
    Call PDesign_Proc36()  ' @0x8cb4
    Call PDesign_Proc32()  ' @0x8cbc
    global_02b4 = 1  ' @0x8cc4
    global_0052 = 1  ' @0x8ccc
    var_seg8_0060.prop_08 = (0)  ' @0x8cd4
    global_0340 = local_0336  ' @0x8ce2
    If (global_0034) = False Then GoTo @0x8cfa  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x8cec
    GoTo Label_9166  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x8cf6¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 1
        var_seg8_0096(global_0092).prop_0a = (0)  ' @0x8d06
        If (global_0340) = False Then GoTo @0x8d2a  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x8d1c
        GoTo Label_8ea6  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x8d26¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
        Select Case global_0340
        Case 1, 2
            var_seg8_0342 = (var_seg8_0096(global_0092).prop_05 + var_seg8_0096(global_0092).prop_07)  ' @0x8d40
            var_seg8_0344 = (var_seg8_0096(global_0092).prop_06 + var_seg8_0096(global_0092).prop_08)  ' @0x8d6a
        Case 3, 4
            var_seg8_0342 = var_seg8_0096(global_0092).prop_05  ' @0x8dae
            var_seg8_0344 = (var_seg8_0096(global_0092).prop_06 + var_seg8_0096(global_0092).prop_08)  ' @0x8dc6
        Case 5, 6
            var_seg8_0342 = var_seg8_0096(global_0092).prop_05  ' @0x8e0a
            var_seg8_0344 = var_seg8_0096(global_0092).prop_06  ' @0x8e22
        Case 7, 8
            var_seg8_0342 = (var_seg8_0096(global_0092).prop_05 + var_seg8_0096(global_0092).prop_07)  ' @0x8e54
            var_seg8_0344 = var_seg8_0096(global_0092).prop_06  ' @0x8e7e
        Case Else
            GoTo Label_8ea6  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x8e96
        End Select
        Label_8ea6:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        local_033c = var_seg8_0096(global_0092).prop_05  ' @0x8ea6
        local_033e = var_seg8_0096(global_0092).prop_06  ' @0x8ebe
        var_seg8_00ec(61).prop_06 = var_seg8_0096(global_0092).prop_06  ' @0x8ed6
        var_seg8_00ec(61).prop_05 = var_seg8_0096(global_0092).prop_05  ' @0x8ef8
        var_seg8_00ec(61).prop_07 = var_seg8_0096(global_0092).prop_07  ' @0x8f1a
        var_seg8_00ec(61).prop_08 = var_seg8_0096(global_0092).prop_08  ' @0x8f3c
        var_seg8_00ec(61).prop_0a = (-1)  ' @0x8f5e
        var_seg8_00ec(61).prop_09 = (0)  ' @0x8f76
    Case Else
        If ((global_0340 = 2)) Then GoTo @0x8f9a Else GoTo @0x915a
        If (global_0340) = False Then GoTo @0x8faa  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x8f9c
        GoTo Label_9126  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x8fa6¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
        Select Case global_0340
        Case 1, 2
            var_seg8_0342 = (var_seg8_00ec(global_00b0).prop_05 + var_seg8_00ec(global_00b0).prop_07)  ' @0x8fc0
            var_seg8_0344 = (var_seg8_00ec(global_00b0).prop_06 + var_seg8_00ec(global_00b0).prop_08)  ' @0x8fea
        Case 3, 4
            var_seg8_0342 = var_seg8_00ec(global_00b0).prop_05  ' @0x902e
            var_seg8_0344 = (var_seg8_00ec(global_00b0).prop_06 + var_seg8_00ec(global_00b0).prop_08)  ' @0x9046
        Case 5, 6
            var_seg8_0342 = var_seg8_00ec(global_00b0).prop_05  ' @0x908a
            var_seg8_0344 = var_seg8_00ec(global_00b0).prop_06  ' @0x90a2
        Case 7, 8
            var_seg8_0342 = (var_seg8_00ec(global_00b0).prop_05 + var_seg8_00ec(global_00b0).prop_07)  ' @0x90d4
            var_seg8_0344 = var_seg8_00ec(global_00b0).prop_06  ' @0x90fe
        Case Else
            GoTo Label_9126  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x9116
        End Select
        Label_9126:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        local_033c = var_seg8_00ec(global_00b0).prop_05  ' @0x9126
        local_033e = var_seg8_00ec(global_00b0).prop_06  ' @0x913e
        GoTo Label_9166  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x9156
    End Select
    Label_9166:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_00f6.prop_19 = 3  ' @0x9166
    global_00f6.prop_0d = 3  ' @0x9174
    local_0346 = ((global_00f6.prop_06 + 290) / global_003e.prop_0a)  ' @0x9186
    local_0348 = (global_00f6.prop_05 / global_003e.prop_09)  ' @0x91aa
    var_seg8_034c.field_1756 = ((var_seg8_0102.prop_06 + local_0346) + 3)  ' @0x91c4
    var_seg8_034c.field_174e = ((var_seg8_0102.prop_05 + local_0348) + 3)  ' @0x91e6
    var_seg8_034c.field_175e = ((var_seg8_034c.field_174e + var_seg8_0102.prop_07) - 2)  ' @0x9208
    var_seg8_034c.field_1766 = ((var_seg8_034c.field_1756 + var_seg8_0102.prop_08) - 3)  ' @0x922e
    Call ClipCursor(var_seg8_034c)  ' @0x9254
    global_00f6.prop_19 = 5  ' @0x9264
    global_00f6.prop_0d = 5  ' @0x9272
    var_seg8_009c.method_4()  ' @0x9284
    var_seg8_0162(local_0336).method_20()  ' @0x92a2
    var_seg8_0124.method_19()  ' @0x92cc
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub ImageCorners_MouseUp(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Image¡]±À©w¡^¡Aindex 6¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
End Sub

Sub ImagePalette_Click(ByVal Index As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Label¡]±À©w¡^¡Aindex 1¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((global_00fe = 1)) Then  ' @0x92fa
        If ((global_0034 = 0)) = False Then GoTo @0x9340  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x9308
        var_seg8_004e(global_0054).prop_04 = QBColor(local_0358)  ' @0x9316
        Call seg5_Proc11(var_seg8_0054)  ' @0x9330
        GoTo @0x93f8  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x933c
        If ((global_0034 = 3)) = False Then GoTo @0x9378  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg8_005a(global_0056).prop_04 = QBColor(local_0358)  ' @0x934e
        Call seg5_Proc1(var_seg8_0056)  ' @0x9368
        GoTo @0x93f8  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x9374
        If ((global_0034 = 2)) = False Then GoTo Label_93f2  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        If ((local_0358 <> 15)) Then  ' @0x9386
            var_seg8_00ec(global_00b0).prop_1f = 1  ' @0x9398
            var_seg8_00ec(global_00b0).prop_03 = QBColor(local_0358)  ' @0x93b0
        Else
            var_seg8_00ec(global_00b0).prop_1f = (0)  ' @0x93d2
        End If
        GoTo @0x93f8  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x93ec
        Label_93f2:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        Beep  ' @0x93f2
    Else
        If ((local_0358 <> 15)) Then  ' @0x9400
            var_seg8_004e(global_0054).prop_03 = QBColor(local_0358)  ' @0x9410
        Else
            var_seg8_004e(global_0054).prop_03 = var_seg8_0318  ' @0x9430
        End If
        Call seg5_Proc14()  ' @0x944c
    End If
    var_seg8_0114.prop_0a = (0)  ' @0x9458
    Call PDesign_Proc41()  ' @0x9466
    var_seg8_0102.prop_09 = (-1)  ' @0x946e
    var_seg8_0108.prop_06 = (-1)  ' @0x947e
    var_seg8_010e.prop_06 = (-1)  ' @0x948e
    If (var_seg8_0060.prop_08) = False Then GoTo @0x94ca  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x949e
End Sub

Sub LineText_Change()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0034 = 3)) Then  ' @0x94f0
        var_seg8_007a(global_0056) = var_seg8_0060.prop_0b  ' @0x94fe
        var_seg8_005a(global_0056).prop_0c = var_seg8_0060.prop_0b  ' @0x9514
        If ((var_seg8_0030 = 0)) Then  ' @0x952e
            Call seg5_Proc1(var_seg8_0056)  ' @0x953c
        End If
    Else
        var_seg8_00aa(global_0054) = var_seg8_0060.prop_0b  ' @0x9552
        var_seg8_004e(global_0054).prop_00 = var_seg8_0060.prop_0b  ' @0x9568
        If ((var_seg8_0030 = 0)) Then  ' @0x9582
            Call seg5_Proc11(var_seg8_0054)  ' @0x9590
        End If
    End If
End Sub

Sub LineText_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((Len(var_seg8_0060.prop_0b) > (0))) Then  ' @0x95ac
        var_seg8_0060.prop_19 = (0)  ' @0x95c6
        var_seg8_0060.prop_1a = Len(var_seg8_0060.prop_0b)  ' @0x95d4
    End If
End Sub

Sub LineText_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_0052 = 1  ' @0x95f8
End Sub

Sub PDesign_Proc59(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg8_005a(local_035e).prop_06 = Abs(var_seg8_009c.prop_06)  ' @0x9608
    var_seg8_005a(local_035e).prop_05 = Abs(var_seg8_009c.prop_05)  ' @0x9624
End Sub

Sub PDesign_Proc60(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg8_004e(local_0360).prop_06 = Abs(var_seg8_009c.prop_06)  ' @0x9648
    var_seg8_004e(local_0360).prop_05 = Abs(var_seg8_009c.prop_05)  ' @0x9664
End Sub

Sub PDesign_Proc61(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg8_0096(local_0362).prop_06 = (Abs(var_seg8_009c.prop_06) + 0.03#)  ' @0x9688
    var_seg8_0096(local_0362).prop_05 = (Abs(var_seg8_009c.prop_05) + 0.03#)  ' @0x96b2
End Sub

Sub PDesign_Proc62()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    If (global_0034) = False Then GoTo @0x96f2  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x96e4
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x96ee¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        Call seg5_Proc10(var_seg8_0054)  ' @0x96fe
        If ((((var_seg8_004e(global_0054).prop_06 + var_seg8_004e(global_0054).prop_08) + var_seg8_0322) < (var_seg8_009c.prop_06 + var_seg8_009c.prop_08))) Then  ' @0x970a
            local_0364 = (var_seg8_004e(global_0054).prop_06 / var_seg8_0322)  ' @0x9750
            var_seg8_004e(global_0054).prop_06 = (var_seg8_0322 * (local_0364 + 1))  ' @0x9770
        Else
            var_seg8_004e(global_0054).prop_06 = ((var_seg8_009c.prop_06 + var_seg8_009c.prop_08) - var_seg8_004e(global_0054).prop_08)  ' @0x979c
        End If
        Call seg5_Proc11(var_seg8_0054)  ' @0x97d8
    Case Else
        Select Case seg5_Proc11(var_seg8_0054)
        Case 1
            Call seg5_Proc12(var_seg8_0092)  ' @0x97f4
            If ((((var_seg8_0096(global_0092).prop_06 + var_seg8_0096(global_0092).prop_08) + var_seg8_0322) < (var_seg8_009c.prop_06 + var_seg8_009c.prop_08))) Then  ' @0x9800
                local_0364 = (var_seg8_0096(global_0092).prop_06 / var_seg8_0322)  ' @0x9846
                var_seg8_0096(global_0092).prop_06 = (var_seg8_0322 * (local_0364 + 1))  ' @0x9866
            Else
                var_seg8_0096(global_0092).prop_06 = ((var_seg8_009c.prop_06 + var_seg8_009c.prop_08) - var_seg8_0096(global_0092).prop_08)  ' @0x9892
            End If
            Call seg5_Proc13(var_seg8_0092)  ' @0x98ce
        Case Else
            Select Case seg5_Proc13(var_seg8_0092)
            Case 2
                Call seg5_Proc3(var_seg8_00b0)  ' @0x98ea
                If ((((var_seg8_00ec(global_00b0).prop_06 + var_seg8_00ec(global_00b0).prop_08) + var_seg8_0322) < (var_seg8_009c.prop_06 + var_seg8_009c.prop_08))) Then  ' @0x98f6
                    local_0364 = (var_seg8_00ec(global_00b0).prop_06 / var_seg8_0322)  ' @0x993c
                    var_seg8_00ec(global_00b0).prop_06 = (var_seg8_0322 * (local_0364 + 1))  ' @0x995c
                Else
                    var_seg8_00ec(global_00b0).prop_06 = ((var_seg8_009c.prop_06 + var_seg8_009c.prop_08) - var_seg8_00ec(global_00b0).prop_08)  ' @0x9988
                End If
                Call seg5_Proc4(var_seg8_00b0)  ' @0x99c4
            Case Else
                If ((seg5_Proc4(var_seg8_00b0) = 3)) Then GoTo @0x99de Else GoTo @0x9aca
                Call seg5_Proc0(var_seg8_0056)  ' @0x99e0
                If ((((var_seg8_005a(global_0056).prop_06 + var_seg8_005a(global_0056).prop_08) + var_seg8_0322) < (var_seg8_009c.prop_06 + var_seg8_009c.prop_08))) Then  ' @0x99ec
                    local_0364 = (var_seg8_005a(global_0056).prop_06 / var_seg8_0322)  ' @0x9a32
                    var_seg8_005a(global_0056).prop_06 = (var_seg8_0322 * (local_0364 + 1))  ' @0x9a52
                Else
                    var_seg8_005a(global_0056).prop_06 = ((var_seg8_009c.prop_06 + var_seg8_009c.prop_08) - var_seg8_005a(global_0056).prop_08)  ' @0x9a7e
                End If
                Call seg5_Proc1(var_seg8_0056)  ' @0x9aba
                GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x9ac6
            End Select
        End Select
    End Select
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub PDesign_Proc63()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    If (global_0034) = False Then GoTo @0x9aec  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x9ade
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x9ae8¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        Call seg5_Proc10(var_seg8_0054)  ' @0x9af8
        If (((var_seg8_004e(global_0054).prop_05 - var_seg8_0322) > var_seg8_009c.prop_05)) Then  ' @0x9b04
            local_0366 = (var_seg8_004e(global_0054).prop_05 / var_seg8_0322)  ' @0x9b2c
            var_seg8_004e(global_0054).prop_05 = (var_seg8_0322 * (local_0366 - 1))  ' @0x9b4c
        Else
            var_seg8_004e(global_0054).prop_05 = var_seg8_009c.prop_05  ' @0x9b78
        End If
        Call seg5_Proc11(var_seg8_0054)  ' @0x9b96
    Case Else
        Select Case seg5_Proc11(var_seg8_0054)
        Case 1
            Call seg5_Proc12(var_seg8_0092)  ' @0x9bb2
            If (((var_seg8_0096(global_0092).prop_05 - var_seg8_0322) > var_seg8_009c.prop_05)) Then  ' @0x9bbe
                local_0366 = (var_seg8_0096(global_0092).prop_05 / var_seg8_0322)  ' @0x9be6
                var_seg8_0096(global_0092).prop_05 = (var_seg8_0322 * (local_0366 - 1))  ' @0x9c06
            Else
                var_seg8_0096(global_0092).prop_05 = var_seg8_009c.prop_05  ' @0x9c32
            End If
            Call seg5_Proc13(var_seg8_0092)  ' @0x9c50
        Case Else
            Select Case seg5_Proc13(var_seg8_0092)
            Case 2
                Call seg5_Proc3(var_seg8_00b0)  ' @0x9c6c
                If (((var_seg8_00ec(global_00b0).prop_05 - var_seg8_0322) > var_seg8_009c.prop_05)) Then  ' @0x9c78
                    local_0366 = (var_seg8_00ec(global_00b0).prop_05 / var_seg8_0322)  ' @0x9ca0
                    var_seg8_00ec(global_00b0).prop_05 = (var_seg8_0322 * (local_0366 - 1))  ' @0x9cc0
                Else
                    var_seg8_00ec(global_00b0).prop_05 = var_seg8_009c.prop_05  ' @0x9cec
                End If
                Call seg5_Proc4(var_seg8_00b0)  ' @0x9d0a
            Case Else
                If ((seg5_Proc4(var_seg8_00b0) = 3)) Then GoTo @0x9d24 Else GoTo @0x9dd4
                Call seg5_Proc0(var_seg8_0056)  ' @0x9d26
                If (((var_seg8_005a(global_0056).prop_05 - var_seg8_0322) > var_seg8_009c.prop_05)) Then  ' @0x9d32
                    local_0366 = (var_seg8_005a(global_0056).prop_05 / var_seg8_0322)  ' @0x9d5a
                    var_seg8_005a(global_0056).prop_05 = (var_seg8_0322 * (local_0366 - 1))  ' @0x9d7a
                Else
                    var_seg8_005a(global_0056).prop_05 = var_seg8_009c.prop_05  ' @0x9da6
                End If
                Call seg5_Proc1(var_seg8_0056)  ' @0x9dc4
                GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x9dd0
            End Select
        End Select
    End Select
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub PDesign_Proc64()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    If (global_0034) = False Then GoTo @0x9df6  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x9de8
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x9df2¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        Call seg5_Proc10(var_seg8_0054)  ' @0x9e02
        If ((((var_seg8_004e(global_0054).prop_05 + var_seg8_004e(global_0054).prop_07) + var_seg8_0322) < (var_seg8_009c.prop_05 + var_seg8_009c.prop_07))) Then  ' @0x9e0e
            local_0368 = (var_seg8_004e(global_0054).prop_05 / var_seg8_0322)  ' @0x9e54
            var_seg8_004e(global_0054).prop_05 = (var_seg8_0322 * (local_0368 + 1))  ' @0x9e74
        Else
            var_seg8_004e(global_0054).prop_05 = ((var_seg8_009c.prop_05 + var_seg8_009c.prop_07) - var_seg8_004e(global_0054).prop_07)  ' @0x9ea0
        End If
        Call seg5_Proc11(var_seg8_0054)  ' @0x9eda
    Case Else
        Select Case seg5_Proc11(var_seg8_0054)
        Case 1
            Call seg5_Proc12(var_seg8_0092)  ' @0x9ef6
            If ((((var_seg8_0096(global_0092).prop_05 + var_seg8_0096(global_0092).prop_07) + var_seg8_0322) < (var_seg8_009c.prop_05 + var_seg8_009c.prop_07))) Then  ' @0x9f02
                local_0368 = (var_seg8_0096(global_0092).prop_05 / var_seg8_0322)  ' @0x9f48
                var_seg8_0096(global_0092).prop_05 = (var_seg8_0322 * (local_0368 + 1))  ' @0x9f68
            Else
                var_seg8_0096(global_0092).prop_05 = ((var_seg8_009c.prop_05 + var_seg8_009c.prop_07) - var_seg8_00ec(global_0092).prop_07)  ' @0x9f94
            End If
            Call seg5_Proc13(var_seg8_0092)  ' @0x9fce
        Case Else
            Select Case seg5_Proc13(var_seg8_0092)
            Case 2
                Call seg5_Proc3(var_seg8_00b0)  ' @0x9fea
                If ((((var_seg8_00ec(global_00b0).prop_05 + var_seg8_00ec(global_00b0).prop_07) + var_seg8_0322) < (var_seg8_009c.prop_05 + var_seg8_009c.prop_07))) Then  ' @0x9ff6
                    local_0368 = (var_seg8_00ec(global_00b0).prop_05 / var_seg8_0322)  ' @0xa03c
                    var_seg8_00ec(global_00b0).prop_05 = (var_seg8_0322 * (local_0368 + 1))  ' @0xa05c
                Else
                    var_seg8_00ec(global_00b0).prop_05 = ((var_seg8_009c.prop_05 + var_seg8_009c.prop_07) - var_seg8_00ec(global_00b0).prop_07)  ' @0xa088
                End If
                Call seg5_Proc4(var_seg8_00b0)  ' @0xa0c2
            Case Else
                If ((seg5_Proc4(var_seg8_00b0) = 3)) Then GoTo @0xa0dc Else GoTo @0xa1c6
                Call seg5_Proc0(var_seg8_0056)  ' @0xa0de
                If ((((var_seg8_005a(global_0056).prop_05 + var_seg8_005a(global_0056).prop_07) + var_seg8_0322) < (var_seg8_009c.prop_05 + var_seg8_009c.prop_07))) Then  ' @0xa0ea
                    local_0368 = (var_seg8_005a(global_0056).prop_05 / var_seg8_0322)  ' @0xa130
                    var_seg8_005a(global_0056).prop_05 = (var_seg8_0322 * (local_0368 + 1))  ' @0xa150
                Else
                    var_seg8_005a(global_0056).prop_05 = ((var_seg8_009c.prop_05 + var_seg8_009c.prop_07) - var_seg8_00ec(global_00b0).prop_07)  ' @0xa17c
                End If
                Call seg5_Proc1(var_seg8_0056)  ' @0xa1b6
                GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xa1c2
            End Select
        End Select
    End Select
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub PDesign_Proc65()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    If (global_0034) = False Then GoTo @0xa1e8  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xa1da
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xa1e4¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        Call seg5_Proc10(var_seg8_0054)  ' @0xa1f4
        If (((var_seg8_004e(global_0054).prop_06 - var_seg8_0322) > var_seg8_009c.prop_06)) Then  ' @0xa200
            local_036a = (var_seg8_004e(global_0054).prop_06 / var_seg8_0322)  ' @0xa228
            var_seg8_004e(global_0054).prop_06 = (var_seg8_0322 * (local_036a - 1))  ' @0xa248
        Else
            var_seg8_004e(global_0054).prop_06 = var_seg8_009c.prop_06  ' @0xa274
        End If
        Call seg5_Proc11(var_seg8_0054)  ' @0xa292
    Case Else
        Select Case seg5_Proc11(var_seg8_0054)
        Case 1
            Call seg5_Proc12(var_seg8_0092)  ' @0xa2ae
            If (((var_seg8_0096(global_0092).prop_06 - var_seg8_0322) > var_seg8_009c.prop_06)) Then  ' @0xa2ba
                local_036a = (var_seg8_0096(global_0092).prop_06 / var_seg8_0322)  ' @0xa2e2
                var_seg8_0096(global_0092).prop_06 = (var_seg8_0322 * (local_036a - 1))  ' @0xa302
            Else
                var_seg8_0096(global_0092).prop_06 = var_seg8_009c.prop_06  ' @0xa32e
            End If
            Call seg5_Proc13(var_seg8_0092)  ' @0xa34c
        Case Else
            Select Case seg5_Proc13(var_seg8_0092)
            Case 2
                Call seg5_Proc3(var_seg8_00b0)  ' @0xa368
                If (((var_seg8_00ec(global_00b0).prop_06 - var_seg8_0322) > var_seg8_009c.prop_06)) Then  ' @0xa374
                    local_036a = (var_seg8_00ec(global_00b0).prop_06 / var_seg8_0322)  ' @0xa39c
                    var_seg8_00ec(global_00b0).prop_06 = (var_seg8_0322 * (local_036a - 1))  ' @0xa3bc
                Else
                    var_seg8_00ec(global_00b0).prop_06 = var_seg8_009c.prop_06  ' @0xa3e8
                End If
                Call seg5_Proc4(var_seg8_00b0)  ' @0xa406
            Case Else
                If ((seg5_Proc4(var_seg8_00b0) = 3)) Then GoTo @0xa420 Else GoTo @0xa4d0
                Call seg5_Proc0(var_seg8_0056)  ' @0xa422
                If (((var_seg8_005a(global_0056).prop_06 - var_seg8_0322) > var_seg8_009c.prop_06)) Then  ' @0xa42e
                    local_036a = (var_seg8_005a(global_0056).prop_06 / var_seg8_0322)  ' @0xa456
                    var_seg8_005a(global_0056).prop_06 = (var_seg8_0322 * (local_036a - 1))  ' @0xa476
                Else
                    var_seg8_005a(global_0056).prop_06 = var_seg8_009c.prop_06  ' @0xa4a2
                End If
                Call seg5_Proc1(var_seg8_0056)  ' @0xa4c0
                GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xa4cc
            End Select
        End Select
    End Select
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Option1_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]OptionButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0032) Then  ' @0xa4e4
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    Else
        global_016a = 0  ' @0xa4f2
        global_0052 = 1  ' @0xa4fa
        Call seg5_Proc14()  ' @0xa502
        If (var_seg8_0060.prop_08) Then  ' @0xa50a
        End If
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Option2_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]OptionButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0032) Then  ' @0xa53c
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    Else
        global_016a = 1  ' @0xa54a
        global_0052 = 1  ' @0xa552
        Call seg5_Proc14()  ' @0xa55a
        If (var_seg8_0060.prop_08) Then  ' @0xa562
        End If
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Option3_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]OptionButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0032) Then  ' @0xa594
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    Else
        global_016a = 2  ' @0xa5a2
        global_0052 = 1  ' @0xa5aa
        Call seg5_Proc14()  ' @0xa5b2
        If (var_seg8_0060.prop_08) Then  ' @0xa5ba
        End If
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub PicAngles_DragDrop(ByVal Index As Integer, Source As Object, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]VBX:Rotext¡]±À©w¡^¡Aindex 2¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_0370 = (0)  ' @0xa5ec
    local_0370 = ((var_seg8_005a(local_036c).prop_06 + local_0374) - var_seg8_0376)  ' @0xa5fa
    local_0370 = ((var_seg8_005a(local_036c).prop_05 + local_0372) - var_seg8_0378)  ' @0xa626
    Call PDesign_Proc104(local_0370)  ' @0xa652
    local_0370 = (-1)  ' @0xa664
    var_seg8_009c.prop_1a = 5  ' @0xa674
    If (global_0034) = False Then GoTo @0xa690  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xa682
    GoTo Label_a70c  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xa68c¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        Call seg5_Proc11(var_seg8_0054)  ' @0xa69c
    Case Else
        Select Case seg5_Proc11(var_seg8_0054)
        Case 1
            Call seg5_Proc13(var_seg8_0092)  ' @0xa6b8
        Case Else
            Select Case seg5_Proc13(var_seg8_0092)
            Case 2
                Call seg5_Proc4(var_seg8_00b0)  ' @0xa6d4
            Case Else
                If ((seg5_Proc4(var_seg8_00b0) = 3)) Then GoTo @0xa6ee Else GoTo @0xa700
                Call seg5_Proc1(var_seg8_0056)  ' @0xa6f0
                GoTo Label_a70c  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xa6fc
            End Select
        End Select
    End Select
    Label_a70c:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_003e.prop_08 = (0)  ' @0xa70c
    If (var_seg8_0060.prop_08) = False Then GoTo @0xa764  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xa71a
End Sub

Sub PicAngles_DragOver(ByVal Index As Integer, Source As Object, ByVal X As Single, ByVal Y As Single, ByVal State As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]VBX:Rotext¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg8_030e.prop_05 = ((var_seg8_005a(local_037a).prop_06 + (local_0382 - var_seg8_0376)) + local_037e.prop_0a)  ' @0xa78a
    var_seg8_0314.prop_04 = ((var_seg8_005a(local_037a).prop_05 + (local_0380 - var_seg8_0378)) + 30)  ' @0xa7be
End Sub

Sub PicAngles_MouseDown(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]VBX:Rotext¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((global_0074 <> 21953)) Then  ' @0xa7f8
    End If
    If (global_0040) Then  ' @0xa80e
        global_0034 = 0  ' @0xa818
        global_0052 = 1  ' @0xa820
        var_seg8_0378 = local_038c  ' @0xa828
        var_seg8_0376 = local_038e  ' @0xa832
        var_seg8_0390 = var_seg8_005a(local_0386).prop_06  ' @0xa83c
        var_seg8_0392 = var_seg8_005a(local_0386).prop_05  ' @0xa854
        var_seg8_004e(61).method_20()  ' @0xa86c
        var_seg8_004e(61).prop_09 = (0)  ' @0xa896
    Else
        Call PDesign_Proc90()  ' @0xa8b6
        global_0034 = 3  ' @0xa8be
        global_0052 = 1  ' @0xa8c6
        var_seg8_0060.prop_08 = (-1)  ' @0xa8ce
        var_seg8_0378 = local_038c  ' @0xa8de
        var_seg8_0376 = local_038e  ' @0xa8e8
        global_0056 = local_0386  ' @0xa8f2
        Call PDesign_Proc101()  ' @0xa8fc
        var_seg8_009c.prop_1a = 1  ' @0xa904
        var_seg8_005a(global_0056).method_20()  ' @0xa912
        var_seg8_0030 = 1  ' @0xa93c
        var_seg8_0060.prop_0b = var_seg8_007a(local_0386)  ' @0xa944
        var_seg8_0030 = 0  ' @0xa95a
    End If
End Sub

Sub PicBoxes_DragDrop(ByVal Index As Integer, Source As Object, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Label¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_0398 = (0)  ' @0xa96a
    local_0398 = ((var_seg8_00ec(local_0394).prop_06 + local_039c) - var_seg8_0376)  ' @0xa978
    local_0398 = ((var_seg8_00ec(local_0394).prop_05 + local_039a) - var_seg8_0378)  ' @0xa9a4
    Call PDesign_Proc104(local_0398)  ' @0xa9d0
    local_0398 = (-1)  ' @0xa9e2
    var_seg8_009c.prop_1a = 5  ' @0xa9f2
    If (global_0034) = False Then GoTo @0xaa0e  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xaa00
    GoTo Label_aa8a  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xaa0a¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        Call seg5_Proc11(var_seg8_0054)  ' @0xaa1a
    Case Else
        Select Case seg5_Proc11(var_seg8_0054)
        Case 1
            Call seg5_Proc13(var_seg8_0092)  ' @0xaa36
        Case Else
            Select Case seg5_Proc13(var_seg8_0092)
            Case 2
                Call seg5_Proc4(var_seg8_00b0)  ' @0xaa52
            Case Else
                If ((seg5_Proc4(var_seg8_00b0) = 3)) Then GoTo @0xaa6c Else GoTo @0xaa7e
                Call seg5_Proc1(var_seg8_0056)  ' @0xaa6e
                GoTo Label_aa8a  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xaa7a
            End Select
        End Select
    End Select
    Label_aa8a:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_003e.prop_08 = (0)  ' @0xaa8a
    If (var_seg8_0060.prop_08) = False Then GoTo @0xaae2  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xaa98
End Sub

Sub PicBoxes_DragOver(ByVal Index As Integer, Source As Object, ByVal X As Single, ByVal Y As Single, ByVal State As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Label¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg8_030e.prop_05 = ((var_seg8_00ec(local_039e).prop_06 + (local_03a6 - var_seg8_0376)) + local_03a2.prop_0a)  ' @0xab08
    var_seg8_0314.prop_04 = ((var_seg8_00ec(local_039e).prop_05 + (local_03a4 - var_seg8_0378)) + 30)  ' @0xab3c
End Sub

Sub PicBoxes_MouseDown(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Label¡]±À©w¡^¡Aindex 8¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((global_0074 <> 21953)) Then  ' @0xab76
    End If
    Call PDesign_Proc90()  ' @0xab8c
    global_0034 = 2  ' @0xab94
    global_0052 = 1  ' @0xab9c
    var_seg8_0060.prop_08 = (0)  ' @0xaba4
    var_seg8_0378 = local_03b0  ' @0xabb2
    var_seg8_0376 = local_03b2  ' @0xabbc
    global_00b0 = local_03aa  ' @0xabc6
    var_seg8_009c.prop_1a = 1  ' @0xabd0
    Call PDesign_Proc99(0)  ' @0xabde
    var_seg8_00ec(global_00b0).method_20()  ' @0xabec
    var_seg8_0124.method_19()  ' @0xac16
End Sub

Sub PicHolder_DragOver(Source As Object, ByVal X As Single, ByVal Y As Single, ByVal State As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If (global_02b4) Then  ' @0xac3c
        local_03b6.method_20(2)  ' @0xac46
        Call PDesign_Proc91()  ' @0xac66
    End If
End Sub

Sub PicLabel_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 1¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (var_seg8_0060.prop_08) Then  ' @0xac7a
    End If
End Sub

Sub PicLabel_DragDrop(Source As Object, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    On Error GoTo @0xfffe  ' @0xacac
    var_seg8_009c.prop_1c = (0)  ' @0xacb2
    var_seg8_009c.prop_20 = 13  ' @0xacc0
    If (global_02b4) Then  ' @0xacd0
        Call PDesign_Proc91()  ' @0xacda
        var_seg8_034c.field_1756 = 0  ' @0xace2
        var_seg8_034c.field_174e = 0  ' @0xacee
        var_seg8_034c.field_175e = (global_003e.prop_02 / global_003e.prop_09)  ' @0xacfa
        var_seg8_034c.field_1766 = (global_003e.prop_03 / global_003e.prop_0a)  ' @0xad18
        Call ClipCursor(var_seg8_034c)  ' @0xad36
    ElseIf (global_0040) Then  ' @0xad50
        global_003e.prop_08 = 11  ' @0xad5a
        local_03c0 = (0)  ' @0xad6a
        Call PDesign_Proc44()  ' @0xad78
        local_03c0 = (-1)  ' @0xad80
        If (((local_03c4 - var_seg8_0376) >= 0#)) Then  ' @0xad90
            local_03c0 = (local_03c4 - var_seg8_0376)  ' @0xada8
        Else
            local_03c0 = (0)  ' @0xadc4
        End If
        If (((local_03c2 - var_seg8_0378) >= 0#)) Then  ' @0xadd6
            local_03c0 = (local_03c2 - var_seg8_0378)  ' @0xadee
        Else
            local_03c0 = (0)  ' @0xae0a
        End If
        For local_03c6 = 1 To global_0044  ' @0xae1c
            var_seg8_004e(var_seg8_0046(local_03c6)).prop_06 = (var_seg8_004e(var_seg8_0046(local_03c6)).prop_06 + (local_03c0.prop_08 - var_seg8_0390))  ' @0xae2e
            var_seg8_004e(var_seg8_0046(local_03c6)).prop_05 = (var_seg8_004e(var_seg8_0046(local_03c6)).prop_05 + (local_03c0.prop_09 - var_seg8_0392))  ' @0xae70
        Next local_03c6  ' @0xaeb2
        For local_03c6 = 1 To global_01c6  ' @0xaebe
            var_seg8_00ec(var_seg8_03c8(local_03c6)).prop_06 = (var_seg8_00ec(var_seg8_03c8(local_03c6)).prop_06 + (local_03c0.prop_08 - var_seg8_0390))  ' @0xaed0
            var_seg8_00ec(var_seg8_03c8(local_03c6)).prop_05 = (var_seg8_00ec(var_seg8_03c8(local_03c6)).prop_05 + (local_03c0.prop_09 - var_seg8_0392))  ' @0xaf12
        Next local_03c6  ' @0xaf54
        Call seg5_Proc18()  ' @0xaf60
        local_03c0 = (-1)  ' @0xaf68
        global_003e.prop_08 = (0)  ' @0xaf78
    Else
        global_003e.prop_08 = 11  ' @0xaf90
        If ((global_0034 = 0)) = False Then GoTo @0xb0b2  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xafa0
        var_seg8_004e(global_0054).prop_0a = (0)  ' @0xafae
        If (((local_03c4 - var_seg8_0376) >= 0#)) Then  ' @0xafc4
            var_seg8_004e(global_0054).prop_06 = (local_03c4 - var_seg8_0376)  ' @0xafdc
        Else
            var_seg8_004e(global_0054).prop_06 = (0)  ' @0xb000
        End If
        If (((local_03c2 - var_seg8_0378) >= 0#)) Then  ' @0xb01a
            var_seg8_004e(global_0054).prop_05 = (local_03c2 - var_seg8_0378)  ' @0xb032
        Else
            var_seg8_004e(global_0054).prop_05 = (0)  ' @0xb056
        End If
        Call PDesign_Proc104(local_03c0)  ' @0xb070
        var_seg8_004e(global_0054).prop_0a = (-1)  ' @0xb082
        Call PDesign_Proc101()  ' @0xb09a
        Call seg5_Proc11(var_seg8_0054)  ' @0xb0a2
        GoTo Label_b488  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xb0ae
        If ((global_0034 = 1)) = False Then GoTo @0xb1dc  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg8_0096(global_0092).prop_0a = (0)  ' @0xb0c0
        If (((local_03c4 - var_seg8_0376) >= 0#)) Then  ' @0xb0d6
            var_seg8_0096(global_0092).prop_06 = (local_03c4 - var_seg8_0376)  ' @0xb0ee
        Else
            var_seg8_0096(global_0092).prop_06 = (0)  ' @0xb112
        End If
        If (((local_03c2 - var_seg8_0378) >= 0#)) Then  ' @0xb12c
            var_seg8_0096(global_0092).prop_05 = (local_03c2 - var_seg8_0378)  ' @0xb144
        Else
            var_seg8_0096(global_0092).prop_05 = (0)  ' @0xb168
        End If
        Call PDesign_Proc104(local_03c0)  ' @0xb182
        var_seg8_0096(global_0092).prop_0a = (-1)  ' @0xb194
        Call seg5_Proc13(var_seg8_0092)  ' @0xb1ac
        Call PDesign_Proc37()  ' @0xb1b8
        Call PDesign_Proc40()  ' @0xb1c0
        Call PDesign_Proc42()  ' @0xb1c8
        Call PDesign_Proc38()  ' @0xb1d0
        GoTo Label_b488  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xb1d8
        If ((global_0034 = 2)) = False Then GoTo @0xb2e6  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg8_00ec(global_00b0).prop_0a = (0)  ' @0xb1ea
        If (((local_03c4 - var_seg8_0376) >= 0#)) Then  ' @0xb200
            var_seg8_00ec(global_00b0).prop_06 = (local_03c4 - var_seg8_0376)  ' @0xb218
        Else
            var_seg8_00ec(global_00b0).prop_06 = (0)  ' @0xb23c
        End If
        If (((local_03c2 - var_seg8_0378) >= 0#)) Then  ' @0xb256
            var_seg8_00ec(global_00b0).prop_05 = (local_03c2 - var_seg8_0378)  ' @0xb26e
        Else
            var_seg8_00ec(global_00b0).prop_05 = (0)  ' @0xb292
        End If
        Call PDesign_Proc104(local_03c0)  ' @0xb2ac
        var_seg8_00ec(global_00b0).prop_0a = (-1)  ' @0xb2be
        Call seg5_Proc4(var_seg8_00b0)  ' @0xb2d6
        GoTo Label_b488  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xb2e2
        If ((global_0034 = 3)) = False Then GoTo Label_b488  ' «O¯d¼ÐÅÒ¡Gunreachable_part
        var_seg8_004e(61).prop_0a = (0)  ' @0xb2f4
        var_seg8_005a(global_0056).prop_0a = (0)  ' @0xb30a
        If (((local_03c4 - var_seg8_0376) >= ((0) - (var_seg8_005a(global_0056).prop_08 / 2)))) Then  ' @0xb320
            var_seg8_005a(global_0056).prop_06 = (local_03c4 - var_seg8_0376)  ' @0xb354
        Else
            var_seg8_005a(global_0056).prop_06 = ((0) - (var_seg8_005a(global_0056).prop_08 / 2))  ' @0xb378
        End If
        If (((local_03c2 - var_seg8_0378) >= ((0) - (var_seg8_005a(global_0056).prop_07 / 2)))) Then  ' @0xb3ac
            var_seg8_005a(global_0056).prop_05 = (local_03c2 - var_seg8_0378)  ' @0xb3e0
        Else
            var_seg8_005a(global_0056).prop_05 = ((0) - (var_seg8_005a(global_0056).prop_05 / 2))  ' @0xb404
        End If
        Call PDesign_Proc104(local_03c0)  ' @0xb438
        var_seg8_005a(global_0056).prop_0a = (-1)  ' @0xb44a
        var_seg8_009c.prop_1a = 5  ' @0xb462
        Call PDesign_Proc101()  ' @0xb470
        Call seg5_Proc1(var_seg8_0056)  ' @0xb478
        Label_b488:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        var_seg8_009c.prop_1a = 5  ' @0xb488
        global_003e.prop_08 = (0)  ' @0xb496
        If (var_seg8_0060.prop_08) = False Then GoTo @0xb4ee  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xb4a4
    End If
End Sub

Sub PicLabel_DragOver(Source As Object, ByVal X As Single, ByVal Y As Single, ByVal State As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg8_030e.prop_05 = ((local_03d4 - var_seg8_0376) + local_03d0.prop_0a)  ' @0xb514
    var_seg8_0314.prop_04 = ((local_03d2 - var_seg8_0378) + 30)  ' @0xb536
    If ((global_02b4 And ((var_seg8_03d8 <> local_03d2) Or (var_seg8_03da <> local_03d4)))) Then  ' @0xb556
        If (global_0034) = False Then GoTo @0xb588  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xb57a
        GoTo Label_b5d4  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xb584¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
        Select Case global_0034
        Case 1
            Call PDesign_Proc100(var_seg8_03d2, var_seg8_03d4)  ' @0xb594
        Case Else
            If ((PDesign_Proc100(var_seg8_03d2, var_seg8_03d4) = 2)) Then GoTo @0xb5b2 Else GoTo @0xb5c8
            Call PDesign_Proc98(var_seg8_03d2, var_seg8_03d4)  ' @0xb5b4
            GoTo Label_b5d4  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xb5c4
        End Select
        Label_b5d4:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        var_seg8_03d8 = local_03d2  ' @0xb5d4
        var_seg8_03da = local_03d4  ' @0xb5de
    End If
End Sub

Sub PicLabel_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 13¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((global_0120 Or global_0040)) Then  ' @0xb5f4
        var_seg8_004e(61).prop_0a = (0)  ' @0xb604
        Call PDesign_Proc37()  ' @0xb61a
        Call PDesign_Proc40()  ' @0xb622
        Call PDesign_Proc42()  ' @0xb62a
        Call PDesign_Proc38()  ' @0xb632
        Call PDesign_Proc41()  ' @0xb63a
        Call PDesign_Proc33()  ' @0xb642
        var_seg8_0108.prop_06 = (-1)  ' @0xb64a
        var_seg8_010e.prop_06 = (-1)  ' @0xb65a
        If ((global_0044 > 0)) Then  ' @0xb66a
            global_0054 = var_seg8_0046(1)
        End If
        Call PDesign_Proc101()  ' @0xb684
        Call seg5_Proc11(var_seg8_0054)  ' @0xb68c
        var_seg8_0060.prop_08 = (-1)  ' @0xb698
        var_seg8_0060.prop_0b = var_seg8_00aa(global_0054)  ' @0xb6a8
        var_seg8_0060.method_19()  ' @0xb6be
        var_seg8_009c.prop_1a = 5  ' @0xb6dc
        var_seg8_009c.prop_21 = (-1)  ' @0xb6ea
        var_seg8_009c.method_4()  ' @0xb6fa
        global_0040 = 0  ' @0xb718
    Else
        var_seg8_02f0.prop_07 = (0)  ' @0xb72a
        var_seg8_02ea.prop_0a = (0)  ' @0xb738
        Call seg5_Proc10(var_seg8_0054)  ' @0xb746
        For local_03e4 = 1 To global_0080  ' @0xb752
            var_seg8_0096(local_03e4).prop_09 = (-1)  ' @0xb764
        Next local_03e4  ' @0xb77c
        var_seg8_0392 = local_03e0  ' @0xb788
        var_seg8_0390 = local_03e2  ' @0xb792
        global_0120 = 1  ' @0xb79c
        var_seg8_009c.prop_1c = (0)  ' @0xb7a4
        var_seg8_009c.prop_20 = 6  ' @0xb7b2
        var_seg8_0060.prop_08 = (0)  ' @0xb7c0
        var_seg8_009c.prop_21 = (0)  ' @0xb7ce
    End If
End Sub

Sub PicLabel_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 14¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If (global_0120) Then  ' @0xb7e6
        If ((global_0120 = 2)) Then  ' @0xb7f0
            var_seg8_009c.Line (var_seg8_0392, var_seg8_0390), (var_seg8_03d8, var_seg8_03da), 4 B
        End If
        global_0120 = 2  ' @0xb822
        var_seg8_03d8 = local_03ea  ' @0xb82a
        var_seg8_03da = local_03ec  ' @0xb834
        var_seg8_009c.Line (var_seg8_0392, var_seg8_0390), (local_03ea, local_03ec), 4 B  ' @0xb83e
    Else
        var_seg8_030e.prop_05 = (-40)  ' @0xb86a
        var_seg8_0314.prop_04 = (-40)  ' @0xb87c
    End If
End Sub

Sub PicLabel_MouseUp(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 15¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((global_0120 = 2)) = False Then GoTo @0xbf92  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xb89a
    global_0120 = 0  ' @0xb8a8
    var_seg8_03f6 = var_seg8_0392  ' @0xb8b0
    var_seg8_03f8 = var_seg8_0390  ' @0xb8ba
    var_seg8_03fa = var_seg8_03d8  ' @0xb8c4
    var_seg8_03fc = var_seg8_03da  ' @0xb8ce
    var_seg8_009c.Line (var_seg8_0392, var_seg8_0390), (var_seg8_03d8, var_seg8_03da), 4 B  ' @0xb8d8
    var_seg8_009c.prop_1c = (0)  ' @0xb8fe
    var_seg8_009c.prop_20 = 13  ' @0xb90c
    var_seg8_009c.prop_21 = (-1)  ' @0xb91c
    var_seg8_004e(61).prop_00 = ""  ' @0xb92c
    var_seg8_03c8(current_flag, 60)  ' partial @0xb94a¡Fbare_array_fragment¡A­° partial¡]²Ä¤Q¤T½ü E¡^¡Fbare ´Ý¯d¥¼¥X²{¦b¤U¥y´è¬V¡A­° partial¡]²Ä¤Q¤G½ü E¡^
    var_seg8_0046(current_flag, 60)  ' partial @0xb95a¡Fbare_array_fragment¡A­° partial¡]²Ä¤Q¤T½ü E¡^¡Fbare ´Ý¯d¥¼¥X²{¦b¤U¥y´è¬V¡A­° partial¡]²Ä¤Q¤G½ü E¡^
    global_0044 = 0  ' @0xb96a
    global_01c6 = 0  ' @0xb972
    For local_03fe = 1 To global_00a6  ' @0xb97a
        local_0400 = 0  ' @0xb98c
        If (((var_seg8_004e(local_03fe).prop_06 > var_seg8_0390) And (var_seg8_004e(local_03fe).prop_06 < var_seg8_03da))) Then  ' @0xb994
            If (((var_seg8_004e(local_03fe).prop_05 > var_seg8_0392) And (var_seg8_004e(local_03fe).prop_05 < var_seg8_03d8))) Then  ' @0xb9ce
                local_0400 = 1  ' @0xba06
            End If
            If ((((var_seg8_004e(local_03fe).prop_05 + var_seg8_004e(local_03fe).prop_07) > var_seg8_0392) And ((var_seg8_004e(local_03fe).prop_05 + var_seg8_004e(local_03fe).prop_07) < var_seg8_03d8))) Then  ' @0xba12
                local_0400 = 1  ' @0xba72
            End If
        End If
        If ((((var_seg8_004e(local_03fe).prop_06 + var_seg8_004e(local_03fe).prop_08) > var_seg8_0390) And ((var_seg8_004e(local_03fe).prop_06 + var_seg8_004e(local_03fe).prop_08) < var_seg8_03da))) Then  ' @0xba82
            If ((((var_seg8_004e(local_03fe).prop_05 + var_seg8_004e(local_03fe).prop_07) > var_seg8_0392) And ((var_seg8_004e(local_03fe).prop_05 + var_seg8_004e(local_03fe).prop_07) < var_seg8_03d8))) Then  ' @0xbae2
                local_0400 = 1  ' @0xbb42
            End If
            If (((var_seg8_004e(local_03fe).prop_05 > var_seg8_0392) And (var_seg8_004e(local_03fe).prop_05 < var_seg8_03d8))) Then  ' @0xbb4e
                local_0400 = 1  ' @0xbb8a
            End If
        End If
        If ((local_0400 = 1)) Then  ' @0xbb9a
            global_0044 = (global_0044 + 1)  ' @0xbba8
            var_seg8_0046(global_0044) = local_03fe  ' @0xbbb6
        End If
    Next local_03fe  ' @0xbbca
    For local_03fe = 1 To global_011e  ' @0xbbd6
        local_0400 = 0  ' @0xbbe8
        If (((var_seg8_00ec(local_03fe).prop_06 > var_seg8_0390) And (var_seg8_00ec(local_03fe).prop_06 < var_seg8_03da))) Then  ' @0xbbf0
            If (((var_seg8_00ec(local_03fe).prop_05 > var_seg8_0392) And (var_seg8_00ec(local_03fe).prop_05 < var_seg8_03d8))) Then  ' @0xbc28
                local_0400 = 1  ' @0xbc60
            End If
            If ((((var_seg8_00ec(local_03fe).prop_05 + var_seg8_00ec(local_03fe).prop_07) > var_seg8_0392) And ((var_seg8_00ec(local_03fe).prop_05 + var_seg8_00ec(local_03fe).prop_07) < var_seg8_03d8))) Then  ' @0xbc6c
                local_0400 = 1  ' @0xbccc
            End If
        End If
        If ((((var_seg8_00ec(local_03fe).prop_06 + var_seg8_00ec(local_03fe).prop_08) > var_seg8_0390) And ((var_seg8_00ec(local_03fe).prop_06 + var_seg8_00ec(local_03fe).prop_08) < var_seg8_03da))) Then  ' @0xbcdc
            If ((((var_seg8_00ec(local_03fe).prop_05 + var_seg8_00ec(local_03fe).prop_07) > var_seg8_0392) And ((var_seg8_00ec(local_03fe).prop_05 + var_seg8_00ec(local_03fe).prop_07) < var_seg8_03d8))) Then  ' @0xbd3c
                local_0400 = 1  ' @0xbd9c
            End If
            If (((var_seg8_00ec(local_03fe).prop_05 > var_seg8_0392) And (var_seg8_00ec(local_03fe).prop_05 < var_seg8_03d8))) Then  ' @0xbda8
                local_0400 = 1  ' @0xbde0
            End If
        End If
        If ((local_0400 = 1)) Then  ' @0xbdf0
            global_01c6 = (global_01c6 + 1)  ' @0xbdfe
            var_seg8_03c8(global_01c6) = local_03fe  ' @0xbe0c
        End If
    Next local_03fe  ' @0xbe20
    If (((var_seg8_03da > var_seg8_0390) And (var_seg8_03d8 > var_seg8_0392))) Then  ' @0xbe2c
        Call PDesign_Proc35(1)  ' @0xbe48
        If ((global_0044 > 0)) Then  ' @0xbe56
            global_0054 = var_seg8_0046(1)  ' @0xbe64
            Call PDesign_Proc101()  ' @0xbe72
        End If
        var_seg8_0108.prop_06 = (0)  ' @0xbe7e
        var_seg8_010e.prop_06 = (0)  ' @0xbe8c
        Call PDesign_Proc31()  ' @0xbe9a
        Call PDesign_Proc34()  ' @0xbea2
        Call PDesign_Proc36()  ' @0xbeaa
        Call PDesign_Proc32()  ' @0xbeb2
        Call PDesign_Proc39()  ' @0xbeba
        var_seg8_004e(61).prop_13 = 1  ' @0xbec2
        var_seg8_004e(61).prop_06 = var_seg8_0390  ' @0xbed8
        var_seg8_004e(61).prop_05 = var_seg8_0392  ' @0xbef0
        var_seg8_004e(61).prop_07 = ((var_seg8_03d8 - var_seg8_0392) + 0.01#)  ' @0xbf08
        var_seg8_004e(61).prop_08 = ((var_seg8_03da - var_seg8_0390) + 0.01#)  ' @0xbf32
        var_seg8_004e(61).prop_0a = (-1)  ' @0xbf5c
        var_seg8_009c.prop_1a = 1  ' @0xbf74
        global_0040 = 1  ' @0xbf82
    End If
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xbf8e
    If ((global_0120 = 1)) = False Then GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    global_003e.prop_08 = 11  ' @0xbfa0
    global_0120 = 0  ' @0xbfb0
    global_0044 = 0  ' @0xbfb8
    global_01c6 = 0  ' @0xbfc0
    var_seg8_004e(61).prop_0a = (0)  ' @0xbfc8
    Call PDesign_Proc41()  ' @0xbfde
    Call PDesign_Proc33()  ' @0xbfe6
    var_seg8_0108.prop_06 = (-1)  ' @0xbfee
    var_seg8_010e.prop_06 = (-1)  ' @0xbffe
    var_seg8_009c.prop_1a = 5  ' @0xc00e
    var_seg8_009c.prop_21 = (-1)  ' @0xc01c
    var_seg8_0060.prop_08 = (-1)  ' @0xc02c
    Call PDesign_Proc101()  ' @0xc03c
    Call seg5_Proc11(var_seg8_0054)  ' @0xc044
    var_seg8_0060.method_19()  ' @0xc050
    global_003e.prop_08 = (0)  ' @0xc06e
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub PicLines_DragDrop(ByVal Index As Integer, Source As Object, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Label¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_0406 = (0)  ' @0xc088
    local_0406 = ((var_seg8_004e(local_0402).prop_06 + local_040a) - var_seg8_0376)  ' @0xc096
    local_0406 = ((var_seg8_004e(local_0402).prop_05 + local_0408) - var_seg8_0378)  ' @0xc0c2
    Call PDesign_Proc104(local_0406)  ' @0xc0ee
    local_0406 = (-1)  ' @0xc100
    var_seg8_009c.prop_1a = 5  ' @0xc110
    If (global_0034) = False Then GoTo @0xc12c  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xc11e
    GoTo Label_c1a8  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xc128¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        Call seg5_Proc11(var_seg8_0054)  ' @0xc138
    Case Else
        Select Case seg5_Proc11(var_seg8_0054)
        Case 1
            Call seg5_Proc13(var_seg8_0092)  ' @0xc154
        Case Else
            Select Case seg5_Proc13(var_seg8_0092)
            Case 2
                Call seg5_Proc4(var_seg8_00b0)  ' @0xc170
            Case Else
                If ((seg5_Proc4(var_seg8_00b0) = 3)) Then GoTo @0xc18a Else GoTo @0xc19c
                Call seg5_Proc1(var_seg8_0056)  ' @0xc18c
                GoTo Label_c1a8  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xc198
            End Select
        End Select
    End Select
    Label_c1a8:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_003e.prop_08 = (0)  ' @0xc1a8
    If (var_seg8_0060.prop_08) = False Then GoTo @0xc200  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xc1b6
End Sub

Sub PicLines_DragOver(ByVal Index As Integer, Source As Object, ByVal X As Single, ByVal Y As Single, ByVal State As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Label¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg8_030e.prop_05 = ((var_seg8_004e(local_040c).prop_06 + (local_0414 - var_seg8_0376)) + local_0410.prop_0a)  ' @0xc226
    var_seg8_0314.prop_04 = ((var_seg8_004e(local_040c).prop_05 + (local_0412 - var_seg8_0378)) + 30)  ' @0xc25a
End Sub

Sub PicLines_MouseDown(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Label¡]±À©w¡^¡Aindex 8¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((global_0074 <> 21953)) Then  ' @0xc294
    End If
    If (global_0040) Then  ' @0xc2aa
        global_0034 = 0  ' @0xc2b4
        global_0052 = 1  ' @0xc2bc
        var_seg8_0378 = local_041e  ' @0xc2c4
        var_seg8_0376 = local_0420  ' @0xc2ce
        var_seg8_0390 = var_seg8_004e(local_0418).prop_06  ' @0xc2d8
        var_seg8_0392 = var_seg8_004e(local_0418).prop_05  ' @0xc2f0
        var_seg8_004e(61).method_20()  ' @0xc308
        var_seg8_004e(61).prop_09 = (0)  ' @0xc332
    Else
        Call PDesign_Proc90()  ' @0xc352
        global_0034 = 0  ' @0xc35a
        global_0052 = 1  ' @0xc362
        var_seg8_0060.prop_08 = (-1)  ' @0xc36a
        var_seg8_0378 = local_041e  ' @0xc37a
        var_seg8_0376 = local_0420  ' @0xc384
        global_0054 = local_0418  ' @0xc38e
        Call PDesign_Proc101()  ' @0xc398
        var_seg8_009c.prop_1a = 1  ' @0xc3a0
        Call PDesign_Proc99(0)  ' @0xc3ae
        var_seg8_004e(global_0054).method_20()  ' @0xc3bc
        var_seg8_0030 = 1  ' @0xc3e6
        var_seg8_0060.prop_0b = var_seg8_00aa(local_0418)  ' @0xc3ee
        var_seg8_0030 = 0  ' @0xc404
    End If
End Sub

Sub PicPicture_DragDrop(ByVal Index As Integer, Source As Object, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_0426 = (0)  ' @0xc414
    local_0426 = ((var_seg8_0096(local_0422).prop_06 + local_042a) - var_seg8_0376)  ' @0xc422
    local_0426 = ((var_seg8_0096(local_0422).prop_05 + local_0428) - var_seg8_0378)  ' @0xc44e
    Call PDesign_Proc104(local_0426)  ' @0xc47a
    local_0426 = (-1)  ' @0xc48c
    var_seg8_009c.prop_1a = 5  ' @0xc49c
    If (global_0034) = False Then GoTo @0xc4b8  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xc4aa
    GoTo Label_c534  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xc4b4¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0034
    Case 0
        Call seg5_Proc11(var_seg8_0054)  ' @0xc4c4
    Case Else
        Select Case seg5_Proc11(var_seg8_0054)
        Case 1
            Call seg5_Proc13(var_seg8_0092)  ' @0xc4e0
        Case Else
            Select Case seg5_Proc13(var_seg8_0092)
            Case 2
                Call seg5_Proc4(var_seg8_00b0)  ' @0xc4fc
            Case Else
                If ((seg5_Proc4(var_seg8_00b0) = 3)) Then GoTo @0xc516 Else GoTo @0xc528
                Call seg5_Proc1(var_seg8_0056)  ' @0xc518
                GoTo Label_c534  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xc524
            End Select
        End Select
    End Select
    Label_c534:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_003e.prop_08 = (0)  ' @0xc534
    If (var_seg8_0060.prop_08) = False Then GoTo @0xc58c  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xc542
End Sub

Sub PicPicture_DragOver(ByVal Index As Integer, Source As Object, ByVal X As Single, ByVal Y As Single, ByVal State As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg8_030e.prop_05 = ((var_seg8_0096(local_042c).prop_06 + (local_0434 - var_seg8_0376)) + local_0430.prop_0a)  ' @0xc5b2
    var_seg8_0314.prop_04 = ((var_seg8_0096(local_042c).prop_05 + (local_0432 - var_seg8_0378)) + 30)  ' @0xc5e6
End Sub

Sub PicPicture_MouseDown(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 13¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((global_0074 <> 21953)) Then  ' @0xc620
    End If
    Call PDesign_Proc90()  ' @0xc636
    global_0034 = 1  ' @0xc63e
    global_0052 = 1  ' @0xc646
    var_seg8_0060.prop_08 = (0)  ' @0xc64e
    var_seg8_0378 = local_043e  ' @0xc65c
    var_seg8_0376 = local_0440  ' @0xc666
    global_0092 = local_0438  ' @0xc670
    var_seg8_009c.prop_1a = 1  ' @0xc67a
    var_seg8_0096(global_0092).method_20()  ' @0xc688
    var_seg8_0124.method_19()  ' @0xc6b2
End Sub

Sub PicScroll_Change()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]VScrollBar¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg8_0102.prop_1a = 3  ' @0xc6d8
    var_seg8_009c.prop_06 = (-var_seg8_0108.prop_0e)  ' @0xc6e6
    var_seg8_0102.prop_1a = 5  ' @0xc6fa
    var_seg8_01e2.prop_1a = 3  ' @0xc708
    var_seg8_0444.prop_06 = (-var_seg8_0108.prop_0e)  ' @0xc716
    var_seg8_01e2.prop_1a = 5  ' @0xc72a
    var_seg8_009c.method_4()  ' @0xc738
    If (var_seg8_0060.prop_08) Then  ' @0xc756
    End If
End Sub

Sub PicScrollH_Change()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]HScrollBar¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg8_0102.prop_1a = 3  ' @0xc788
    var_seg8_009c.prop_05 = (-var_seg8_010e.prop_0e)  ' @0xc796
    var_seg8_0102.prop_1a = 5  ' @0xc7aa
    var_seg8_01ea.prop_1a = 3  ' @0xc7b8
    var_seg8_044a.prop_05 = (-var_seg8_010e.prop_0e)  ' @0xc7c6
    var_seg8_01ea.prop_1a = 5  ' @0xc7da
    var_seg8_009c.method_4()  ' @0xc7e8
    If (var_seg8_0060.prop_08) Then  ' @0xc806
    End If
End Sub

Sub PDesign_Proc90()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    If ((global_0034 = 0)) = False Then GoTo @0xc856  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xc838
    Call seg5_Proc10(var_seg8_0054)  ' @0xc846
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xc852
    If ((global_0034 = 1)) = False Then GoTo @0xc874  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    Call seg5_Proc12(var_seg8_0092)  ' @0xc864
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xc870
    If ((global_0034 = 2)) = False Then GoTo @0xc892  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    Call seg5_Proc3(var_seg8_00b0)  ' @0xc882
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xc88e
    If ((global_0034 = 3)) = False Then GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    Call seg5_Proc0(var_seg8_0056)  ' @0xc8a0
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub PDesign_Proc91()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    global_003e.prop_08 = 11  ' @0xc8b8
    global_02b4 = 0  ' @0xc8c8
    If ((global_0034 = 1)) = False Then GoTo @0xcb0c  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xc8d0
    var_seg8_00ec(61).prop_0a = (0)  ' @0xc8de
    var_seg8_00ec(61).prop_09 = (-1)  ' @0xc8f4
    var_seg8_0096(global_0092).prop_06 = var_seg8_00ec(61).prop_06  ' @0xc90c
    var_seg8_0096(global_0092).prop_05 = var_seg8_00ec(61).prop_05  ' @0xc92e
    var_seg8_0096(global_0092).prop_07 = var_seg8_00ec(61).prop_07  ' @0xc950
    var_seg8_0096(global_0092).prop_08 = var_seg8_00ec(61).prop_08  ' @0xc972
    If ((UCase$(Right$(var_seg8_00a0(global_0092), 3)) = "BMP")) Then  ' @0xc994
        var_seg8_031e.prop_03 = LoadPicture(var_seg8_00a0(global_0092))  ' @0xc9ba
        var_seg8_0096(global_0092).method_vt28()  ' @0xc9da
        var_seg8_0096(global_0092).prop_24 = (0)  ' @0xc9ec
        local_0450 = seg4_Proc0(var_seg8_0096(global_0092), var_seg8_031e)  ' @0xca02¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xc8
        var_seg8_0096(global_0092).prop_1a = 1  ' @0xca28
        var_seg8_031e.prop_1a = 1  ' @0xca3e
        var_seg8_0096(global_0092).method_4()  ' @0xca4c
        var_seg8_031e.prop_03 = LoadPicture("")  ' @0xca72
    End If
    var_seg8_0096(global_0092).prop_0a = (-1)  ' @0xca96
    Call seg5_Proc13(var_seg8_0092)  ' @0xcaae
    var_seg8_0102.method_4()  ' @0xcaba
    global_01b6.method_15(1)  ' @0xcad8¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    global_003e.prop_08 = 11  ' @0xcaf8
    GoTo Label_cb2a  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xcb08
    If ((global_0034 = 2)) = False Then GoTo Label_cb2a  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    Call seg5_Proc4(var_seg8_00b0)  ' @0xcb1a
    Label_cb2a:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If (global_016a) Then  ' @0xcb2a
        If ((global_016a > 0)) Then  ' @0xcb34
            var_seg8_009c.Line (var_seg8_01a4, var_seg8_01a6), ((var_seg8_009c.prop_07 - var_seg8_01a8), (var_seg8_009c.prop_08 - var_seg8_01aa)), 0 B
        End If
        If ((global_016a > 1)) Then  ' @0xcb82
            var_seg8_009c.Line (var_seg8_01ac, var_seg8_01ae), ((var_seg8_009c.prop_07 - var_seg8_01b0), (var_seg8_009c.prop_08 - var_seg8_01b2)), 0 B
        End If
    End If
    Call PDesign_Proc37()  ' @0xcbd4
    Call PDesign_Proc40()  ' @0xcbdc
    Call PDesign_Proc42()  ' @0xcbe4
    Call PDesign_Proc38()  ' @0xcbec
    Call seg5_Proc18()  ' @0xcbf4
    var_seg8_009c.method_4()  ' @0xcbfc
    If (var_seg8_0060.prop_08) = False Then GoTo @0xcc64  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xcc1a
    global_003e.prop_08 = (0)  ' @0xcc82
End Sub

Sub PDesign_Proc92(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    On Error GoTo @0xfffe  ' @0xcc98
    local_0454 = var_seg8_0096(local_0452).prop_07  ' @0xcc9e
    local_0456 = var_seg8_0096(local_0452).prop_08  ' @0xccb6
    If ((UCase$(Right$(var_seg8_00a0(local_0452), 3)) = "BMP")) Then  ' @0xccce
        var_seg8_0096(local_0452).prop_23 = (-1)  ' @0xccf4
        var_seg8_0096(local_0452).prop_21 = (-1)  ' @0xcd0c
    End If
    var_seg8_0096(local_0452).prop_03 = LoadPicture(var_seg8_00a0(local_0452))  ' @0xcd28
    If ((UCase$(Right$(var_seg8_00a0(local_0452), 3)) = "BMP")) Then  ' @0xcd50
        var_seg8_031e.prop_03 = var_seg8_0096(local_0452).prop_03  ' @0xcd76
        var_seg8_0096(local_0452).prop_07 = local_0454  ' @0xcd90
        var_seg8_0096(local_0452).prop_08 = local_0456  ' @0xcda8
        var_seg8_0096(local_0452).method_vt28()  ' @0xcdc0
        local_0458 = seg4_Proc0(var_seg8_0096(local_0452), var_seg8_031e)  ' @0xcdd2¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xc8
        global_003e.prop_08 = 11  ' @0xcdf8
        var_seg8_0096(local_0452).prop_1a = 1  ' @0xce08
        var_seg8_031e.prop_1a = 1  ' @0xce1e
        var_seg8_031e.prop_03 = LoadPicture("")  ' @0xce2c
    End If
    var_seg8_0096(local_0452).prop_23 = (0)  ' @0xce50
    var_seg8_0096(local_0452).prop_0a = (-1)  ' @0xce66
End Sub

Sub RulerH_DragOver(Source As Object, ByVal X As Single, ByVal Y As Single, ByVal State As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If (global_02b4) Then  ' @0xce86
        local_045c.method_20(2)  ' @0xce90
        Call PDesign_Proc91()  ' @0xceb0
    End If
End Sub

Sub RulerH_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 13¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If (((local_0468 / 1440) > var_seg8_009c.prop_07)) Then  ' @0xcec4
        Beep  ' @0xcee4
    Else
        var_seg8_0144((0)).prop_05 = ((var_seg8_01ea.prop_05 + var_seg8_044a.prop_05) + (local_0468 / 1440))  ' @0xcef2
        var_seg8_0144((0)).prop_08 = (var_seg8_0102.prop_08 + 0.09#)  ' @0xcf26
        var_seg8_0144((0)).prop_0a = (-1)  ' @0xcf4c
    End If
End Sub

Sub RulerV_DragOver(Source As Object, ByVal X As Single, ByVal Y As Single, ByVal State As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If (global_02b4) Then  ' @0xcf6a
        local_046e.method_20(2)  ' @0xcf74
        Call PDesign_Proc91()  ' @0xcf94
    End If
End Sub

Sub RulerV_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 13¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If (((local_047c / 1440) > var_seg8_009c.prop_08)) Then  ' @0xcfa8
        Beep  ' @0xcfc8
    Else
        var_seg8_014a((0)).prop_06 = ((var_seg8_01e2.prop_06 + var_seg8_0444.prop_06) + (local_047c / 1440))  ' @0xcfd6
        var_seg8_014a((0)).prop_07 = (var_seg8_0102.prop_07 + 0.07#)  ' @0xd00a
        var_seg8_014a((0)).prop_0a = (-1)  ' @0xd030
    End If
End Sub

Sub ScrollAngle_Change()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]HScrollBar¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0032) Then  ' @0xd04e
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    ElseIf ((global_0034 <> 3)) Then  ' @0xd05c
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    Else
        var_seg8_005a(global_0056).prop_0a = (0)  ' @0xd06e
        var_seg8_005a(global_0056).prop_17 = var_seg8_02f0.prop_0e  ' @0xd084
        var_seg8_02ea.prop_00 = LTrim$(var_seg8_005a(global_0056).prop_17)  ' @0xd09e
        var_seg8_005a(global_0056).prop_0a = (-1)  ' @0xd0be
        var_seg8_005a(global_0056).method_4()  ' @0xd0d6
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub PDesign_Proc98(ByVal arg1 As Single, ByVal arg2 As Single)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg8_00ec(global_00b0).prop_0a = (0)  ' @0xd104
    If (global_0340) = False Then GoTo @0xd128  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xd11a
    GoTo Label_d47c  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xd124¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0340
    Case 1
        If (((local_047e < var_seg8_0342) And (local_0480 < var_seg8_0344))) Then  ' @0xd134
            var_seg8_00ec(global_00b0).prop_05 = local_047e  ' @0xd150
            var_seg8_00ec(global_00b0).prop_06 = local_0480  ' @0xd168
            var_seg8_00ec(global_00b0).prop_07 = (var_seg8_0342 - local_047e)  ' @0xd180
            var_seg8_00ec(global_00b0).prop_08 = (var_seg8_0344 - local_0480)  ' @0xd19e
        End If
    Case 2
        If ((local_0480 < var_seg8_0344)) Then  ' @0xd1d0
            var_seg8_00ec(global_00b0).prop_06 = local_0480  ' @0xd1e0
            var_seg8_00ec(global_00b0).prop_08 = (var_seg8_0344 - local_0480)  ' @0xd1f8
        End If
    Case 3
        If (((local_047e > var_seg8_0342) And (local_0480 < var_seg8_0344))) Then  ' @0xd22a
            var_seg8_00ec(global_00b0).prop_06 = local_0480  ' @0xd246
            var_seg8_00ec(global_00b0).prop_07 = (local_047e - var_seg8_0342)  ' @0xd25e
            var_seg8_00ec(global_00b0).prop_08 = (var_seg8_0344 - local_0480)  ' @0xd27c
        End If
    Case 4
        If ((local_047e > var_seg8_0342)) Then  ' @0xd2ae
            var_seg8_00ec(global_00b0).prop_07 = (local_047e - var_seg8_0342)  ' @0xd2be
        End If
    Case 5
        If (((local_047e > var_seg8_0342) And (local_0480 > var_seg8_0344))) Then  ' @0xd2f0
            var_seg8_00ec(global_00b0).prop_07 = (local_047e - var_seg8_0342)  ' @0xd30c
            var_seg8_00ec(global_00b0).prop_08 = (local_0480 - var_seg8_0344)  ' @0xd32a
        End If
    Case 6
        If ((local_0480 > var_seg8_0344)) Then  ' @0xd35c
            var_seg8_00ec(global_00b0).prop_08 = (local_0480 - var_seg8_0344)  ' @0xd36c
        End If
    Case 7
        If (((local_047e < var_seg8_0342) And (local_0480 > var_seg8_0344))) Then  ' @0xd39e
            var_seg8_00ec(global_00b0).prop_05 = local_047e  ' @0xd3ba
            var_seg8_00ec(global_00b0).prop_07 = (var_seg8_0342 - local_047e)  ' @0xd3d2
            var_seg8_00ec(global_00b0).prop_08 = (local_0480 - var_seg8_0344)  ' @0xd3f0
        End If
    Case 8
        If ((local_047e < var_seg8_0342)) Then  ' @0xd422
            var_seg8_00ec(global_00b0).prop_05 = local_047e  ' @0xd432
            var_seg8_00ec(global_00b0).prop_07 = (var_seg8_0342 - local_047e)  ' @0xd44a
        End If
    Case Else
        GoTo Label_d47c  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xd46c
    End Select
    Label_d47c:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    var_seg8_00ec(global_00b0).prop_0a = (-1)  ' @0xd47c
End Sub

Sub PDesign_Proc99(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((local_0482 = 0)) Then  ' @0xd49c
        For local_0484 = 1 To global_0080  ' @0xd4aa
            var_seg8_0096(local_0484).prop_1a = 1  ' @0xd4bc
        Next local_0484  ' @0xd4d2
    Else
        For local_0484 = 1 To global_0080  ' @0xd4e4
            var_seg8_0096(local_0484).prop_1a = 5  ' @0xd4f6
        Next local_0484  ' @0xd50c
    End If
End Sub

Sub PDesign_Proc100(ByVal arg1 As Single, ByVal arg2 As Single)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg8_00ec(61).prop_0a = (0)  ' @0xd524
    If (global_0340) = False Then GoTo @0xd548  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xd53a
    GoTo Label_d89c  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xd544¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case global_0340
    Case 1
        If (((local_0486 < var_seg8_0342) And (local_0488 < var_seg8_0344))) Then  ' @0xd554
            var_seg8_00ec(61).prop_05 = local_0486  ' @0xd570
            var_seg8_00ec(61).prop_06 = local_0488  ' @0xd588
            var_seg8_00ec(61).prop_07 = (var_seg8_0342 - local_0486)  ' @0xd5a0
            var_seg8_00ec(61).prop_08 = (var_seg8_0344 - local_0488)  ' @0xd5be
        End If
    Case 2
        If ((local_0488 < var_seg8_0344)) Then  ' @0xd5f0
            var_seg8_00ec(61).prop_06 = local_0488  ' @0xd600
            var_seg8_00ec(61).prop_08 = (var_seg8_0344 - local_0488)  ' @0xd618
        End If
    Case 3
        If (((local_0486 > var_seg8_0342) And (local_0488 < var_seg8_0344))) Then  ' @0xd64a
            var_seg8_00ec(61).prop_06 = local_0488  ' @0xd666
            var_seg8_00ec(61).prop_07 = (local_0486 - var_seg8_0342)  ' @0xd67e
            var_seg8_00ec(61).prop_08 = (var_seg8_0344 - local_0488)  ' @0xd69c
        End If
    Case 4
        If ((local_0486 > var_seg8_0342)) Then  ' @0xd6ce
            var_seg8_00ec(61).prop_07 = (local_0486 - var_seg8_0342)  ' @0xd6de
        End If
    Case 5
        If (((local_0486 > var_seg8_0342) And (local_0488 > var_seg8_0344))) Then  ' @0xd710
            var_seg8_00ec(61).prop_07 = (local_0486 - var_seg8_0342)  ' @0xd72c
            var_seg8_00ec(61).prop_08 = (local_0488 - var_seg8_0344)  ' @0xd74a
        End If
    Case 6
        If ((local_0488 > var_seg8_0344)) Then  ' @0xd77c
            var_seg8_00ec(61).prop_08 = (local_0488 - var_seg8_0344)  ' @0xd78c
        End If
    Case 7
        If (((local_0486 < var_seg8_0342) And (local_0488 > var_seg8_0344))) Then  ' @0xd7be
            var_seg8_00ec(61).prop_05 = local_0486  ' @0xd7da
            var_seg8_00ec(61).prop_07 = (var_seg8_0342 - local_0486)  ' @0xd7f2
            var_seg8_00ec(61).prop_08 = (local_0488 - var_seg8_0344)  ' @0xd810
        End If
    Case 8
        If ((local_0486 < var_seg8_0342)) Then  ' @0xd842
            var_seg8_00ec(61).prop_05 = local_0486  ' @0xd852
            var_seg8_00ec(61).prop_07 = (var_seg8_0342 - local_0486)  ' @0xd86a
        End If
    Case Else
        GoTo Label_d89c  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xd88c
    End Select
    Label_d89c:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    var_seg8_00ec(61).prop_0a = (-1)  ' @0xd89c
End Sub

Sub PDesign_Proc101()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    If ((global_0034 = 0)) = False Then GoTo @0xdc36  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xd8bc
    global_0032 = 1  ' @0xd8ca
    For local_048a = 0 To (var_seg8_00b8.prop_13 - 1)  ' @0xd8d2
        If ((var_seg8_00b8.prop_15(local_048a) = var_seg8_004e(global_0054).prop_0c)) Then  ' @0xd8f0
            var_seg8_00b8.prop_14 = local_048a  ' @0xd918
            GoTo Label_d93e  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0xd928
        End If
    Next local_048a  ' @0xd932
    Label_d93e:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If ((var_seg8_00c6((var_seg8_00b8.prop_14 + 1), 1) = "")) Then  ' @0xd93e
        var_seg8_048c = var_seg8_004e((0)).prop_0c  ' @0xd968
        local_048e = var_seg8_004e((0)).prop_0d  ' @0xd97e
        var_seg8_004e((0)).prop_0c = var_seg8_00b8.prop_15(var_seg8_00b8.prop_14)  ' @0xd994
        For local_048a = 1 To 15  ' @0xd9b6
            var_seg8_004e((0)).prop_0d = Val(var_seg8_00d2(local_048a))  ' @0xd9c8
            var_seg8_0490 = LTrim$(var_seg8_004e((0)).prop_0d)  ' @0xd9e6
            If ((var_seg8_0492 <> var_seg8_0490)) Then  ' @0xd9fe
                var_seg8_00dc((var_seg8_00b8.prop_14 + 1)) = (var_seg8_00dc((var_seg8_00b8.prop_14 + 1)) + 1)  ' @0xda0e
                var_seg8_00c6((var_seg8_00b8.prop_14 + 1), var_seg8_00dc((var_seg8_00b8.prop_14 + 1))) = LTrim$(var_seg8_004e((0)).prop_0d)  ' @0xda40
                var_seg8_0492 = var_seg8_00c6((var_seg8_00b8.prop_14 + 1), var_seg8_00dc((var_seg8_00b8.prop_14 + 1)))  ' @0xda80
            End If
        Next local_048a  ' @0xdab6
        var_seg8_004e((0)).prop_0c = var_seg8_048c  ' @0xdac2
        var_seg8_004e((0)).prop_0d = local_048e  ' @0xdad8
    End If
    var_seg8_00e4.method_12()  ' @0xdaf2¡Fmethod_12 ±À©w Clear¡]Tier B ¦WºÙ¡^
    For local_048a = 1 To var_seg8_00dc((var_seg8_00b8.prop_14 + 1))  ' @0xdb10
        var_seg8_00e4.method_2(var_seg8_00c6((var_seg8_00b8.prop_14 + 1), local_048a))  ' @0xdb34¡Fmethod_2 ±À©w AddItem¡]Tier B ¦WºÙ¡^
    Next local_048a  ' @0xdb70
    global_0032 = 0  ' @0xdb7c
    Call PDesign_Proc45()  ' @0xdb84
    global_0032 = 1  ' @0xdb8c
    If (var_seg8_004e(global_0054).prop_0e) = False Then GoTo @0xdbb8  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xdb94
    var_seg8_0038.prop_13 = 1
    GoTo Label_dbc6  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown
    var_seg8_0038.prop_13 = (0)
    Label_dbc6:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If (var_seg8_004e(global_0054).prop_0f) = False Then GoTo @0xdbea  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xdbc6
    var_seg8_0066.prop_13 = 1
    GoTo Label_dbf8  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown
    var_seg8_0066.prop_13 = (0)
    Label_dbf8:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If (var_seg8_004e(global_0054).prop_11) = False Then GoTo @0xdc1c  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xdbf8
    var_seg8_006e.prop_13 = 1
    GoTo Label_dc2a  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown
    var_seg8_006e.prop_13 = (0)
    Label_dc2a:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_0032 = 0  ' @0xdc2a
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0xdc32
    If ((global_0034 = 3)) = False Then GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    global_0032 = 1  ' @0xdc44
    For local_048a = 0 To (var_seg8_00b8.prop_13 - 1)  ' @0xdc4c
        If ((var_seg8_00b8.prop_15(local_048a) = var_seg8_005a(global_0056).prop_0d)) Then  ' @0xdc6a
            var_seg8_00b8.prop_14 = local_048a  ' @0xdc92
            GoTo Label_dcb8  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0xdca2
        End If
    Next local_048a  ' @0xdcac
    Label_dcb8:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If ((var_seg8_00c6((var_seg8_00b8.prop_14 + 1), 1) = "")) Then  ' @0xdcb8
        var_seg8_048c = var_seg8_004e((0)).prop_0c  ' @0xdce2
        local_048e = var_seg8_004e((0)).prop_0d  ' @0xdcf8
        var_seg8_004e((0)).prop_0c = var_seg8_00b8.prop_15(var_seg8_00b8.prop_14)  ' @0xdd0e
        For local_048a = 1 To 15  ' @0xdd30
            var_seg8_004e((0)).prop_0d = Val(var_seg8_00d2(local_048a))  ' @0xdd42
            var_seg8_0490 = LTrim$(var_seg8_004e((0)).prop_0d)  ' @0xdd60
            If ((var_seg8_0492 <> var_seg8_0490)) Then  ' @0xdd78
                var_seg8_00dc((var_seg8_00b8.prop_14 + 1)) = (var_seg8_00dc((var_seg8_00b8.prop_14 + 1)) + 1)  ' @0xdd88
                var_seg8_00c6((var_seg8_00b8.prop_14 + 1), var_seg8_00dc((var_seg8_00b8.prop_14 + 1))) = LTrim$(var_seg8_004e((0)).prop_0d)  ' @0xddba
                var_seg8_0492 = var_seg8_00c6((var_seg8_00b8.prop_14 + 1), var_seg8_00dc((var_seg8_00b8.prop_14 + 1)))  ' @0xddfa
            End If
        Next local_048a  ' @0xde30
        var_seg8_004e((0)).prop_0c = var_seg8_048c  ' @0xde3c
        var_seg8_004e((0)).prop_0d = local_048e  ' @0xde52
    End If
    var_seg8_00e4.method_12()  ' @0xde6c¡Fmethod_12 ±À©w Clear¡]Tier B ¦WºÙ¡^
    For local_048a = 1 To var_seg8_00dc((var_seg8_00b8.prop_14 + 1))  ' @0xde8a
        var_seg8_00e4.method_2(var_seg8_00c6((var_seg8_00b8.prop_14 + 1), local_048a))  ' @0xdeae¡Fmethod_2 ±À©w AddItem¡]Tier B ¦WºÙ¡^
    Next local_048a  ' @0xdeea
    global_0032 = 0  ' @0xdef6
    Call PDesign_Proc45()  ' @0xdefe
    global_0032 = 1  ' @0xdf06
    If (var_seg8_005a(global_0056).prop_0e) = False Then GoTo @0xdf32  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xdf0e
    var_seg8_0038.prop_13 = 1
    GoTo Label_df40  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown
    var_seg8_0038.prop_13 = (0)
    Label_df40:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If (var_seg8_005a(global_0056).prop_0f) = False Then GoTo @0xdf64  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xdf40
    var_seg8_0066.prop_13 = 1
    GoTo Label_df72  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown
    var_seg8_0066.prop_13 = (0)
    Label_df72:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If (var_seg8_005a(global_0056).prop_11) = False Then GoTo @0xdf96  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xdf72
    var_seg8_006e.prop_13 = 1
    GoTo Label_dfa4  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown
    var_seg8_006e.prop_13 = (0)
    Label_dfa4:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_0032 = 0  ' @0xdfa4
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub PDesign_Proc102()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    local_0494 = Int(((((5 - 1) + 1) * Rnd()) + 1#))  ' @0xdfb8
    var_seg8_02e4.prop_00 = var_seg8_001a(local_0494)  ' @0xdfd8
End Sub

Sub PDesign_Proc103()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    For local_0496 = 1 To global_011e  ' @0xdff6
        var_seg8_00ec(local_0496).prop_0a = (-1)  ' @0xe008
    Next local_0496  ' @0xe020
End Sub

Sub PDesign_Proc104(arg1 As Object)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If (global_049c) Then  ' @0xe034
        local_049e = var_seg8_009c.prop_1a  ' @0xe03e
        var_seg8_009c.prop_1a = 5  ' @0xe04e
        local_04a0 = (local_049a.prop_08 / var_seg8_0322)  ' @0xe05c
        local_049a = (var_seg8_0322 * local_04a0)  ' @0xe074
        local_04a0 = (local_049a.prop_09 / var_seg8_0322)  ' @0xe08e
        local_049a = (var_seg8_0322 * local_04a0)  ' @0xe0a6
        var_seg8_009c.prop_1a = local_049e  ' @0xe0c0
    End If
End Sub

Sub Spin1_SpinDown()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]VBX:SpinButton¡]±À©w¡^¡Aindex 2¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    Call PDesign_Proc63()  ' @0xe0dc
End Sub

Sub Spin1_SpinUp()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]VBX:SpinButton¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    Call PDesign_Proc64()  ' @0xe0ec
End Sub

Sub Spin2_SpinDown()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]VBX:SpinButton¡]±À©w¡^¡Aindex 2¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    Call PDesign_Proc62()  ' @0xe0fc
End Sub

Sub Spin2_SpinUp()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]VBX:SpinButton¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    Call PDesign_Proc65()  ' @0xe10c
End Sub

Sub TextH_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg8_0154 = var_seg8_0184.prop_0b  ' @0xe11c
    If ((Len(var_seg8_0184.prop_0b) > (0))) Then  ' @0xe12c
        var_seg8_0184.prop_19 = (0)  ' @0xe146
        var_seg8_0184.prop_1a = Len(var_seg8_0184.prop_0b)  ' @0xe154
    End If
End Sub

Sub TextH_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_0032 = 1  ' @0xe178
    Call ComH_Click()  ' @0xe180
    global_0032 = 0  ' @0xe188
End Sub

Sub TextW_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg8_0154 = var_seg8_018a.prop_0b  ' @0xe198
    If ((Len(var_seg8_018a.prop_0b) > (0))) Then  ' @0xe1a8
        var_seg8_018a.prop_19 = (0)  ' @0xe1c2
        var_seg8_018a.prop_1a = Len(var_seg8_018a.prop_0b)  ' @0xe1d0
    End If
End Sub

Sub TextW_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_0032 = 1  ' @0xe1f4
    Call ComW_Click()  ' @0xe1fc
    global_0032 = 0  ' @0xe204
End Sub

