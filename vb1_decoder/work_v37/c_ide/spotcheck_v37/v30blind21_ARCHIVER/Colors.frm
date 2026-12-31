VERSION 5.00
Begin VB.Form Colors
   BackColor       =   &H00C0C0C0&
   Caption         =   "Set Colors"
   BeginProperty Font
      Name            =   "Roman"
      Size            =   8.25
      Charset         =   0   ' [generated]
      Weight          =   700   ' [inferred from flag]
      Underline       =   0
      Italic          =   0
      Strikethrough   =   0
   EndProperty
   Height          =   3585
   Left            =   2070
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1770
   Width           =   5640
   Begin VB.Label Label1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Red"
      ForeColor       =   &H000000FF&
      Height          =   255
      Left            =   120
      TabIndex        =   7
      Top             =   240
      Width           =   615
   End
   Begin InstHScroll RedBar
      Height          =   255
      Left            =   840   ' [inferred: geometry from scan, prop slot absent]
      Top             =   240
      Width           =   4695
   End
   Begin VB.Label Label2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Green"
      ForeColor       =   &H0000FF00&
      Height          =   255
      Left            =   120
      TabIndex        =   8
      Top             =   720
      Width           =   615
   End
   Begin InstHScroll GreenBar
      Height          =   255
      Left            =   840   ' [inferred: geometry from scan, prop slot absent]
      Top             =   720
      Width           =   4695
   End
   Begin VB.Label Label3
      BackColor       =   &H00C0C0C0&
      Caption         =   "Blue"
      ForeColor       =   &H00FF0000&
      Height          =   255
      Left            =   120
      TabIndex        =   9
      Top             =   1200
      Width           =   615
   End
   Begin InstHScroll BlueBar
      Height          =   255
      Left            =   840   ' [inferred: geometry from scan, prop slot absent]
      Top             =   1200
      Width           =   4695
   End
   Begin VB.Label Label4
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Sample"
      Height          =   255
      Left            =   480
      TabIndex        =   10
      Top             =   1560
      Width           =   975
   End
   Begin VB.Frame Frame3
      Caption         =   ""
      Height          =   1575
      Left            =   120
      TabIndex        =   11
      Top             =   1920
      Width           =   1695
      Begin VB.Label Label6
         Alignment       =   2
         Caption         =   "TITLES"
         BeginProperty Font
            Name            =   "Times New Roman"
            Size            =   9.75
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   0
            Strikethrough   =   0
         EndProperty
         Height          =   255
         Left            =   360
         TabIndex        =   14
         Top             =   240
         Width           =   975
      End
      Begin VB.Frame Frame2
         Caption         =   "Headings"
         Height          =   975
         Left            =   120
         TabIndex        =   12
         Top             =   480
         Width           =   1455
         Begin VB.Label Label5
            Alignment       =   2
            Caption         =   "Foreground"
            Height          =   375
            Left            =   120
            TabIndex        =   13
            Top             =   360
            Width           =   1215
         End
      End
   End
   Begin SSFrame Frame3D1
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   ""   ' [inferred VBX prop name]
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   975
      Left            =   2040
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   15   ' [inferred VBX prop name]
      Top             =   1920
      Width           =   3495
      Begin SSOption ColorObject
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Foreground"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   0   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   3   ' [inferred VBX prop name]
         Top             =   240
         Value           =   255   ' [inferred VBX prop name]
         Width           =   1695
      End
      Begin SSOption ColorObject
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Background"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   1   ' [inferred VBX prop name]
         Left            =   2040
         TabIndex        =   16   ' [inferred VBX prop name]
         Top             =   240
         Value           =   0   ' [inferred VBX prop name]
         Width           =   1335
      End
      Begin SSOption ColorObject
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Headings"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   2   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   17   ' [inferred VBX prop name]
         Top             =   600
         Value           =   0   ' [inferred VBX prop name]
         Width           =   1695
      End
      Begin SSOption ColorObject
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Titles"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   3   ' [inferred VBX prop name]
         Left            =   2040
         TabIndex        =   18   ' [inferred VBX prop name]
         Top             =   600
         Value           =   0   ' [inferred VBX prop name]
         Width           =   1335
      End
   End
   Begin VB.CommandButton Command1
      Caption         =   "&OK"
      Default         =   -1   'True
      Height          =   495
      Left            =   2040
      TabIndex        =   4
      Top             =   3000
      Width           =   1095
   End
   Begin VB.CommandButton Command2
      Caption         =   "&Cancel"
      Height          =   495
      Left            =   3240
      TabIndex        =   5
      Top             =   3000
      Width           =   1095
   End
   Begin VB.CommandButton Command3
      Caption         =   "&Defaults"
      Height          =   495
      Left            =   4440
      TabIndex        =   6
      Top             =   3000
      Width           =   1095
   End
End
Attribute VB_Name = "Colors"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Colors] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Colors] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [RedBar] [VBX class InstHScroll: requires the original .VBX; class name inferred from stream]
' [RedBar] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [GreenBar] [VBX class InstHScroll: requires the original .VBX; class name inferred from stream]
' [GreenBar] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [BlueBar] [VBX class InstHScroll: requires the original .VBX; class name inferred from stream]
' [BlueBar] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Frame3D1] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ColorObject] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [ColorObject] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ColorObject] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [ColorObject] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ColorObject] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [ColorObject] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [ColorObject] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ColorObject] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [ColorObject] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [ColorObject] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ColorObject] [unresolved prop id] prop_21 = 0 (raw value preserved)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てColors ===
    Dim HourMouseX As Integer  ' @09c5
    Dim MinuteMouseX As Integer  ' @09d5
    Dim SecondMouseX As Integer  ' @09e5
    Dim item As Integer  ' @09f5
    Dim OldRed(4) As Integer  ' @0a05
    Dim OldGreen(4) As Integer  ' @0a1b
    Dim OldBlue(4) As Integer  ' @0a31
    ' ENDPROC  ' @0a47

