VERSION 2.00
Begin Form Form2
   BackColor       =   &H00000000&
   Caption         =   "Lotto PC"
   ForeColor       =   &H00000000&
   Height          =   5025
   Icon            =   Form2.FRX:0000
   Left            =   1980
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   4170
   Width           =   9420
   Begin Timer CbarsTimer
      Interval        =   250
      Left            =   8910
      Top             =   3030
   End
   Begin Timer Ptimer
      Enabled         =   0   'False
      Interval        =   1100
      Left            =   8490
      Top             =   3030
   End
   Begin Timer Showtimer
      Enabled         =   0   'False
      Interval        =   50
      Left            =   8070
      Top             =   3030
   End
   Begin Timer Timer2
      Enabled         =   0   'False
      Interval        =   150
      Left            =   7650
      Top             =   3030
   End
   Begin Timer Timer1
      Interval        =   6000
      Left            =   7260
      Top             =   3030
   End
   Begin PictureBox Pic
      AutoSize        =   -1   'True
      BackColor       =   &H00000000&
      Height          =   3015
      Index           =   1
      Left            =   -60
      Picture         =   Form2.FRX:0302
      ScaleMode       =   1
      TabIndex        =   0
      TabStop         =   0   'False
      Top             =   30
      Width           =   9495
      Begin CommandButton Minusbutton
         Caption         =   " -"
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "Roman"
         FontSize        =   9
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   300
         Left            =   1290
         TabIndex        =   16
         Top             =   1590
         Width           =   405
      End
      Begin CommandButton PlusButton
         Caption         =   "+"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   12
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   300
         Left            =   2220
         TabIndex        =   15
         Top             =   1590
         Width           =   405
      End
      Begin CommandButton Exitbutton
         BackColor       =   &H00000000&
         Caption         =   " EXIT"
         Height          =   345
         Left            =   1470
         TabIndex        =   3
         Top             =   2010
         Width           =   975
      End
      Begin CommandButton PrintButton
         BackColor       =   &H00000000&
         Caption         =   " PRINT"
         Height          =   375
         Left            =   1440
         TabIndex        =   2
         Top             =   1080
         Width           =   1035
      End
      Begin CommandButton SelectButton
         BackColor       =   &H00000000&
         Caption         =   " SELECT"
         Height          =   375
         Left            =   1440
         TabIndex        =   1
         Top             =   540
         Width           =   1035
      End
      Begin Image tool
         Height          =   445
         Index           =   4
         Left            =   270
         Top             =   1740
         Width           =   485
      End
      Begin Image tool
         Height          =   445
         Index           =   3
         Left            =   270
         Top             =   1230
         Width           =   485
      End
      Begin Image tool
         Height          =   445
         Index           =   2
         Left            =   270
         Top             =   720
         Width           =   485
      End
      Begin Image tool
         Height          =   445
         Index           =   1
         Left            =   270
         Top             =   210
         Width           =   485
      End
      Begin Image tool
         Height          =   445
         Index           =   5
         Left            =   270
         Top             =   2250
         Width           =   485
      End
      Begin Label Label5
         BackColor       =   &H00C0C0C0&
         Caption         =   "Print"
         ForeColor       =   &H00000000&
         Height          =   285
         Left            =   6270
         TabIndex        =   14
         Top             =   1980
         Width           =   615
      End
      Begin Label Label4
         BackColor       =   &H00C0C0C0&
         Caption         =   "Lines to"
         ForeColor       =   &H00000000&
         Height          =   285
         Left            =   6150
         TabIndex        =   13
         Top             =   1710
         Width           =   765
      End
      Begin Label Label3
         BackColor       =   &H00C0C0C0&
         Caption         =   "_"
         ForeColor       =   &H00000000&
         Height          =   225
         Left            =   4530
         TabIndex        =   12
         Top             =   2130
         Width           =   165
      End
      Begin Label Label2
         BackColor       =   &H00C0C0C0&
         Caption         =   "Range"
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   3540
         TabIndex        =   11
         Top             =   2220
         Width           =   645
      End
      Begin Label Label1
         BackColor       =   &H00C0C0C0&
         Caption         =   "Numbers"
         ForeColor       =   &H00000000&
         Height          =   285
         Left            =   4020
         TabIndex        =   10
         Top             =   1800
         Width           =   1035
      End
      Begin Label numbersLabel
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   1
         Caption         =   "6"
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   9.75
         FontStrikethru  =   0
         FontUnderline   =   0
         ForeColor       =   &H00FF0000&
         Height          =   285
         Left            =   3720
         TabIndex        =   9
         Top             =   1770
         Width           =   255
      End
      Begin Label PrintqueLabel
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   1
         Caption         =   "0"
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   9.75
         FontStrikethru  =   0
         FontUnderline   =   0
         ForeColor       =   &H00FF0000&
         Height          =   255
         Left            =   6210
         TabIndex        =   8
         Top             =   2280
         Width           =   585
      End
      Begin Label HinumLabel
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   1
         Caption         =   "54"
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   9.75
         FontStrikethru  =   0
         FontUnderline   =   0
         ForeColor       =   &H00FF0000&
         Height          =   285
         Left            =   4710
         TabIndex        =   7
         Top             =   2190
         Width           =   375
      End
      Begin Label LonumLabel
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   1
         Caption         =   "1"
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   9.75
         FontStrikethru  =   0
         FontUnderline   =   0
         ForeColor       =   &H00FF0000&
         Height          =   285
         Left            =   4230
         TabIndex        =   6
         Top             =   2190
         Width           =   225
      End
      Begin Label PrintNumLabel
         Alignment       =   1
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   1
         Caption         =   "1"
         ForeColor       =   &H00FF0000&
         Height          =   285
         Left            =   1740
         TabIndex        =   5
         Top             =   1590
         Width           =   440
      End
      Begin Image bar
         Height          =   555
         Index           =   7
         Left            =   4320
         Picture         =   Form2.FRX:F920
         Stretch         =   -1   'True
         Top             =   60
         Visible         =   0   'False
         Width           =   150
      End
      Begin Image bar
         Height          =   555
         Index           =   6
         Left            =   4230
         Picture         =   Form2.FRX:FAC2
         Stretch         =   -1   'True
         Top             =   60
         Visible         =   0   'False
         Width           =   150
      End
      Begin Image bar
         Height          =   555
         Index           =   5
         Left            =   4140
         Picture         =   Form2.FRX:FC64
         Stretch         =   -1   'True
         Top             =   60
         Visible         =   0   'False
         Width           =   150
      End
      Begin Image bar
         Height          =   555
         Index           =   4
         Left            =   4050
         Picture         =   Form2.FRX:FE06
         Stretch         =   -1   'True
         Top             =   60
         Visible         =   0   'False
         Width           =   150
      End
      Begin Image bar
         Height          =   555
         Index           =   3
         Left            =   3930
         Picture         =   Form2.FRX:FFA8
         Stretch         =   -1   'True
         Top             =   60
         Visible         =   0   'False
         Width           =   150
      End
      Begin Image bar
         Height          =   555
         Index           =   2
         Left            =   9265
         Picture         =   Form2.FRX:1014A
         Stretch         =   -1   'True
         Top             =   60
         Width           =   150
      End
      Begin Image bar
         Height          =   555
         Index           =   1
         Left            =   9010
         Picture         =   Form2.FRX:102EC
         Stretch         =   -1   'True
         Top             =   60
         Width           =   150
      End
      Begin Image bar
         Height          =   555
         Index           =   0
         Left            =   8760
         Picture         =   Form2.FRX:1048E
         Stretch         =   -1   'True
         Top             =   60
         Width           =   150
      End
      Begin Image scope
         Height          =   405
         Index           =   10
         Left            =   3630
         Picture         =   Form2.FRX:10630
         Stretch         =   -1   'True
         Top             =   180
         Visible         =   0   'False
         Width           =   450
      End
      Begin Image scope
         Height          =   405
         Index           =   9
         Left            =   3330
         Picture         =   Form2.FRX:1085A
         Stretch         =   -1   'True
         Top             =   180
         Visible         =   0   'False
         Width           =   450
      End
      Begin Image scope
         Height          =   405
         Index           =   8
         Left            =   3240
         Picture         =   Form2.FRX:10A84
         Stretch         =   -1   'True
         Top             =   180
         Visible         =   0   'False
         Width           =   450
      End
      Begin Image scope
         Height          =   405
         Index           =   7
         Left            =   3150
         Picture         =   Form2.FRX:10CAE
         Stretch         =   -1   'True
         Top             =   180
         Visible         =   0   'False
         Width           =   450
      End
      Begin Image scope
         Height          =   405
         Index           =   6
         Left            =   3060
         Picture         =   Form2.FRX:10ED8
         Stretch         =   -1   'True
         Top             =   180
         Visible         =   0   'False
         Width           =   450
      End
      Begin Image scope
         Height          =   405
         Index           =   5
         Left            =   2970
         Picture         =   Form2.FRX:11102
         Stretch         =   -1   'True
         Top             =   180
         Visible         =   0   'False
         Width           =   450
      End
      Begin Image scope
         Height          =   405
         Index           =   4
         Left            =   2880
         Picture         =   Form2.FRX:1132C
         Stretch         =   -1   'True
         Top             =   180
         Visible         =   0   'False
         Width           =   450
      End
      Begin Image scope
         Height          =   405
         Index           =   3
         Left            =   2820
         Picture         =   Form2.FRX:11556
         Stretch         =   -1   'True
         Top             =   180
         Visible         =   0   'False
         Width           =   450
      End
      Begin Image scope
         Height          =   405
         Index           =   2
         Left            =   2760
         Picture         =   Form2.FRX:11780
         Stretch         =   -1   'True
         Top             =   180
         Visible         =   0   'False
         Width           =   450
      End
      Begin Image scope
         Height          =   405
         Index           =   1
         Left            =   2670
         Picture         =   Form2.FRX:119AA
         Stretch         =   -1   'True
         Top             =   180
         Visible         =   0   'False
         Width           =   450
      End
      Begin Image scope
         Height          =   405
         Index           =   0
         Left            =   3570
         Picture         =   Form2.FRX:11BD4
         Top             =   180
         Visible         =   0   'False
         Width           =   450
      End
      Begin Label TimeLabel
         Alignment       =   2
         BackColor       =   &H00000000&
         BorderStyle     =   1
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         ForeColor       =   &H000000FF&
         Height          =   255
         Left            =   7850
         TabIndex        =   4
         Top             =   230
         Width           =   675
      End
   End
   Begin Image Wball
      Height          =   1320
      Index           =   7
      Left            =   1920
      Stretch         =   -1   'True
      Top             =   3330
      Visible         =   0   'False
      Width           =   1275
   End
   Begin Image Wball
      Height          =   1320
      Index           =   6
      Left            =   1290
      Stretch         =   -1   'True
      Top             =   3330
      Visible         =   0   'False
      Width           =   1275
   End
   Begin Image Wball
      Height          =   1320
      Index           =   5
      Left            =   1050
      Stretch         =   -1   'True
      Top             =   3330
      Visible         =   0   'False
      Width           =   1275
   End
   Begin Image Wball
      Height          =   1320
      Index           =   4
      Left            =   810
      Stretch         =   -1   'True
      Top             =   3330
      Visible         =   0   'False
      Width           =   1275
   End
   Begin Image Wball
      Height          =   1320
      Index           =   3
      Left            =   600
      Stretch         =   -1   'True
      Top             =   3330
      Visible         =   0   'False
      Width           =   1275
   End
   Begin Image Wball
      Height          =   1320
      Index           =   2
      Left            =   390
      Stretch         =   -1   'True
      Top             =   3330
      Visible         =   0   'False
      Width           =   1275
   End
   Begin Image RBall
      Height          =   1320
      Left            =   1470
      Picture         =   Form2.FRX:11DFE
      Stretch         =   -1   'True
      Top             =   3330
      Visible         =   0   'False
      Width           =   1275
   End
   Begin Image Wball
      Height          =   1320
      Index           =   1
      Left            =   60
      Picture         =   Form2.FRX:14078
      Stretch         =   -1   'True
      Top             =   3330
      Visible         =   0   'False
      Width           =   1275
   End
   Begin Shape Shape2
      BorderWidth     =   2
      FillColor       =   &H00C0C0C0&
      FillStyle       =   0
      Height          =   615
      Left            =   0
      Top             =   4240
      Width           =   9525
   End
   Begin Shape Shape1
      BorderColor     =   &H00000000&
      FillColor       =   &H00808080&
      FillStyle       =   0
      Height          =   195
      Left            =   0
      Top             =   4830
      Width           =   9525
   End
   Begin Menu FileMenu
      Caption         =   "&File"
      Begin Menu ConfigureMenu
         Caption         =   "&Configure Lotto"
      End
      Begin Menu b1
         Caption         =   "-"
      End
      Begin Menu OfferMenu
         Caption         =   "Program Update &Offer"
      End
      Begin Menu b
         Caption         =   "-"
      End
      Begin Menu LoadRECORDMenu
         Caption         =   "&Load Lotto Record"
      End
      Begin Menu b8
         Caption         =   "-"
      End
      Begin Menu Printpagemenu
         Caption         =   "&Print Page"
      End
      Begin Menu b2
         Caption         =   "-"
      End
      Begin Menu ExitMenu
         Caption         =   "&Exit"
      End
   End
   Begin Menu Editmenu
      Caption         =   "Edit"
      Begin Menu Cutmenu
         Caption         =   "Cut"
         Enabled         =   0   'False
      End
      Begin Menu copymenu
         Caption         =   "Copy"
         Enabled         =   0   'False
      End
      Begin Menu PasteMenu
         Caption         =   "Paste"
         Enabled         =   0   'False
      End
      Begin Menu b10
         Caption         =   "-"
      End
      Begin Menu Manualentrymenu
         Caption         =   "&Manual Number Entry"
      End
   End
   Begin Menu AnalysisMenu
      Caption         =   "&Analysis"
      Begin Menu OddsMenu
         Caption         =   "Show &Odds"
      End
      Begin Menu B7
         Caption         =   "-"
      End
      Begin Menu BiasedMenu
         Caption         =   "&Biased Selections"
         Begin Menu Hotbiasmenu
            Caption         =   "&Hot Bias"
         End
         Begin Menu Duebiasmenu
            Caption         =   "&Due Bias"
         End
      End
      Begin Menu b5
         Caption         =   "-"
      End
      Begin Menu EnterDatamenu
         Caption         =   "&Enter Data"
      End
      Begin Menu ModifyRecordmenu
         Caption         =   "&Modify Record"
      End
      Begin Menu hotduemenu
         Caption         =   "&View Hot - Due List"
      End
      Begin Menu b6
         Caption         =   "-"
      End
      Begin Menu WheelMenu
         Caption         =   "&Wheel Selections"
      End
   End
   Begin Menu SettingsMenu
      Caption         =   "&Settings"
      Begin Menu Settings
         Caption         =   "&Current Settings"
         Index           =   0
      End
   End
   Begin Menu HelpMenu
      Caption         =   "&Help"
      Begin Menu InstructionsMenu
         Caption         =   "&Instructions"
      End
      Begin Menu b3
         Caption         =   "-"
      End
      Begin Menu AboutMenu
         Caption         =   "&About Lotto PC"
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Form2] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Form2] [event-tail] ff23 0000000000000000000000007107190800000000000000000000000000000000000000000000000000000000e107 (raw, not a design property)
' [Form2] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [CbarsTimer] [event-tail] ff1 d104 (raw, not a design property)
' [Ptimer] [event-tail] ff1 990b (raw, not a design property)
' [Showtimer] [event-tail] ff1 b10c (raw, not a design property)
' [Timer2] [event-tail] ff1 210d (raw, not a design property)
' [Timer1] [event-tail] ff1 e90c (raw, not a design property)
' [Pic] [event-tail] ff0  (raw, not a design property)
' [Pic] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Minusbutton] [event-tail] ff8 69090000000000000000000000000000 (raw, not a design property)
' [PlusButton] [event-tail] ff8 810a0000000000000000000000000000 (raw, not a design property)
' [Exitbutton] [event-tail] ff8 01070000000000000000000000000000 (raw, not a design property)
' [PrintButton] [event-tail] ff8 b90a0000000000000000000000000000 (raw, not a design property)
' [SelectButton] [event-tail] ff8 290b0000000000000000000000000000 (raw, not a design property)
' [tool] [event-tail] ff7 910d000000000000000000000000 (raw, not a design property)
' [tool] [event-tail] ff7 910d000000000000000000000000 (raw, not a design property)
' [tool] [event-tail] ff7 910d000000000000000000000000 (raw, not a design property)
' [tool] [event-tail] ff7 910d000000000000000000000000 (raw, not a design property)
' [tool] [event-tail] ff7 910d000000000000000000000000 (raw, not a design property)
' [Label5] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [numbersLabel] [event-tail] ff0  (raw, not a design property)
' [PrintqueLabel] [event-tail] ff0  (raw, not a design property)
' [HinumLabel] [event-tail] ff0  (raw, not a design property)
' [LonumLabel] [event-tail] ff0  (raw, not a design property)
' [PrintNumLabel] [event-tail] ff0  (raw, not a design property)
' [bar] [event-tail] ff0  (raw, not a design property)
' [bar] [event-tail] ff0  (raw, not a design property)
' [bar] [event-tail] ff0  (raw, not a design property)
' [bar] [event-tail] ff0  (raw, not a design property)
' [bar] [event-tail] ff0  (raw, not a design property)
' [bar] [event-tail] ff0  (raw, not a design property)
' [bar] [event-tail] ff0  (raw, not a design property)
' [bar] [event-tail] ff0  (raw, not a design property)
' [scope] [event-tail] ff0  (raw, not a design property)
' [scope] [event-tail] ff0  (raw, not a design property)
' [scope] [event-tail] ff0  (raw, not a design property)
' [scope] [event-tail] ff0  (raw, not a design property)
' [scope] [event-tail] ff0  (raw, not a design property)
' [scope] [event-tail] ff0  (raw, not a design property)
' [scope] [event-tail] ff0  (raw, not a design property)
' [scope] [event-tail] ff0  (raw, not a design property)
' [scope] [event-tail] ff0  (raw, not a design property)
' [scope] [event-tail] ff0  (raw, not a design property)
' [scope] [event-tail] ff0  (raw, not a design property)
' [TimeLabel] [event-tail] ff0  (raw, not a design property)
' [Wball] [event-tail] ff0  (raw, not a design property)
' [Wball] [event-tail] ff0  (raw, not a design property)
' [Wball] [event-tail] ff0  (raw, not a design property)
' [Wball] [event-tail] ff0  (raw, not a design property)
' [Wball] [event-tail] ff0  (raw, not a design property)
' [Wball] [event-tail] ff0  (raw, not a design property)
' [RBall] [event-tail] ff0  (raw, not a design property)
' [Wball] [event-tail] ff0  (raw, not a design property)
' [Shape2] [event-tail] ff0  (raw, not a design property)
' [Shape1] [event-tail] ff0  (raw, not a design property)
' [FileMenu] [event-tail] ff0  (raw, not a design property)
' [FileMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [ConfigureMenu] [event-tail] ff1 5906 (raw, not a design property)
' [b1] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [OfferMenu] [event-tail] ff1 110a (raw, not a design property)
' [b] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [LoadRECORDMenu] [event-tail] ff1 f908 (raw, not a design property)
' [b8] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [Printpagemenu] [event-tail] ff1 e905 (raw, not a design property)
' [b2] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [ExitMenu] [event-tail] ff1 3907 (raw, not a design property)
' [Editmenu] [event-tail] ff0  (raw, not a design property)
' [Editmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [Cutmenu] [event-tail] ff0  (raw, not a design property)
' [copymenu] [event-tail] ff0  (raw, not a design property)
' [PasteMenu] [event-tail] ff0  (raw, not a design property)
' [b10] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [Manualentrymenu] [event-tail] ff1 3109 (raw, not a design property)
' [AnalysisMenu] [event-tail] ff0  (raw, not a design property)
' [AnalysisMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [OddsMenu] [event-tail] ff1 d909 (raw, not a design property)
' [B7] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [BiasedMenu] [event-tail] ff0  (raw, not a design property)
' [BiasedMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [Hotbiasmenu] [event-tail] ff1 5108 (raw, not a design property)
' [Duebiasmenu] [event-tail] ff1 9106 (raw, not a design property)
' [b5] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [EnterDatamenu] [event-tail] ff1 c906 (raw, not a design property)
' [ModifyRecordmenu] [event-tail] ff1 a109 (raw, not a design property)
' [hotduemenu] [event-tail] ff1 8908 (raw, not a design property)
' [b6] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [WheelMenu] [event-tail] ff1 c90d (raw, not a design property)
' [SettingsMenu] [event-tail] ff0  (raw, not a design property)
' [SettingsMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [Settings] [event-tail] ff1 410c (raw, not a design property)
' [HelpMenu] [event-tail] ff0  (raw, not a design property)
' [HelpMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [InstructionsMenu] [event-tail] ff1 c108 (raw, not a design property)
' [b3] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [AboutMenu] [event-tail] ff1 9904 (raw, not a design property)

