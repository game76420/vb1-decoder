VERSION 5.00
Begin VB.Form Register
   BackColor       =   &H00C0C0C0&
   Caption         =   "Miller-Ware Registration Form"
   ControlBox      =   0   'False
   ForeColor       =   &H00FF0000&
   Height          =   6450
   Left            =   150
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   525
   Width           =   9195
   Begin SSFrame Frame3D1
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "U.S. Orders"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H00FF00FF&   ' [inferred VBX prop name]
      Height          =   1335
      Left            =   5520
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   25   ' [inferred VBX prop name]
      Top             =   0
      Width           =   3495
      Begin VB.Label Label17
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         Caption         =   "Send the completed registration form with your check or money order for $25.00 (US).  Add $3.00 for each printed manual.  Orders in Florida must include 6% sales tax. "
         ForeColor       =   &H000000FF&
         Height          =   975
         Left            =   120
         TabIndex        =   26
         Top             =   240
         Width           =   3255
      End
   End
   Begin VB.Label Label1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Name"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   9.75
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00FF0000&
      Height          =   255
      Left            =   120
      TabIndex        =   16
      Top             =   360
      Width           =   735
   End
   Begin VB.TextBox Text1
      ForeColor       =   &H000000FF&
      Height          =   375
      Left            =   960
      TabIndex        =   0
      Top             =   360
      Width           =   4335
   End
   Begin VB.Label Label6
      BackColor       =   &H00C0C0C0&
      Caption         =   "Company"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   9.75
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00FF0000&
      Height          =   375
      Left            =   120
      TabIndex        =   21
      Top             =   960
      Width           =   1215
   End
   Begin VB.TextBox Text7
      ForeColor       =   &H000000FF&
      Height          =   375
      Left            =   1440
      TabIndex        =   1
      Top             =   960
      Width           =   3855
   End
   Begin SSFrame Frame3D2
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "Non-U.S. Orders"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H00FF00FF&   ' [inferred VBX prop name]
      Height          =   1335
      Left            =   5520
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   27   ' [inferred VBX prop name]
      Top             =   1440
      Width           =   3495
      Begin VB.Label Label10
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         Caption         =   "Send the completed registration form with your check or money order (in US Dollars, drawn on a US Bank) for $30.00 (US).  Add $3.00 per printed manual.  "
         ForeColor       =   &H00FF0000&
         Height          =   975
         Left            =   120
         TabIndex        =   34
         Top             =   240
         Width           =   3255
      End
   End
   Begin VB.Label Label2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Address"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   9.75
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00FF0000&
      Height          =   375
      Left            =   120
      TabIndex        =   17
      Top             =   1560
      Width           =   1095
   End
   Begin VB.TextBox Text2
      ForeColor       =   &H000000FF&
      Height          =   375
      Left            =   1440
      TabIndex        =   2
      Top             =   1560
      Width           =   3855
   End
   Begin VB.TextBox Text3
      ForeColor       =   &H000000FF&
      Height          =   375
      Left            =   1440
      TabIndex        =   3
      Top             =   2160
      Width           =   3855
   End
   Begin VB.Label Label3
      BackColor       =   &H00C0C0C0&
      Caption         =   "City"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   9.75
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00FF0000&
      Height          =   375
      Left            =   120
      TabIndex        =   18
      Top             =   2760
      Width           =   495
   End
   Begin VB.TextBox Text4
      ForeColor       =   &H000000FF&
      Height          =   375
      Left            =   720
      TabIndex        =   4
      Top             =   2760
      Width           =   4575
   End
   Begin SSFrame Frame3D3
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "Remit to"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H00FF00FF&   ' [inferred VBX prop name]
      Height          =   1095
      Left            =   5520
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   28   ' [inferred VBX prop name]
      Top             =   2760
      Width           =   3495
      Begin VB.Label Label7
         BackColor       =   &H00C0C0C0&
         Caption         =   "Miller-Ware Development"
         Height          =   255
         Left            =   360
         TabIndex        =   29
         Top             =   240
         Width           =   2295
      End
      Begin VB.Label Label8
         BackColor       =   &H00C0C0C0&
         Caption         =   "11103 Aries Drive"
         Height          =   255
         Left            =   360
         TabIndex        =   30
         Top             =   480
         Width           =   1815
      End
      Begin VB.Label Label18
         BackColor       =   &H00C0C0C0&
         Caption         =   "Orlando, FL  32837-9181"
         Height          =   255
         Left            =   360
         TabIndex        =   31
         Top             =   720
         Width           =   2175
      End
   End
   Begin VB.Label Label4
      BackColor       =   &H00C0C0C0&
      Caption         =   "State"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   9.75
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00FF0000&
      Height          =   375
      Left            =   120
      TabIndex        =   19
      Top             =   3360
      Width           =   735
   End
   Begin VB.TextBox Text5
      ForeColor       =   &H000000FF&
      Height          =   375
      Left            =   960
      TabIndex        =   5
      Top             =   3360
      Width           =   1695
   End
   Begin VB.Label Label5
      BackColor       =   &H00C0C0C0&
      Caption         =   "Zip"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   9.75
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00FF0000&
      Height          =   375
      Left            =   2880
      TabIndex        =   20
      Top             =   3360
      Width           =   495
   End
   Begin VB.TextBox Text6
      ForeColor       =   &H000000FF&
      Height          =   375
      Left            =   3480
      TabIndex        =   6
      Top             =   3360
      Width           =   1815
   End
   Begin VB.Label Label13
      BackColor       =   &H00C0C0C0&
      Caption         =   "Country"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   9.75
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00FF0000&
      Height          =   255
      Left            =   120
      TabIndex        =   22
      Top             =   3960
      Width           =   975
   End
   Begin VB.TextBox Text8
      ForeColor       =   &H000000FF&
      Height          =   375
      Left            =   1200
      TabIndex        =   7
      Text            =   "USA"
      Top             =   3960
      Width           =   4095
   End
   Begin SSFrame Frame3D4
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "Additional Information"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H00FF00FF&   ' [inferred VBX prop name]
      Height          =   1335
      Left            =   5520
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   32   ' [inferred VBX prop name]
      Top             =   3960
      Width           =   3495
      Begin VB.Label Label9
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         Caption         =   "All orders are filled on HD 5.25"" diskettes unless 3.5"" are specified.  Site license and multiple copy registration information available upon request."
         ForeColor       =   &H0000C0C0&
         Height          =   975
         Left            =   120
         TabIndex        =   33
         Top             =   240
         Width           =   3255
      End
   End
   Begin SSFrame Frame3D5
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "Disk Size"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
      Height          =   615
      Left            =   120
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   35   ' [inferred VBX prop name]
      Top             =   4440
      Width           =   2535
      Begin SSOption Option3D1
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "5.25"""   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   255
         Left            =   360
         TabIndex        =   8   ' [inferred VBX prop name]
         Top             =   240
         Value           =   255   ' [inferred VBX prop name]
         Width           =   855
      End
      Begin SSOption Option3D2
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "3.5"""   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   255
         Left            =   1440
         TabIndex        =   9   ' [inferred VBX prop name]
         Top             =   240
         Value           =   0   ' [inferred VBX prop name]
         Width           =   735
      End
   End
   Begin SSFrame Frame3D6
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "Manual (add $3.00)"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
      Height          =   615
      Left            =   2880
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   36   ' [inferred VBX prop name]
      Top             =   4440
      Width           =   2415
      Begin SSOption Option3D4
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "No"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   255
         Left            =   360
         TabIndex        =   10   ' [inferred VBX prop name]
         Top             =   240
         Value           =   255   ' [inferred VBX prop name]
         Width           =   855
      End
      Begin SSOption Option3D3
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Yes"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   255
         Left            =   1440
         TabIndex        =   11   ' [inferred VBX prop name]
         Top             =   240
         Value           =   0   ' [inferred VBX prop name]
         Width           =   855
      End
   End
   Begin VB.Label Label15
      BackColor       =   &H00C0C0C0&
      Caption         =   "Where did you obtain your copy of ARCHIVER?"
      ForeColor       =   &H00FF0000&
      Height          =   255
      Left            =   120
      TabIndex        =   23
      Top             =   5160
      Width           =   4335
   End
   Begin VB.CommandButton Command1
      Caption         =   "&Print"
      Height          =   375
      Left            =   5520
      TabIndex        =   14
      Top             =   5400
      Width           =   1575
   End
   Begin VB.CommandButton Command2
      Cancel          =   -1   'True
      Caption         =   "&Cancel"
      Height          =   375
      Left            =   7440
      TabIndex        =   15
      Top             =   5400
      Width           =   1575
   End
   Begin VB.TextBox Text10
      ForeColor       =   &H000000FF&
      Height          =   285
      Left            =   120
      TabIndex        =   12
      Top             =   5520
      Width           =   5175
   End
   Begin VB.TextBox Text11
      ForeColor       =   &H000000FF&
      Height          =   495
      Left            =   1680
      MultiLine       =   -1   'True
      TabIndex        =   13
      Top             =   5880
      Width           =   7455
   End
   Begin VB.Label Label16
      BackColor       =   &H00C0C0C0&
      Caption         =   "Comments:"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   9.75
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00FF0000&
      Height          =   255
      Left            =   360
      TabIndex        =   24
      Top             =   6000
      Width           =   1215
   End