Sub Command1_Click()  ' desc=4454
    ' PROCENTRY 把计磞瓃  ' @0a5a
    HourHandColor = HourHand  ' @0a66
    MinuteHandColor = MinuteHand  ' @0a70
    SecondHandColor = SecondHand  ' @0a7a
    Colors.Show/SetFocus ' よ猭 kind24崩代  ' @0a84
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0a8c
End Sub

Sub Command2_Click()  ' desc=4500
    ' PROCENTRY 把计磞瓃  ' @0aa1
    For x = 0 To 3  ' @0aad
        CRed(x) = OldRed(x)  ' @0abd
        CGreen(x) = OldGreen(x)  ' @0ad3
        CBlue(x) = OldBlue(x)  ' @0ae9
    Next ' セ砰铬 @0abd  ' @0aff
    Colors.Show/SetFocus ' よ猭 kind24崩代  ' @0b0b
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0b13
End Sub

Sub Picture1_MouseMove(Button, Shift, x, Y)  ' desc=4546
    ' PROCENTRY 把计磞瓃  ' @0b28
    HourMouseX = x  ' @0b54
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0b60
End Sub

Sub Picture2_MouseMove(Button, Shift, x, Y)  ' desc=4592
    ' PROCENTRY 把计磞瓃  ' @0b75
    MinuteMouseX = x  ' @0ba1
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0bad
End Sub

Sub Picture3_MouseMove(Button, Shift, x, Y)  ' desc=4638
    ' PROCENTRY 把计磞瓃  ' @0bc2
    SecondMouseX = x  ' @0bee
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0bfa
End Sub

Sub DoColor()  ' desc=4684
    ' PROCENTRY 把计磞瓃  ' @0c0f
    Label5.ForeColor = CRed(0)  ' @0c1d
    Frame3.BackColor = CRed(1)  ' @0c45
    Frame2.BackColor = CRed(1)  ' @0c6b
    Label6.BackColor = CRed(1)  ' @0c91
    Label5.BackColor = CRed(1)  ' @0cb7
    Frame2.ForeColor = CRed(2)  ' @0cdf
    Label6.ForeColor = CRed(3)  ' @0d07
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0d2d
End Sub

Sub Form_Load()  ' desc=4730
    ' PROCENTRY 把计磞瓃  ' @0d42
    For x = 0 To 3  ' @0d4e
        OldRed(x) = CRed(x)  ' @0d5e
        OldGreen(x) = CGreen(x)  ' @0d74
        OldBlue(x) = CBlue(x)  ' @0d8a
    Next ' セ砰铬 @0d5e  ' @0da0
    item = 0  ' @0dae
    RedBar.value = CRed(item)  ' @0db6
    GreenBar.value = CGreen(item)  ' @0dcc
    BlueBar.value = CBlue(item)  ' @0de2
    Screen.MousePointer = DEFAULT  ' @0df8
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0e08
End Sub

Sub Command3_Click()  ' desc=4776
    ' PROCENTRY 把计磞瓃  ' @0e1d
    CRed(0) = 255  ' @0e2b
    CGreen(0) = 255  ' @0e39
    CBlue(0) = 255  ' @0e47
    CRed(1) = 0  ' @0e59
    CGreen(1) = 128  ' @0e65
    CBlue(1) = 128  ' @0e73
    CRed(2) = 255  ' @0e85
    CGreen(2) = 255  ' @0e93
    CBlue(2) = 0  ' @0ea1
    CRed(3) = 0  ' @0eb1
    CGreen(3) = 255  ' @0ebd
    CBlue(3) = 255  ' @0ecb
    For item = 0 To 3  ' @0edb
        DoColor()  ' @0eeb
    Next ' セ砰铬 @0eeb  ' @0ef3
    item = 0  ' @0f01
    RedBar.value = CRed(item)  ' @0f09
    GreenBar.value = CGreen(item)  ' @0f1f
    BlueBar.value = CBlue(item)  ' @0f35
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0f4d
End Sub

Sub ColorObject_Click(Index, value)  ' desc=4822
    ' PROCENTRY 把计磞瓃  ' @0f62
    CRed(item) = RedBar.value  ' @0f80
    CGreen(item) = GreenBar.value  ' @0f96
    CBlue(item) = BlueBar.value  ' @0fac
    If (Index = 0) Then  ' @0fc4
        item = 0  ' @0fd2
    ElseIf (Index = 1) Then  ' @0fda
        item = 1  ' @0fec
    ElseIf (Index = 2) Then  ' @0ff4
        item = 2  ' @1006
    ElseIf (Index = 3) Then  ' @100e
        item = 3  ' @1020
        ' End If/Else 夹癘kind35  ' @1028
    RedBar.value = CRed(item)  ' @102e
    GreenBar.value = CGreen(item)  ' @1044
    BlueBar.value = CBlue(item)  ' @105a
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1072
End Sub

Sub RedBar_Changing()  ' desc=4868
    ' PROCENTRY 把计磞瓃  ' @1087
    CRed(item) = RedBar.value  ' @1093
    DoColor()  ' @10a9
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @10b1
End Sub

Sub GreenBar_Changing()  ' desc=4914
    ' PROCENTRY 把计磞瓃  ' @10c6
    CGreen(item) = GreenBar.value  ' @10d2
    DoColor()  ' @10e8
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @10f0
End Sub

Sub BlueBar_Changing()  ' desc=4960
    ' PROCENTRY 把计磞瓃  ' @1105
    CBlue(item) = BlueBar.value  ' @1111
    DoColor()  ' @1127
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @112f
End Sub