Sub AboutMenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.method_vt2c()  ' @0x2
    global_001c.prop_09 = -1  ' @0xa
    global_001c.prop_2e = -1  ' @0x18
    global_0020.prop_04 = 0  ' @0x26
    global_0020.prop_09 = 0  ' @0x38
End Sub

Sub CbarsTimer_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_variant_1 = Form2_Proc4(10)  ' @0x4e
End Sub

Sub Form2_Proc2()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
End Sub

Sub Form2_Proc3(arg1 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    var_seg6_0028(local_0022).prop_04 = -1  ' @0x76
    local_0034.prop_00 = Mid$(var_seg6_002c(local_0022), 18, 1)  ' @0x8a
    local_003a.prop_00 = Mid$(var_seg6_002c(local_0022), 24, 2)  ' @0xae
    If ((Val(local_003a.prop_00) < single_const#)) Then  ' @0xd2
        local_0040.prop_00 = "0"  ' @0xea
    Else
        local_0040.prop_00 = "1"  ' @0x106
    End If
    If ((Val(Mid$(var_seg6_002c(local_0022), 29, 2)) > single_const#)) Then  ' @0x120
        global_0044 = 1  ' @0x146
        global_0046 = Val(Mid$(var_seg6_002c(local_0022), 29, 2))  ' @0x14e
    Else
        global_0044 = 0  ' @0x176
        global_0046 = 0  ' @0x17e
    End If
    If ((Mid$(var_seg6_002c(local_0022), 35, 1) = "Y")) Then  ' @0x18a
        global_0048 = 1  ' @0x1b4
    Else
        global_0048 = 0  ' @0x1c2
    End If
End Sub

Sub Form2_Proc4(arg1 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_004a < 10)) Then  ' @0x1d6
        var_seg6_004e = local_004a
    End If
    var_seg6_0054(global_004e).prop_02 = var_seg6_0054(global_0050).prop_02  ' @0x1f0
    var_seg6_0050 = (global_0050 + 1)  ' @0x212
    If ((global_0050 = 12)) Then  ' @0x220
        var_seg6_0050 = 3
        local_005a.prop_02 = 0  ' @0x236
    End If
End Sub

Sub Form2_Proc5()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    Call Printpagemenu_Click()  ' @0x24c
End Sub

Sub Form2_Proc6()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_0064.prop_00 = local_005e  ' @0x25c
End Sub

Sub ConfigureMenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0020.prop_09 = 0  ' @0x276
    global_006a.method_vt2c()  ' @0x284
    global_006a.prop_2e = -1  ' @0x28c
    global_006a.prop_09 = -1  ' @0x29a
End Sub

Sub Duebiasmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg6_006c = (Chr$(13) & Chr$(10))  ' @0x2b0
    global_006e = "Biased Selections are not available in this"  ' @0x2c2
    global_006e = ((global_006e & global_006c) & "Version.  Please see the Program Update Offer")  ' @0x2fc
    global_006e = ((global_006e & global_006c) & "under the File Menu.")  ' @0x344
    MsgBox global_006e, 0, "Lotto PC"  ' @0x374
    local_0072.prop_02 = -1  ' @0x392
End Sub

Sub EnterDatamenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_0076 = "")) Then  ' @0x3a8
        MsgBox "No Lottery Record currently Loaded.", 48, "Lotto PC"
    Else
        global_007a.prop_09 = -1  ' @0x408
        global_007a.prop_2e = -1  ' @0x416
        global_0020.prop_09 = 0  ' @0x424
    End If
End Sub

Sub Exitbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call ExitMenu_Click()  ' @0x43a
End Sub

Sub ExitMenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_007e = 0)) Then  ' @0x44a
    End If
    global_0080 = "Save Changes to Lottery Record file before exiting?"  ' @0x45a
    global_0082 = "Lotto PC"  ' @0x49c
    local_007c = 3  ' @0x4b4
    local_0084 = MsgBox(global_0080, local_007c, global_0082)  ' @0x4bc
    If ((local_0084 = 2)) Then  ' @0x4d4
        local_0072.prop_02 = -1
    Else
        If ((local_0084 = 7)) Then  ' @0x4f6
        End If
        If ((local_0084 = 6)) Then  ' @0x508
            global_008a.prop_2f = "quit"  ' @0x518
            global_008a.prop_2e = -1  ' @0x532
            global_008a.prop_09 = -1  ' @0x540
            global_0020.prop_09 = 0  ' @0x54e
        End If
    End If
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Randomize  ' @0x568
    If ((local_008c = 0)) Then  ' @0x56c
        frame_words.method_21(((global_0092.prop_02 - global_0020.prop_07) / 2), ((global_0092.prop_03 - global_0020.prop_08) / 2))  ' @0x57c；method_21 推定 Move（Tier B 名稱）
    End If
    global_0094 = 1  ' @0x5d4
    For local_0096 = 1 To 10  ' @0x5dc
        var_seg6_009c(local_0096).prop_04 = 820  ' @0x5f0
        var_seg6_009c(local_0096).prop_03 = 7940  ' @0x606
    Next local_0096  ' @0x61c
    For local_0096 = 8 To 11  ' @0x628
        var_seg6_0054(local_0096).method_vt2c()  ' @0x63e
        var_seg6_0054(local_0096).prop_08 = 0  ' @0x64c
    Next local_0096  ' @0x660
    var_seg6_0054(8).prop_02 = var_seg6_0054(6).prop_02  ' @0x66c
    var_seg6_0054(9).prop_02 = var_seg6_0054(5).prop_02  ' @0x68a
    var_seg6_0054(10).prop_02 = var_seg6_0054(4).prop_02  ' @0x6a8
    var_seg6_0054(11).prop_02 = var_seg6_0054(3).prop_02  ' @0x6c6
    For local_0096 = 2 To 7  ' @0x6e6
        var_seg6_00a2(local_0096).prop_02 = var_seg6_00a2(1).prop_02  ' @0x6fa
    Next local_0096  ' @0x718
    If (((global_0020.prop_08 <> 5715) Or (global_0020.prop_07 <> 9540))) Then  ' @0x724
    End If
    On Error GoTo @0x8a6  ' @0x752
    local_00a6 = FreeFile()  ' @0x758
    Call seg4_Proc0()  ' @0x762
    global_00aa = (global_00aa & "Lottopc.ini")  ' @0x76a
    Open global_00aa For mode_1 As #local_00a6  ' @0x78a
    Input #file, var_seg6_002c(0)  ' @0x79c
    For local_0096 = 1 To Val(var_seg6_002c(0))  ' @0x7b4
        Input #local_00a6, var_seg6_002c(local_0096)  ' @0x7d0
    Next local_0096  ' @0x7ec
    Close #local_00a6  ' @0x7f8
    For local_0096 = 1 To Val(var_seg6_002c(0))  ' @0x806
        Settings(local_0096).method_vt2c()  ' @0x822
        Settings(local_0096).prop_03 = Left$(var_seg6_002c(local_0096), 15)  ' @0x834
        If ((Len(var_seg6_002c(local_0096)) > 40)) Then  ' @0x85e
            local_variant_1 = Form2_Proc3(local_0096)
        End If
    Next local_0096  ' @0x894
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x8a0
    Close #local_00a6  ' @0x8ba
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Paint()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0072.prop_02 = -1  ' @0x8d0
End Sub

