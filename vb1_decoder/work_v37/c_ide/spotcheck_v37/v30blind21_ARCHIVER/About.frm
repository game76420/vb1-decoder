VERSION 5.00
Begin VB.Form About
   Caption         =   "About"
   Height          =   4365
   Left            =   945
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   1230
   Width           =   7515
   Begin VB.Label Label1
      Alignment       =   2
      Caption         =   "ARCHIVER for Windows"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   12
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00FF0000&
      Height          =   255
      Left            =   1920
      TabIndex        =   0
      Top             =   120
      Width           =   3855
   End
   Begin VB.Label Label2
      Caption         =   "Version No:"
      Height          =   255
      Left            =   240
      TabIndex        =   3
      Top             =   600
      Width           =   1095
   End
   Begin VB.Label Label8
      Caption         =   ""
      ForeColor       =   &H000000FF&
      Height          =   255
      Left            =   1440
      TabIndex        =   9
      Top             =   600
      Width           =   1575
   End
   Begin VB.Label Label3
      Caption         =   "Registration Number:"
      Height          =   255
      Left            =   3480
      TabIndex        =   4
      Top             =   600
      Width           =   1935
   End
   Begin VB.Label Label9
      Caption         =   ""
      ForeColor       =   &H000000FF&
      Height          =   255
      Left            =   5520
      TabIndex        =   10
      Top             =   600
      Width           =   1935
   End
   Begin VB.Label Label4
      Alignment       =   2
      Caption         =   "(C)opyright 1989-1992"
      ForeColor       =   &H00008000&
      Height          =   255
      Left            =   1920
      TabIndex        =   5
      Top             =   3240
      Width           =   3855
   End
   Begin SSCommand Command3D1
      AutoSize        =   -1   'True   ' [inferred VBX prop name]
      BevelWidth      =   2   ' [inferred VBX prop name]
      Caption         =   ""   ' [inferred VBX prop name]
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   570
      Left            =   600
      Outline         =   255   ' [inferred VBX prop name]
      Picture         =   "About.frx":0000
      RoundedCorners  =   255   ' [inferred VBX prop name]
      TabIndex        =   1   ' [inferred VBX prop name]
      Top             =   3480
      Width           =   570
   End
   Begin VB.Label Label5
      Alignment       =   2
      Caption         =   "Miller-Ware Development"
      ForeColor       =   &H00008000&
      Height          =   255
      Left            =   1920
      TabIndex        =   6
      Top             =   3480
      Width           =   3855
   End
   Begin VB.CommandButton Command1
      Caption         =   "&OK"
      Height          =   495
      Left            =   6360
      TabIndex        =   2
      Top             =   3600
      Width           =   735
   End
   Begin VB.Label Label6
      Alignment       =   2
      Caption         =   "11103 Aries Drive, Orlando FL  32837-9181"
      ForeColor       =   &H00008000&
      Height          =   255
      Left            =   2040
      TabIndex        =   7
      Top             =   3720
      Width           =   3855
   End
   Begin VB.Label Label7
      Alignment       =   2
      Caption         =   "All Rights Reserved."
      Height          =   255
      Left            =   1920
      TabIndex        =   8
      Top             =   3960
      Width           =   3855
   End
End
Attribute VB_Name = "About"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [About] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [About] [no-picture] Icon sentinel len=-1 (not set at design time)
' [About] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command3D1] [VBX class SSCommand: requires the original .VBX; class name inferred from stream]
' [Command3D1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てAbout ===
    Const WF_STANDARD = 16  ' @0918
    Const WF_ENHANCED = 32  ' @0924
    Const KB_XT = 1  ' @0934
    Const KB_M24 = 2  ' @093e
    Const KB_AT = 3  ' @0948
    Const KB_Enhanced = 4  ' @0952
    Const KB_N1050 = 5  ' @095c
    Const KB_N9140 = 6  ' @0966
    ' ENDPROC  ' @0970

