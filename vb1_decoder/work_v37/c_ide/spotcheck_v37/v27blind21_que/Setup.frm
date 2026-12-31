VERSION 5.00
Begin VB.Form Setup
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "The Que Setup"
   ControlBox      =   0   'False
   Height          =   4035
   Left            =   1260
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1635
   Width           =   7485
   Begin VB.OptionButton WordOption
      BackColor       =   &H00C0C0C0&
      Caption         =   "Path for Microsoft &Word"
      Height          =   375
      Left            =   240
      TabIndex        =   6
      Top             =   120
      Value           =   -1   'True
      Width           =   2655
   End
   Begin VB.TextBox Text1
      Height          =   375
      Left            =   3000
      TabIndex        =   9
      TabStop         =   0   'False
      Top             =   120
      Width           =   4335
   End
   Begin VB.OptionButton ExcelOption
      BackColor       =   &H00C0C0C0&
      Caption         =   "Path For Microsoft &Excel"
      Height          =   375
      Left            =   240
      TabIndex        =   7
      Top             =   720
      Width           =   2655
   End
   Begin VB.TextBox Text2
      Height          =   375
      Left            =   3000
      TabIndex        =   10
      TabStop         =   0   'False
      Top             =   840
      Width           =   4335
   End
   Begin VB.Label Label1
      BackColor       =   &H00C0C0C0&
      Caption         =   "&Drive"
      Height          =   255
      Left            =   360
      TabIndex        =   0
      Top             =   1200
      Width           =   1215
   End
   Begin VB.Label Label3
      BackColor       =   &H00C0C0C0&
      Caption         =   "&Files"
      Height          =   255
      Left            =   2400
      TabIndex        =   4
      Top             =   1320
      Width           =   1215
   End
   Begin VB.DriveListBox Drive1
      Height          =   315
      Left            =   360
      TabIndex        =   1
      Top             =   1560
      Width           =   1815
   End
   Begin VB.FileListBox File1
      Height          =   2175
      Left            =   2400
      Pattern         =   "*.exe;*.com"
      TabIndex        =   5
      Top             =   1680
      Width           =   1575
   End
   Begin VB.PictureBox Picture1
      BackColor       =   &H00C0C0C0&
      BorderStyle     =   0
      Height          =   615
      Left            =   5640
      Picture         =   "Setup.frx":0000
      ScaleMode       =   1
      TabIndex        =   11
      Top             =   1680
      Width           =   615
   End
   Begin VB.Label Label2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Di&rectory"
      Height          =   255
      Left            =   360
      TabIndex        =   2
      Top             =   1920
      Width           =   1215
   End
   Begin VB.DirListBox Dir1
      Height          =   1575
      Left            =   360
      TabIndex        =   3
      Top             =   2280
      Width           =   1815
   End
   Begin VB.CommandButton Command1
      Caption         =   "&OK"
      Height          =   495
      Left            =   5880
      TabIndex        =   8
      Top             =   2640
      Width           =   1215
   End
   Begin VB.CommandButton ExitButton
      Caption         =   "E&xit"
      Height          =   495
      Left            =   5880
      TabIndex        =   12
      Top             =   3240
      Width           =   1215
   End
End
Attribute VB_Name = "Setup"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Setup] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Setup] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Setup] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てSetup ===
    ' ENDPROC  ' @0bef

Sub Drive1_Change()  ' desc=1670
    ' PROCENTRY 把计磞瓃  ' @0c00
    Dir1.Path = Drive1.Drive  ' @0c0c
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0c1e
End Sub

Sub Dir1_Change()  ' desc=1716
    ' PROCENTRY 把计磞瓃  ' @0c33
    File1.Path = Dir1.Path  ' @0c3f
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0c51
End Sub