Sub Form_Resize()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_0020.prop_08 > 5715)) Then  ' @0x8e6
        global_0020.prop_08 = 5715
    End If
    If ((global_0020.prop_07 > 9540)) Then  ' @0x90a
        global_0020.prop_07 = 9540
    End If
End Sub

Sub Hotbiasmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg6_00ac = (Chr$(13) & Chr$(10))  ' @0x936
    global_00ae = "Biased Selections are not available in this"  ' @0x948
    global_00ae = ((global_00ae & global_00ac) & "Version.  Please see the Program Update Offer")  ' @0x982
    global_00ae = ((global_00ae & global_00ac) & "under the File Menu.")  ' @0x9ca
    MsgBox global_00ae, 0, "Lotto PC"  ' @0x9fa
    local_0072.prop_02 = -1  ' @0xa18
End Sub

Sub hotduemenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_0076 = "")) Then  ' @0xa2e
        MsgBox "No Lottery Record currently Loaded.", 48, "Lotto PC"  ' @0xa44
        var_seg6_00b2(3).prop_0f = 0  ' @0xa8c
    Else
        global_00b8.method_vt2c()  ' @0xaaa
        global_00b8.prop_2e = -1  ' @0xab2
        global_00b8.prop_09 = -1  ' @0xac0
        global_0020.prop_09 = 0  ' @0xace
    End If