Sub Command1_Click()  ' desc=4170
    ' PROCENTRY 把计磞瓃  ' @0983
    About.Show/SetFocus ' よ猭 kind24崩代  ' @098f
    Screen.MousePointer = DEFAULT  ' @0997
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @09a7
End Sub

Sub Form_Load()  ' desc=4216
    ' PROCENTRY 把计磞瓃  ' @09bc
    Label8.caption = VersionNo  ' @09c8
    Label9.caption = RegistrationNo  ' @09d8
    Screen.MousePointer = DEFAULT  ' @09e8
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @09f8
End Sub

Sub Picture1_Click()  ' desc=4262
    ' PROCENTRY 把计磞瓃  ' @0a0d
    About.Show/SetFocus ' よ猭 kind24崩代  ' @0a19
    Screen.MousePointer = DEFAULT  ' @0a21
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0a31
End Sub

Sub Command3D1_Click()  ' desc=4308
    ' PROCENTRY 把计磞瓃  ' @0a46
    About.Show/SetFocus ' よ猭 kind24崩代  ' @0a52
    Screen.MousePointer = DEFAULT  ' @0a5a
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0a6a
End Sub

Sub Form_Paint()  ' desc=4354
    ' PROCENTRY 把计磞瓃  ' @0a7f
    About.Refresh ' 瓜穝崩代  ' @0a8b
    For x = 1 To 5  ' @0a97
        Print Me ' Print崩代  ' @0aa7
    Next ' セ砰铬 @0aa7  ' @0aaf
    Me.Print 20, "Windows Directory", WinDir(); ' Print崩代  ' @0abb
    Me.Print 20, "System Directory", SysDir(); ' Print崩代  ' @0aef
    Me.Print 20, "Program Name", EXEName(); ' Print崩代  ' @0b21
    Me.Print 20, "Windows Version", (WinVer() / 100), "##.00"; ' Print崩代  ' @0b4f
    Me.Print 20, "Mode" ' Print崩代  ' @0b9b
    Select Case Mode()  ' @0bbb
        Case WF_ENHANCED  ' @0bc9
            Me.Print "Enhanced"; ' Print崩代  ' @0bdb
        Case WF_STANDARD  ' @0bf3
            Me.Print "Standard"; ' Print崩代  ' @0c05
    End Select  ' @0c1d
    Me.Print 20, "CPU", (80000 + CPU()); ' Print崩代  ' @0c25
    Me.Print 20, "Math Chip" ' Print崩代  ' @0c59
    If MathChip() Then  ' @0c7d
        Me.Print "Yes"; ' Print崩代  ' @0c8b
        GoTo @0cbb  ' @0c9f
    Else
    Me.Print "No"; ' Print崩代  ' @0ca5
    ' End If/Else 夹癘kind35  ' @0cb7
    Me.Print 20, "Free Memory", (FreeMem() \ 1024), "KB"; ' Print崩代  ' @0cbb
    Me.Print 20, "Key Board Type" ' Print崩代  ' @0cff
    Select Case KBType()  ' @0d27
        Case KB_XT  ' @0d35
            Me.Print "IBM PC/XT, or compatible (83-key)"; ' Print崩代  ' @0d47
        Case KB_M24  ' @0d79
            Me.Print "Olivetti M24 'ICO' (102-key)"; ' Print崩代  ' @0d8b
        Case KB_AT  ' @0db7
            Me.Print "IBM AT or similar (84-key)"; ' Print崩代  ' @0dc9
        Case KB_Enhanced  ' @0df3
            Me.Print "IBM Enhanced (101- or 102-keys)"; ' Print崩代  ' @0e05
        Case KB_N1050  ' @0e35
            Me.Print "Nokia 1050 or similar"; ' Print崩代  ' @0e47
        Case KB_N9140  ' @0e6d
            Me.Print "Nokia 9140 or similar"; ' Print崩代  ' @0e7f
    End Select  ' @0ea5
    Me.Print 20, "Function Keys", FKeys(); ' Print崩代  ' @0ead
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0edf
End Sub