Function MakePath()  ' desc=1762
    ' PROCENTRY 把计磞瓃  ' @0c66
    If (Right$(Dir1.Path, 1) = "\") Then  ' @0c74
        MakePath = (Dir1.Path + File1.list(ListIndex))  ' @0c98
        GoTo @0cf4  ' @0cba
    Else
    MakePath = ((Dir1.Path & "\") & File1.list(ListIndex))  ' @0cc0
    ' End If/Else 夹癘kind35  ' @0cf0
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0cf6
End Function

Sub File1_DblClick()  ' desc=1808
    ' PROCENTRY 把计磞瓃  ' @0d0b
    If (WordOption.Value = True) Then  ' @0d17
        If (Right$(Dir1.Path, 1) = "\") Then  ' @0d2d
            Text1.Text = (Dir1.Path + File1.FileName)  ' @0d51
            GoTo @0da5  ' @0d6d
    Else
        Text1.Text = ((Dir1.Path & "\") & File1.FileName)  ' @0d73
        ' End If/Else 夹癘kind35  ' @0da1
        ' End If/Else 夹癘kind35  ' @0da5
    If (ExcelOption.Value = True) Then  ' @0da9
        If (Right$(Dir1.Path, 1) = "\") Then  ' @0dbf
            Text2.Text = (Dir1.Path + File1.FileName)  ' @0de3
            GoTo @0e37  ' @0dff
    Else
        Text2.Text = ((Dir1.Path & "\") & File1.FileName)  ' @0e05
        ' End If/Else 夹癘kind35  ' @0e33
        ' End If/Else 夹癘kind35  ' @0e37
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0e3b
End Sub

Sub Command1_Click()  ' desc=1854
    ' PROCENTRY 把计磞瓃  ' @0e50
    If (Text1.Text <> "MSWordNotInstalled") Then  ' @0e5c
        On Error GoTo @0f8e ' 崩代  ' @0e88
        Open Text1.Text For mode1 As #1 ' Open崩代  ' @0e8e
        DoEvents  ' @0ea2
        ' End If/Else 夹癘kind35  ' @0eac
    If (Text2.Text <> "MSExcelNotInstalled") Then  ' @0eb0
        On Error GoTo @101e ' 崩代  ' @0ede
        Open Text2.Text For mode1 As #1 ' Open崩代  ' @0ee4
        DoEvents  ' @0ef8
        ' End If/Else 夹癘kind35  ' @0f02
    On Error GoTo 0 ' 崩代  ' @0f06
    Open "WIN.INI" For mode8 As #1 ' Open崩代  ' @0f0c
    Close/Input# 琿 ['1', '"[Que]"'] ' 郎痹瓃崩代  ' @0f26
    Text1.Text  ' @0f42
    Text2.Text  ' @0f58
    DoEvents  ' @0f6e
    Setup.Show/SetFocus ' よ猭 kind24崩代  ' @0f78
    Files_Box  ' @0f80
    Exit Sub  ' @0f88
    MsgBox((("Unable to locate Word for Windows on path " & Text1.Text) & " Please Reenter the path correctly."), 48)  ' @0f94
    On Error GoTo 0 ' 崩代  ' @1012
    Exit Sub  ' @1018
    MsgBox((("Unable to locate Excel for Windows on path " & Text2.Text) & " Please Reenter the path correctly."), 48)  ' @1024
    On Error GoTo 0 ' 崩代  ' @10a4
    Exit Sub  ' @10aa
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @10b2
End Sub

Sub Form_Load()  ' desc=1900
    ' PROCENTRY 把计磞瓃  ' @10c7
    If (Registered = False) Then Setup.caption = "The Que Setup - Unregistered Version"  ' @10d3
    Text1.Text = "MSWordNotInstalled"  ' @111b
    Text2.Text = "MSExcelNotInstalled"  ' @1141
    Text2.Enabled = False  ' @1169
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1179
End Sub

Sub WordOption_Click()  ' desc=1946
    ' PROCENTRY 把计磞瓃  ' @118e
    Text2.Enabled = False  ' @119a
    Text1.Enabled = True  ' @11aa
    Text1.Method_38() ' よ猭絏崩代  ' @11ba
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @11ca
End Sub

Sub ExcelOption_Click()  ' desc=1992
    ' PROCENTRY 把计磞瓃  ' @11df
    Text1.Enabled = False  ' @11eb
    Text2.Enabled = True  ' @11fb
    Text2.Method_38() ' よ猭絏崩代  ' @120b
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @121b
End Sub

Sub File1_KeyPress(KeyAscii)  ' desc=2038
    ' PROCENTRY 把计磞瓃  ' @1230
    If (KeyAscii = 13) Then File1_DblClick()  ' @1244
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @125a
End Sub

Sub Dir1_KeyPress(KeyAscii)  ' desc=2084
    ' PROCENTRY 把计磞瓃  ' @126f
    If (KeyAscii = 13) Then  ' @1283
        Dir1.Path = Dir1.list(Dir1.ListIndex)  ' @1293
        ' End If/Else 夹癘kind35  ' @12b1
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @12b5
End Sub

Sub Drive1_KeyPress(KeyAscii)  ' desc=2130
    ' PROCENTRY 把计磞瓃  ' @12ca
    If (KeyAscii = 13) Then  ' @12de
        Drive1.Drive = Drive1.list(Drive1.ListIndex)  ' @12ee
        ' End If/Else 夹癘kind35  ' @130c
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1310
End Sub

Sub ExitButton_Click()  ' desc=2176
    ' PROCENTRY 把计磞瓃  ' @1325
    End ' 1337 睲瞶铬锣崩代  ' @1331
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1335
End Sub