End Sub

Sub InstructionsMenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00bc.method_vt2c()  ' @0xae4
    global_00bc.prop_09 = -1  ' @0xaec
    global_00bc.prop_2e = -1  ' @0xafa
    global_00bc.method_22(0)  ' @0xb08
End Sub

Sub LoadRECORDMenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00c0.method_vt2c()  ' @0xb30
    global_0020.prop_09 = 0  ' @0xb38
    global_00c0.prop_09 = -1  ' @0xb46
    global_00c0.prop_2e = -1  ' @0xb54
End Sub

Sub Manualentrymenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0020.prop_09 = 0  ' @0xb6a
    global_00c4.method_vt2c()  ' @0xb78
    global_00c4.prop_09 = -1  ' @0xb80
    global_00c4.prop_2e = -1  ' @0xb8e
End Sub

Sub Minusbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_00c6 = Val(local_0064.prop_00)  ' @0xba4
    If ((local_00c6 > 1)) Then  ' @0xbb8
        local_00c6 = (local_00c6 - 1)
    End If
    local_0064.prop_00 = local_00c6  ' @0xbd6
End Sub

Sub ModifyRecordmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_0076 = "")) Then  ' @0xbf0
        MsgBox "No Lottery Record currently Loaded.", 48, "Lotto PC"
    Else
        global_00cc.method_vt2c()  ' @0xc50
        global_00cc.prop_09 = -1  ' @0xc58
        global_00cc.prop_2e = -1  ' @0xc66
        global_0020.prop_09 = 0  ' @0xc74
    End If