End
Attribute VB_Name = "Register"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Register] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Register] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Register] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Frame3D1] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Frame3D2] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Frame3D3] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D3] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Frame3D4] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D4] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Frame3D5] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D5] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Option3D1] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Option3D2] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Option3D2] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Frame3D6] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D6] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Option3D4] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D4] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Option3D3] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D3] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Option3D3] [unresolved prop id] prop_21 = 0 (raw value preserved)

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（Register） ===
    ' ENDPROC  ' @0d5c

Sub Command1_Click()  ' desc=5060
    ' PROCENTRY 參數描述子  ' @0d6f
    Screen.MousePointer = HOURGLASS  ' @0d7b
    printer.Print 30, "Miller-Ware Development"; ' Print（推測）  ' @0d8b
    printer.Print 33, "Registration Form"; ' Print（推測）  ' @0dbf
    printer.Print 32, "ARCHIVER for Windows"; ' Print（推測）  ' @0ded
    printer.Print 36, "Version:", VersionNo, ""; ' Print（推測）  ' @0e1d
    printer.Print 36 ' Print（推測）  ' @0e51
    printer.Print 32, Now, "dddd,mmmm dd, yyyy"; ' Print（推測）  ' @0e65
    printer.Print 38, Now, "h:mm:ss a/p"; ' Print（推測）  ' @0e97
    printer.Print 29, "-------------------------"; ' Print（推測）  ' @0ec3
    For x = 1 To 7  ' @0ef9
        Print printer ' Print（推測）  ' @0f09
    Next ' 本體跳回 @0f09  ' @0f15
    Text1.Text  ' @0f21
    Print printer ' Print（推測）  ' @0f4f
    Text7.Text  ' @0f5b
    Print printer ' Print（推測）  ' @0f89
    Text2.Text  ' @0f95
    Text3.Text  ' @0fc3
    Text4.Text  ' @0ff1
    Text6.Text  ' @101f
    Print printer ' Print（推測）  ' @1067
    Text8.Text  ' @1073
    For x = 1 To 3  ' @10a1
        Print printer ' Print（推測）  ' @10b1
    Next ' 本體跳回 @10b1  ' @10bd
    If (option3d1.value = TRUE) Then  ' @10cb
        printer.Print "5.25 HD diskette"; ' Print（推測）  ' @10e1
        GoTo @1133  ' @1105
    Else
    printer.Print "3.5 DD diskette"; ' Print（推測）  ' @110b
    ' End If/Else 標記（kind35）  ' @112f
    If (option3d3.value = TRUE) Then  ' @1135
        printer.Print "Include printed manual <== add $3.00 - see below"; ' Print（推測）  ' @114b
        GoTo @11bf  ' @118f
    Else
    printer.Print "No printed manual."; ' Print（推測）  ' @1195
    ' End If/Else 標記（kind35）  ' @11bb
    For x = 1 To 3  ' @11c1
        Print printer ' Print（推測）  ' @11d1
    Next ' 本體跳回 @11d1  ' @11dd
    printer.Print "Where did you obtain your copy of ARCHIVER? "; ' Print（推測）  ' @11e9
    Text10.Text  ' @1229
    For x = 1 To 3  ' @123d
        Print printer ' Print（推測）  ' @124d
    Next ' 本體跳回 @124d  ' @1259
    printer.Print "Comments:"; ' Print（推測）  ' @1265
    Text11.Text  ' @1283
    For x = 1 To 5  ' @1297
        Print printer ' Print（推測）  ' @12a7
    Next ' 本體跳回 @12a7  ' @12b3
    If (option3d3.value = TRUE) Then  ' @12bf
        NotFlorida = "$28.00  ($25.00 + $3.00 for printed manual)"  ' @12d5
        Florida = "$29.68  ($25.00 + $3.00 + $1.68 FL sales tax)"  ' @130f
        NotUS = "$33.00  ($25.00 + $3.00 + $5.00 shipping & handling)"  ' @134b
        GoTo @1419  ' @138d
    Else
    NotFlorida = "$25.00"  ' @1393
    Florida = "$26.50  ($25.00 + $1.50 FL sales tax)"  ' @13a7
    NotUS = "$30.00  ($25.00 + $5.00 shipping & handling)"  ' @13db
    ' End If/Else 標記（kind35）  ' @1415
    For x = 1 To 2  ' @1419
        Print printer ' Print（推測）  ' @1429
    Next ' 本體跳回 @1429  ' @1435
    Print printer ' Print（推測）  ' @1441
    printer.Print " Amount of your order if"; ' Print（推測）  ' @144d
    printer.Print "     US(Not Florida) = ", NotFlorida; ' Print（推測）  ' @1479
    printer.Print "     US (Florida)    = ", Florida; ' Print（推測）  ' @14ab
    printer.Print "     Outside US      = ", NotUS; ' Print（推測）  ' @14dd
    Print printer ' Print（推測）  ' @150f
    printer.Print " IMPORTANT:  ALL Florida orders MUST include 6% Sales tax."; ' Print（推測）  ' @151b
    Print printer ' Print（推測）  ' @1569
    Print printer ' Print（推測）  ' @1575
    printer.Print "        Please remit to:      Miller-Ware Development"; ' Print（推測）  ' @1581
    printer.Print "                              11103 Aries Drive"; ' Print（推測）  ' @15cb
    printer.Print "                              Orlando, FL  32837-9181"; ' Print（推測）  ' @160f
    Print printer ' Print（推測）  ' @1659
    printer.Print "                      ****   THANK YOU FOR YOUR ORDER!!   ****"; ' Print（推測）  ' @1665
    For x = 1 To 3  ' @16b7
        Print printer ' Print（推測）  ' @16c7
    Next ' 本體跳回 @16c7  ' @16d3
    printer.Print " *** Don't forget to include your check or money order!! **"; ' Print（推測）  ' @16df
    printer.Method_36() ' 方法碼推測  ' @172f
    printer.Method_34() ' 方法碼推測  ' @173f
    x = DoEvents()  ' @174f
    Screen.MousePointer = DEFAULT  ' @175f
    Register.Show/SetFocus ' 方法 kind24（推測）  ' @176f
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1777
End Sub

Sub Command2_Click()  ' desc=5106
    ' PROCENTRY 參數描述子  ' @178c
    Register.Show/SetFocus ' 方法 kind24（推測）  ' @1798
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @17a0
End Sub

Sub Form_Load()  ' desc=5152
    ' PROCENTRY 參數描述子  ' @17b5
    Screen.MousePointer = DEFAULT  ' @17c1
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @17d1
End Sub