End Sub

Sub OddsMenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00d0.method_vt2c()  ' @0xc8a
    global_00d0.prop_09 = -1  ' @0xc92
    global_00d0.prop_2e = -1  ' @0xca0
    global_0020.prop_09 = 0  ' @0xcae
End Sub

Sub OfferMenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg6_00d2 = (Chr$(13) & Chr$(10))  ' @0xcc4
    global_00d4 = "Lotto PC for Windows is a SHAREWARE Program."  ' @0xcd6
    global_00d4 = ((global_00d4 & global_00d2) & "Try it free for 30 days, after which you should")  ' @0xd12
    global_00d4 = ((global_00d4 & global_00d2) & "decide to register, or dispose of your copy.")  ' @0xd5c
    global_00d4 = (((global_00d4 & global_00d2) & global_00d2) & "Registered Owners will receive by Mail, the latest")  ' @0xda4
    global_00d4 = ((global_00d4 & global_00d2) & "version which includes Biased Selections based")  ' @0xdf8
    global_00d4 = ((global_00d4 & global_00d2) & "on actual Lottery data, Number Wheeling and more.")  ' @0xe42
    global_00d4 = ((global_00d4 & global_00d2) & "We are continuing to improve Lotto PC to provide")  ' @0xe8e
    global_00d4 = (((global_00d4 & global_00d2) & "a Fun and Productive program at a great price.") & global_00d2)  ' @0xeda
    global_00d4 = ((global_00d4 & global_00d2) & "please send $8.00 to....")  ' @0xf2a
    global_00d4 = (((global_00d4 & global_00d2) & Space$(25)) & "Conan L. Brown")  ' @0xf5e
    global_00d4 = (((global_00d4 & global_00d2) & Space$(25)) & "9424 S. 250 E.")  ' @0xf92
    global_00d4 = ((((global_00d4 & global_00d2) & Space$(25)) & "Hamlet, Indiana 46532") & global_00d2)  ' @0xfc6
    global_00d4 = ((global_00d4 & global_00d2) & "       specify disk type desired - 3.5 or 5.25HD")  ' @0x1006
    MsgBox global_00d4, 0, "Lotto PC Registration / Update Offer"  ' @0x1052
    local_0072.prop_02 = -1  ' @0x108c
End Sub

Sub Form2_Proc24()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_00d6 = Val(local_0040.prop_00)  ' @0x10a2
    local_00d8 = Val(local_003a.prop_00)  ' @0x10b6
    local_00da = Val(local_0034.prop_00)  ' @0x10ca
    If ((local_00d6 = 0)) Then  ' @0x10de
        local_00d8 = (local_00d8 + 1)
    End If
    If ((global_0044 = 1)) Then  ' @0x10f8
        local_00da = (local_00da - 1)
    End If
    For local_00dc = 1 To local_00da  ' @0x1112
        var_seg6_00e0(local_00dc) = (Int((dispatch_guess() * local_00d8)) + local_00d6)  ' partial @0x1128；DISPATCH_26_GUESS 身分推定（Tier B）
        If ((global_0048 = 1)) Then  ' @0x114e
            GoTo Label_11d0  ' 空 Then 本體（原 GoTo join）
        Else
            For local_00e6 = (local_00dc - 1) To 1 Step (-1)  ' @0x1160
                If ((var_seg6_00e0(local_00dc) = var_seg6_00e0(local_00e6))) Then  ' @0x1182
                    local_00dc = (local_00dc - 1)
                    local_00e6 = 1  ' @0x11b0
                    GoTo Label_11d0  ' 保留標籤：user_goto_or_exit_unknown；@0x11ba
                End If
            Next local_00e6  ' @0x11c0
        End If
    Next local_00dc  ' @0x11d0
    If ((local_00d6 = 0)) = False Then GoTo @0x11f4  ' 保留標籤：target_mid_stmt；@0x11dc
    local_00d8 = (local_00d8 - 1)
    local_00ea = 1  ' @0x11fc
    Label_120a:  ' 保留標籤（結構化證據不足）
    local_00ea = (local_00ea * 2)  ' @0x120a
    If ((local_00ea < local_00da)) Then  ' @0x121a
        GoTo Label_120a  ' 保留標籤：user_goto_or_exit_unknown
    End If
    Label_1234:  ' 保留標籤（結構化證據不足）
    local_00ea = Int(((local_00ea - 1) / 2))  ' @0x1234
    If ((local_00ea = 0)) Then  ' @0x124e
        GoTo Label_1336  ' 空 Then 本體（原 GoTo join）
    Else
        For local_00ee = 1 To (local_00da - local_00ea)  ' @0x1262
            local_00f2 = local_00ee  ' @0x127e
            Label_128c:  ' 保留標籤（結構化證據不足）
            local_00f6 = (local_00f2 + local_00ea)  ' @0x128c
            If ((var_seg6_00e0(local_00f6) < var_seg6_00e0(local_00f2))) Then  ' @0x129c
                local_00fa = var_seg6_00e0(local_00f2)
                var_seg6_00e0(local_00f2) = var_seg6_00e0(local_00f6)  ' @0x12ce
                var_seg6_00e0(local_00f6) = local_00fa  ' @0x12e8
                local_00f2 = (local_00f2 - local_00ea)  ' @0x12fc
                If ((local_00f2 > 0)) Then  ' @0x130c
                    GoTo Label_128c  ' 保留標籤：user_goto_or_exit_unknown
                End If
            End If
        Next local_00ee  ' @0x1320
        GoTo Label_1234  ' 保留標籤：user_goto_or_exit_unknown；@0x132c
    End If
    Label_1336:  ' 保留標籤（結構化證據不足）
    local_00dc = 1  ' @0x1336
    If ((global_0044 = 1)) Then  ' @0x1340
        local_00da = (local_00da + 1)
        var_seg6_00e0(local_00da) = (Int((dispatch_guess() * global_0046)) + 1#)  ' partial @0x135a；DISPATCH_26_GUESS 身分推定（Tier B）
    End If
End Sub

Sub PlusButton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_00fe = Val(local_0064.prop_00)  ' @0x1382
    If ((local_00fe < 15)) Then  ' @0x1396
        local_00fe = (local_00fe + 1)
    End If
    local_0064.prop_00 = local_00fe  ' @0x13b6
End Sub

Sub PrintButton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg6_00a2(1).prop_08 = 0)) Then  ' @0x13d0
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        If ((Val(var_seg6_0064) = 1#)) Then  ' @0x13ee
            local_0104.prop_03 = 100  ' @0x1402
        Else
            local_0104.prop_03 = 1100  ' @0x1418
        End If
        local_0104.prop_02 = -1  ' @0x142c
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form2_Proc27()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    Call SelectButton_Click()  ' @0x1442
End Sub

Sub Form2_Proc28()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
End Sub

Sub Printpagemenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0020.prop_04 = 0  ' @0x145a
    global_010a.prop_2e = -1  ' @0x146c
    global_010a.prop_09 = -1  ' @0x147a
    global_0020.prop_09 = 0  ' @0x1488
End Sub

Sub Ptimer_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Val(local_010e.prop_00) = 150)) Then  ' @0x149e
        global_0112 = Val(local_0064.prop_00)
    End If
    If ((global_0112 = Val(local_0064.prop_00))) Then  ' @0x14cc
        local_0104.prop_02 = 0
        global_0112 = 0  ' @0x14f4
    Else
        local_0114 = Val(local_0034.prop_00)  ' @0x1502
        Select Case local_0114  ' @0x1516；DUP_SELECT Select Case 頭（第二十二輪 D）
        GoTo Label_15b8  ' 保留標籤：user_goto_or_exit_unknown；@0x1522；Select dispatch 雙目標分支
        Select Case local_0114
        Case 3
            local_0118 = 11  ' @0x1534
        Case 4
            local_0118 = 8  ' @0x1552
        Case 5
            local_0118 = 6  ' @0x156e
        Case 6
            local_0118 = 5  ' @0x158a
        Case 7
            local_0118 = 3  ' @0x15a6
        End Select
        Label_15b8:  ' 保留標籤（結構化證據不足）
        global_011c = Space$(6)  ' @0x15b8
        For local_011e = 1 To local_0114  ' @0x15c4
            global_0122 = var_seg6_00e0(local_011e)  ' @0x15d8
            If ((Len(global_0122) = 1)) Then  ' @0x15ee
                global_0122 = (" " & var_seg6_00e0(local_011e))
            End If
            global_011c = ((global_011c & global_0122) & Space$(local_0118))  ' @0x1622
        Next local_011e  ' @0x163c
        global_010a.prop_01.method_2(global_011c)  ' @0x1648；method_2 推定 AddItem（Tier B 名稱）
        Call SelectButton_Click()  ' @0x1672
        local_010e.prop_00 = (Val(local_010e.prop_00) + 1#)  ' @0x167a
        global_0112 = (global_0112 + 1)  ' @0x169c
    End If
End Sub

Sub Form2_Proc31()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg6_00b2(1).prop_0f = 1  ' @0x16b2
    For local_0124 = 0 To Val(var_seg6_002c(0))  ' @0x16c6
        var_seg6_0028(local_0124).prop_04 = 0  ' @0x16e2
    Next local_0124  ' @0x16f6
    global_0020.prop_09 = 0  ' @0x1702
    global_012a.method_vt2c()  ' @0x1710
    global_012a.prop_2e = -1  ' @0x1718
    global_012a.prop_09 = -1  ' @0x1726
    For local_012c = 1 To 7  ' @0x1734
        Wball(local_012c).prop_08 = 0  ' @0x1748
    Next local_012c  ' @0x1760
End Sub

Sub Form2_Proc32()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_0130 = 1  ' @0x1774
    local_0134 = 0.527#  ' @0x177e
    local_0138 = 0.9977#  ' @0x1790
    Call Form2_Proc33(local_0130, local_0138, local_0134)  ' @0x17a2
    If (((global_0092.prop_02 = 9600) And (global_0092.prop_03 = 7000))) Then  ' @0x17b6
        For local_013c = 0 To 10  ' @0x17de
            var_seg6_009c(local_013c).prop_06 = (global_0020.prop_08 * 0.069#)  ' @0x17f2
            var_seg6_009c(local_013c).prop_05 = (global_0020.prop_07 * 0.05#)  ' @0x1818
            var_seg6_009c(local_013c).prop_04 = (global_0020.prop_08 * 0.142#)  ' @0x183e
            var_seg6_009c(local_013c).prop_03 = (global_0020.prop_07 * 0.832#)  ' @0x1864
        Next local_013c  ' @0x188a
        local_0142.prop_03 = QBColor(8)  ' @0x1896
        local_0148.prop_03 = QBColor(8)  ' @0x18a6
        local_014e.prop_03 = QBColor(8)  ' @0x18b6
        local_0154.prop_03 = QBColor(8)  ' @0x18c6
        local_015a.prop_03 = QBColor(8)  ' @0x18d6
        local_0160.prop_0f = QBColor(8)  ' @0x18e6
    Else
        For local_013c = 0 To 10  ' @0x18fc
            var_seg6_009c(local_013c).prop_06 = (global_0020.prop_08 * 0.069#)  ' @0x1910
            var_seg6_009c(local_013c).prop_05 = (global_0020.prop_07 * 0.047169811#)  ' @0x1936
            var_seg6_009c(local_013c).prop_04 = (global_0020.prop_08 * 0.145#)  ' @0x195c
            var_seg6_009c(local_013c).prop_03 = (global_0020.prop_07 * 0.832#)  ' @0x1982
        Next local_013c  ' @0x19a8
        For local_013c = 3 To 11  ' @0x19b4
            var_seg6_0054(local_013c).prop_0a = -1  ' @0x19ca
            var_seg6_0054(local_013c).prop_08 = 0  ' @0x19de
            var_seg6_0054(local_013c).prop_06 = (global_0020.prop_08 * 0.0973#)  ' @0x19f2
            var_seg6_0054(local_013c).prop_05 = (global_0020.prop_07 * 0.014675#)  ' @0x1a18
            var_seg6_0054(local_013c).prop_0a = 0  ' @0x1a3e
        Next local_013c  ' @0x1a52
    End If
End Sub

Sub Form2_Proc33(arg1 As Variant, arg2 As Variant, arg3 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    var_seg6_0172(1).prop_21 = -1  ' @0x1a6a
    var_seg6_0172(0).method_vt2c()  ' @0x1a7e
    var_seg6_0172(0).prop_21 = -1  ' @0x1a8c
    var_seg6_0172(local_0164).prop_21 = -1  ' @0x1aa0
    var_seg6_0172(0).prop_07 = var_seg6_0172(local_0164).prop_07  ' @0x1ab4
    var_seg6_0172(0).prop_08 = var_seg6_0172(local_0164).prop_08  ' @0x1ad2
    var_seg6_0172(0).prop_03 = var_seg6_0172(local_0164).prop_03  ' @0x1af0
    var_seg6_0172(0).prop_0a = 0  ' @0x1b0e
    var_seg6_0172(local_0164).prop_07 = (global_0020.prop_07 * local_0168)  ' @0x1b22
    var_seg6_0172(local_0164).prop_08 = (global_0020.prop_08 * local_016c)  ' @0x1b42
    var_seg6_0172(local_0164).prop_18 = (global_0020.prop_17 * local_0168)  ' @0x1b62
    var_seg6_0172(local_0164).prop_19 = (global_0020.prop_18 * local_016c)  ' @0x1b80
    var_seg6_0172(local_0164).prop_1a = 5  ' @0x1b9e
    var_seg6_0172(0).prop_1a = 5  ' @0x1bb2
    global_0020.prop_19 = 5  ' @0x1bc6
    var_seg6_0172(local_0164).prop_1a = 3  ' @0x1bd4
    var_seg6_0172(0).prop_1a = 3  ' @0x1be8
    local_0180 = CreateCompatibleDC(var_seg6_0172(0).prop_13)  ' @0x1bfc；間接呼叫 id2 模板命中 desc=0xc8
    local_0184 = SelectObject(local_0180, var_seg6_0172(0).prop_03)  ' @0x1c1e；間接呼叫 id2 模板命中 desc=0x100
    local_0188 = StretchBlt(var_seg6_0172(local_0164).prop_13, Int(var_seg6_0172(local_0164).prop_05), Int(var_seg6_0172(local_0164).prop_06), var_seg6_0172(local_0164).prop_18, var_seg6_0172(local_0164).prop_19, local_0180, 0, 0, var_seg6_0172(0).prop_18, var_seg6_0172(0).prop_19, var_seg6_0176)  ' @0x1c44；間接呼叫 id2 模板命中 desc=0x138
    local_0184 = SelectObject(local_0180, local_0184)  ' @0x1cd6；間接呼叫 id2 模板命中 desc=0x100
    local_0188 = DeleteDC(local_0180)  ' @0x1cf0；間接呼叫 id2 模板命中 desc=0x170
    var_seg6_0172(local_0164).method_4()  ' @0x1d06
    var_seg6_0172(local_0164).prop_1a = 1  ' @0x1d2a
    var_seg6_0172(0).prop_1a = 1  ' @0x1d3e
    global_0020.prop_19 = 1  ' @0x1d52
    var_seg6_0172(0).method_vt30()  ' @0x1d60；vtable offset 0x30 method，名稱未定
    var_seg6_0172(local_0164).prop_21 = 0  ' @0x1d6e
    For local_018c = 1 To 7  ' @0x1d82
        var_seg6_00a2(local_018c).prop_05 = (global_0020.prop_07 * 0.133647798#)  ' @0x1d96
        var_seg6_00a2(local_018c).prop_06 = (global_0020.prop_08 * 0.232189973#)  ' @0x1dbc
        var_seg6_00a2(local_018c).prop_04 = (global_0020.prop_08 * 0.5857519#)  ' @0x1de2
    Next local_018c  ' @0x1e08
    local_0160.prop_05 = (global_0020.prop_08 * 0.745822#)  ' @0x1e14
    local_0160.prop_07 = (global_0020.prop_08 * 0.108179#)  ' @0x1e34
    For local_018c = 1 To 5  ' @0x1e54
        var_seg6_00b2(local_018c).prop_06 = (var_seg6_0172(1).prop_08 * 0.15#)  ' @0x1e68
        var_seg6_00b2(local_018c).prop_05 = (var_seg6_0172(1).prop_07 * 0.051#)  ' @0x1e94
        var_seg6_00b2(local_018c).prop_03 = (var_seg6_0172(1).prop_07 * 0.027#)  ' @0x1ec0
    Next local_018c  ' @0x1eec
    var_seg6_00b2(1).prop_04 = (var_seg6_0172(1).prop_08 * 0.07#)  ' @0x1ef8
    var_seg6_00b2(2).prop_04 = (var_seg6_0172(1).prop_08 * 0.24#)  ' @0x1f24
    var_seg6_00b2(3).prop_04 = (var_seg6_0172(1).prop_08 * 0.405#)  ' @0x1f50
    var_seg6_00b2(4).prop_04 = (var_seg6_0172(1).prop_08 * 0.575#)  ' @0x1f7c
    var_seg6_00b2(5).prop_04 = (var_seg6_0172(1).prop_08 * 0.74#)  ' @0x1fa8
    End  ' @0x1fd4；END_STMT 渲染 End（handler 推測，第二十二輪 D）
    var_seg6_0172(1).prop_2e = "scaled"  ' @0x1fd8
End Sub

Sub SelectButton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0192.prop_02 = 0  ' @0x2002
    var_seg6_0172(1).method_4()  ' @0x2010
    global_0020.prop_0d = 13.5#  ' @0x2034
    local_0072.prop_02 = -1  ' @0x204a
    Call Form2_Proc24()  ' @0x2058
    Call seg4_Proc1()  ' @0x2060
    For local_0196 = 1 To 7  ' @0x2068
        var_seg6_00a2(local_0196).prop_08 = 0  ' @0x207c
    Next local_0196  ' @0x2090
    global_0020.method_4()  ' @0x209c
    For local_0196 = 1 To Val(local_0034.prop_00)  ' @0x20ba
        var_seg6_00a2(local_0196).prop_08 = -1  ' @0x20d8
    Next local_0196  ' @0x20ec
    local_0072.prop_02 = -1  ' @0x20f8
End Sub

Sub Settings_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    For local_019c = 0 To Val(var_seg6_002c(0))  ' @0x210e
        var_seg6_0028(local_019c).prop_04 = 0  ' @0x212a
    Next local_019c  ' @0x213e
    If ((local_019a = 0)) Then  ' @0x214a
        global_0020.prop_09 = 0  ' @0x2158
        global_012a.method_vt2c()  ' @0x2166
        global_012a.prop_2e = -1  ' @0x216e
        global_012a.prop_09 = -1  ' @0x217c
    Else
        local_variant_1 = Form2_Proc3(local_019a)  ' @0x2190
    End If
    For local_01a0 = 1 To 7  ' @0x21b0
        Wball(local_01a0).prop_08 = 0  ' @0x21c4
    Next local_01a0  ' @0x21dc
End Sub

Sub Form2_Proc36()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_01a6 = (global_01a4 + 340)  ' @0x21f0
    global_0020.prop_04 = QBColor(0)  ' @0x2200
    For local_01a8 = 1 To Val(local_0034.prop_00)  ' @0x2210
        global_0020.prop_13 = (local_01a6 + ((local_01a8 - 1) * global_01ac))  ' @0x222e
        If ((var_seg6_00e0(local_01a8) < 10)) Then  ' @0x2258
            global_0020.prop_13 = (global_0020.prop_13 + 50)
        End If
        global_0020.prop_14 = 3750  ' @0x2286
        If ((var_seg6_0172(1).prop_2e = "scaled")) Then  ' @0x2296
            global_0020.prop_14 = 3830
        End If
        global_0020.Print var_seg6_00e0(local_01a8)  ' @0x22cc
    Next local_01a8  ' @0x22e4
    var_seg6_0172(1).prop_04 = QBColor(12)  ' @0x22f0
    local_01ae = (Val(local_003a.prop_00) * Val(local_0034.prop_00))  ' @0x2308
    If ((global_0048 <> 1)) Then  ' @0x232a
        local_01ae = (Val(local_0034.prop_00) - local_01ae)
    End If
    For local_01a8 = 1 To Val(local_0034.prop_00)  ' @0x2352
        local_01b0 = (local_01b0 + var_seg6_00e0(local_01a8))  ' @0x2370
    Next local_01a8  ' @0x2388
    local_01b2 = Int((((local_01b0 / local_01ae) * single_const#) + 0.5#))  ' @0x2394
    If (local_01b2) = False Then GoTo @0x23ce  ' 保留標籤：target_mid_stmt；@0x23c0
    GoTo Label_24ee  ' 保留標籤：user_goto_or_exit_unknown；@0x23ca；Case Range 0 To 2；Select dispatch 雙目標分支
    Select Case local_01b2
    Case 0 To 2
        local_01b4 = 7780  ' @0x23dc
        local_01b8 = 2273  ' @0x23e8
    Case 3
        local_01b4 = 7980  ' @0x2404
        local_01b8 = 2032  ' @0x2410
    Case 4
        local_01b4 = 8182  ' @0x242c
        local_01b8 = 1795  ' @0x2438
    Case 5
        local_01b4 = 8372  ' @0x2454
        local_01b8 = 1727  ' @0x2460
    Case 6
        local_01b4 = 8572  ' @0x247c
        local_01b8 = 1795  ' @0x2488
    Case 7
        local_01b4 = 8750  ' @0x24a4
        local_01b8 = 2032  ' @0x24b0
    Case 8 To 10
        local_01b4 = 8960  ' @0x24ce
        local_01b8 = 2273  ' @0x24da
    End Select
    Label_24ee:  ' 保留標籤（結構化證據不足）
    var_seg6_0172(1).prop_14 = local_01b4  ' @0x24ee
    var_seg6_0172(1).prop_15 = local_01b8  ' @0x2502
    var_seg6_0172(1).Print "x"  ' @0x2516
    If ((global_0020.prop_09 = -1)) Then  ' @0x2532
        local_0192.prop_02 = -1
    End If
End Sub

Sub Showtimer_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg6_00a2(1).prop_08 = -1)) Then  ' @0x255a
    End If
    local_0072.prop_02 = 0  ' @0x257a
End Sub

Sub Timer1_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_01bc = Val(Left$(Time$(), 2))  ' @0x2590
    If ((local_01bc > 12)) Then  ' @0x25a2
        local_01bc = (local_01bc - 12)
    End If
    If ((local_01bc = 0)) Then  ' @0x25c4
        local_01bc = 12
    End If
    local_01c2.prop_00 = ((local_01bc & ":") & Mid$(Time$(), 4, 2))  ' @0x25de
    local_0072.prop_02 = -1  ' @0x260a
    local_01c6 = Val(Right$(Time$(), 1))  ' @0x2618
    If (((local_01c6 = 3) Or (local_01c6 = 4))) Then  ' @0x262a
        local_01ca = Int((3# * Rnd()))  ' @0x2646
        If ((local_005a.prop_02 = 0)) Then  ' @0x2656
            local_005a.prop_02 = -1
            Call Form2_Proc4(local_01ca)  ' @0x2676
        End If
    End If
End Sub

Sub Timer2_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg6_009c(global_0094).prop_08 = -1  ' @0x268e
    var_seg6_009c(global_01ce).prop_08 = 0  ' @0x26a4
    var_seg6_01ce = global_0094  ' @0x26ba
    global_0094 = (global_0094 + 1)  ' @0x26c4
    If ((global_0094 = 11)) Then  ' @0x26d2
        global_0094 = 1
    End If
End Sub

Sub Form2_Proc40()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
End Sub

Sub tool_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (local_01d0) = False Then GoTo @0x2706  ' 保留標籤：target_mid_stmt；@0x26f8
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x2702；Select dispatch 雙目標分支
    Select Case local_01d0
    Case 1
        var_seg6_00b2(1).prop_0f = 1  ' @0x2712
        For local_01d2 = 0 To Val(var_seg6_002c(0))  ' @0x2726
            var_seg6_0028(local_01d2).prop_04 = 0  ' @0x2742
        Next local_01d2  ' @0x2756
        global_0020.prop_09 = 0  ' @0x2762
        global_012a.method_vt2c()  ' @0x2770
        global_012a.prop_2e = -1  ' @0x2778
        global_012a.prop_09 = -1  ' @0x2786
        For local_01d6 = 1 To 7  ' @0x2794
            Wball(local_01d6).prop_08 = 0  ' @0x27a8
        Next local_01d6  ' @0x27c0
    Case 2
        var_seg6_00b2(2).prop_0f = 1  ' @0x27dc
        Call LoadRECORDMenu_Click()  ' @0x27f0
    Case Else
        Select Case LoadRECORDMenu_Click()
        Case 3
            var_seg6_00b2(3).prop_0f = 1  ' @0x2808
            Call hotduemenu_Click()  ' @0x281c
        Case Else
            Select Case hotduemenu_Click()
            Case 4
                var_seg6_00b2(4).prop_0f = 1  ' @0x2834
                Call WheelMenu_Click()  ' @0x2848
            Case Else
                Select Case WheelMenu_Click()
                Case 5
                    var_seg6_00b2(5).prop_0f = 1  ' @0x2860
                    Call Printpagemenu_Click()  ' @0x2874
                End Select
            End Select
        End Select
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub WheelMenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg6_01da = (Chr$(13) & Chr$(10))  ' @0x288c
    global_01dc = "Number Wheeling is not available in this"  ' @0x289e
    global_01dc = ((global_01dc & global_01da) & "Version.  Please see the Program Update Offer")  ' @0x28d6
    global_01dc = (((global_01dc & global_01da) & "under the File Menu.") & global_01da)  ' @0x291e
    global_01dc = (((global_01dc & global_01da) & Space$(33)) & "* Note *")  ' @0x2954
    global_01dc = ((global_01dc & global_01da) & "Many serious players consider the combination")  ' @0x2982
    global_01dc = ((global_01dc & global_01da) & "of Biased picks and Wheeling systems to be the")  ' @0x29ca
    global_01dc = ((global_01dc & global_01da) & "ultimate Lottery strategy, send for your update")  ' @0x2a14
    global_01dc = ((global_01dc & global_01da) & "today.")  ' @0x2a5e
    MsgBox global_01dc, 0, "Lotto PC"  ' @0x2a80
    var_seg6_00b2(4).prop_0f = 0  ' @0x2a9e
    local_0072.prop_02 = -1  ' @0x2ab2
End Sub

