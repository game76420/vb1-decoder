VERSION 5.00
Begin VB.Form LaunchPad
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   1
   Caption         =   "Launch Pad"
   Height          =   4785
   Icon            =   "LaunchPad.frx":0000
   Left            =   960
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   1455
   Width           =   7575
   Begin SSFrame Frame3D2
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "Program Add-Ins"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H000000FF&   ' [inferred VBX prop name]
      Height          =   3735
      Left            =   4800
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   10   ' [inferred VBX prop name]
      Top             =   0
      Width           =   2655
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   4
         Left            =   120
         TabIndex        =   15
         Top             =   240
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   5
         Left            =   1320
         TabIndex        =   16
         Top             =   240
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   6
         Left            =   120
         TabIndex        =   17
         Top             =   720
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   7
         Left            =   1320
         TabIndex        =   18
         Top             =   720
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   8
         Left            =   120
         TabIndex        =   19
         Top             =   1200
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   9
         Left            =   1320
         TabIndex        =   20
         Top             =   1200
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   10
         Left            =   120
         TabIndex        =   21
         Top             =   1680
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   11
         Left            =   1320
         TabIndex        =   22
         Top             =   1680
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   12
         Left            =   120
         TabIndex        =   23
         Top             =   2160
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   13
         Left            =   1320
         TabIndex        =   24
         Top             =   2160
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   14
         Left            =   120
         TabIndex        =   25
         Top             =   2640
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   15
         Left            =   1320
         TabIndex        =   26
         Top             =   2640
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   16
         Left            =   120
         TabIndex        =   27
         Top             =   3120
         Visible         =   0   'False
         Width           =   1215
      End
      Begin VB.CommandButton Command3D1
         Caption         =   ""
         Enabled         =   0   'False
         Height          =   495
         Index           =   17
         Left            =   1320
         TabIndex        =   28
         Top             =   3120
         Visible         =   0   'False
         Width           =   1215
      End
   End
   Begin VB.DriveListBox Drive1
      Height          =   315
      Left            =   120
      TabIndex        =   0
      Top             =   120
      Width           =   2295
   End
   Begin VB.FileListBox File1
      Height          =   2760
      Left            =   2520
      Pattern         =   "*.bat;*.exe;*.com;*.pif"
      TabIndex        =   2
      Top             =   120
      Width           =   2175
   End
   Begin VB.DirListBox Dir1
      Height          =   2295
      Left            =   120
      TabIndex        =   1
      Top             =   600
      Width           =   2295
   End
   Begin SSFrame Frame3D1
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "Run Mode"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H000000FF&   ' [inferred VBX prop name]
      Height          =   1215
      Left            =   120
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   3   ' [inferred VBX prop name]
      Top             =   3000
      Width           =   2295
      Begin SSOption Option1
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Normal"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   0   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   8   ' [inferred VBX prop name]
         Top             =   240
         Value           =   255   ' [inferred VBX prop name]
         Width           =   1695
      End
      Begin SSOption Option1
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Maximized"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   1   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   8   ' [inferred VBX prop name]
         Top             =   480
         Value           =   0   ' [inferred VBX prop name]
         Width           =   1695
      End
      Begin SSOption Option1
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Minimized"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   2   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   9   ' [inferred VBX prop name]
         Top             =   720
         Value           =   0   ' [inferred VBX prop name]
         Width           =   1695
      End
   End
   Begin VB.CommandButton Command3D1
      Caption         =   "&Run"
      Height          =   615
      Index           =   0
      Left            =   2520
      TabIndex        =   11
      Top             =   3000
      Width           =   1095
   End
   Begin VB.CommandButton Command3D1
      Caption         =   "E&xit"
      Height          =   615
      Index           =   1
      Left            =   3600
      TabIndex        =   12
      Top             =   3000
      Width           =   1095
   End
   Begin VB.CommandButton Command3D1
      Caption         =   "DOS &Shell"
      Height          =   615
      Index           =   2
      Left            =   2520
      TabIndex        =   13
      Top             =   3600
      Width           =   1095
   End
   Begin VB.CommandButton Command3D1
      Caption         =   "&New Add-in"
      Height          =   615
      Index           =   3
      Left            =   3600
      TabIndex        =   14
      Top             =   3600
      Width           =   1095
   End
   Begin SSCheck Check3D2
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "Delete Add-In"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
      Height          =   375
      Left            =   5400
      TabIndex        =   5   ' [inferred VBX prop name]
      Top             =   3840
      Value           =   0   ' [inferred VBX prop name]
      Width           =   1695
   End
   Begin VB.TextBox Text1
      ForeColor       =   &H000000FF&
      Height          =   375
      Left            =   1320
      TabIndex        =   4
      Top             =   4320
      Width           =   6135
   End
   Begin VB.Label Label1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Parameters"
      ForeColor       =   &H00FF0000&
      Height          =   255
      Left            =   120
      TabIndex        =   6
      Top             =   4440
      Width           =   1095
   End
End
Attribute VB_Name = "LaunchPad"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [LaunchPad] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [LaunchPad] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Frame3D2] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Frame3D1] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Option1] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Option1] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Option1] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option1] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Option1] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Check3D2] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [Check3D2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（LaunchPad） ===
    Dim ProgramName(14) As String  ' @0f0a
    Dim ProgramLocation(14) As String  ' @0f22
    Dim ProgramParam(14) As String  ' @0f3a
    Dim NumberPrograms As Integer  ' @0f52
    Dim Program As String  ' @0f62
    Dim mode As Integer  ' @0f72
    ' ENDPROC  ' @0f82

Sub Command3D1_Click(index)  ' desc=5252
    ' PROCENTRY 參數描述子  ' @0f95
    If (index = 0) Then  ' @0fa9
        If (Right$(Dir1.Path, 1) <> "\") Then  ' @0fb7
            Program = ((Dir1.Path & "\") & file1.filename)  ' @0fd9
            GoTo @1025  ' @1001
    Else
        Program = (Dir1.Path + file1.filename)  ' @1007
        ' End If/Else 標記（kind35）  ' @1021
        x = RuntimeFn_9(((Program & " ") & text1.text), mode)  ' @1025
    ElseIf (index = 1) Then  ' @1055
        If (NumberPrograms > 0) Then  ' @1067
            MainMenu.GoCommand.enabled = True  ' @1075
            GoTo @10a7  ' @1089
    Else
        MainMenu.GoCommand.enabled = False  ' @108f
        ' End If/Else 標記（kind35）  ' @10a3
        LaunchPad.Show/SetFocus ' 方法 kind24（推測）  ' @10a7
    ElseIf (index = 2) Then  ' @10af
        x = RuntimeFn_9("dosprmpt.pif", mode)  ' @10c1
    ElseIf (index = 3) Then  ' @10e9
        Add()  ' @10fb
    ElseIf ((index >= 4) And (check3D2.value = True)) Then  ' @1103
        Delete(index)  ' @1127
    ElseIf ((index >= 4) And (check3D2.value = False)) Then  ' @1139
        x = RuntimeFn_9(((ProgramLocation((index - 3)) & " ") & ProgramParam((index - 3))), mode)  ' @115d
        ' End If/Else 標記（kind35）  ' @119b
    x = DoEvents()  ' @119f
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @11af
End Sub

Sub Drive1_Change()  ' desc=5298
    ' PROCENTRY 參數描述子  ' @11c4
    On Error GoTo @11f8 ' 推測  ' @11d0
    Dir1.Path = Drive1.drive  ' @11d6
    On Error GoTo 0 ' 推測  ' @11e8
    Exit Sub  ' @11ee
    Action = FileErrors(Err)  ' @11fe
    Select Case Action  ' @1212
        Case 0  ' @121c
            Err = 0 ' 4a95 錯誤清理（推測）  ' @122c
        Case 1  ' @1230
            Resume Next ' 4a8f（推測）  ' @1240
        Case 2  ' @1244
            Exit Sub  ' @1254
        Case Else  ' @125a
            Err  ' @1262
    End Select  ' @1268
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1270
End Sub

Sub Dir1_Change()  ' desc=5344
    ' PROCENTRY 參數描述子  ' @1285
    file1.Path = Dir1.Path  ' @1291
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @12a3
End Sub

Sub Delete(index)  ' desc=5390
    ' PROCENTRY 參數描述子  ' @12b8
    On Error GoTo @1650 ' 推測  ' @12cc
    DeleteProgram = (index - 3)  ' @12d4
    FileNum = FreeFile  ' @12e4
    Open "programs.mwd" For mode2 As #FileNum ' Open（推測）  ' @12ec
    Input #1, (NumberPrograms - 1) ' Input#（推測）  ' @130a
    For x = 1 To NumberPrograms  ' @1326
        If (x <> DeleteProgram) Then  ' @1338
            Close/Input# 段 ['FileNum', 'ProgramLocation(x)'] ' 檔案敘述（推測）  ' @134a
            Close/Input# 段 ['FileNum', 'ProgramName(x)'] ' 檔案敘述（推測）  ' @1366
            Close/Input# 段 ['FileNum', 'ProgramParam(x)'] ' 檔案敘述（推測）  ' @1382
            ' End If/Else 標記（kind35）  ' @139e
    Next ' 本體跳回 @1338  ' @13a2
    DoEvents  ' @13ae
    For x = 1 To NumberPrograms  ' @13bc
        Command3D1((x + 3)).Caption = ""  ' @13ce
        Command3D1((x + 3)).Visible = False  ' @13ec
        Command3D1((x + 3)).enabled = False  ' @1406
    Next ' 本體跳回 @13ce  ' @1420
    FileNum = FreeFile  ' @1430
    Open "programs.mwd" For mode1 As #FileNum ' Open（推測）  ' @1438
    Print #1, NumberPrograms ' Print#（推測）  ' @1456
    If (NumberPrograms > 14) Then Exit Sub  ' @1468
    If (NumberPrograms = 0) Then ShellCaption(1) = ""  ' @147c
    If (NumberPrograms = 1) Then ShellCaption(2) = ""  ' @149a
    For x = 1 To NumberPrograms  ' @14b8
        Print #1, ProgramLocation(x) ' Print#（推測）  ' @14ca
        Print #1, ProgramName(x) ' Print#（推測）  ' @14e2
        Print #1, ProgramParam(x) ' Print#（推測）  ' @14fa
        If ((x = 1) Or (x = 2)) Then  ' @1512
            y = InStr(ProgramName(x), ".")  ' @152a
            If (y > 0) Then  ' @1548
                ProgramCaption = Left$(ProgramName(x), (y - 1))  ' @1556
                ShellCaption(x) = ProgramCaption  ' @1572
                ' End If/Else 標記（kind35）  ' @1584
            ShellLocation(x) = ProgramLocation(x)  ' @1588
            ' End If/Else 標記（kind35）  ' @159e
        Command3D1((x + 3)).Caption = ProgramName(x)  ' @15a2
        Command3D1((x + 3)).Visible = True  ' @15c2
        Command3D1((x + 3)).enabled = True  ' @15dc
    Next ' 本體跳回 @14ca  ' @15f6
    DoEvents  ' @1602
    x = DoEvents()  ' @160c
    text1.text = ""  ' @161c
    check3D2.value = False  ' @1630
    On Error GoTo 0 ' 推測  ' @1640
    Exit Sub  ' @1646
    Action = FileErrors(Err)  ' @1656
    Select Case Action  ' @166a
        Case 0  ' @1674
            Err = 0 ' 4a95 錯誤清理（推測）  ' @1684
        Case 1  ' @1688
            Resume Next ' 4a8f（推測）  ' @1698
        Case 2  ' @169c
            Exit Sub  ' @16ac
        Case Else  ' @16b2
            Err  ' @16ba
    End Select  ' @16c0
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @16c8
End Sub

Sub Add()  ' desc=5436
    ' PROCENTRY 參數描述子  ' @16dd
    On Error GoTo @1ac5 ' 推測  ' @16e9
    If (file1.filename = "") Then  ' @16f1
        Exit Sub  ' @170b
        GoTo @1aa5  ' @1711
    Else
    CheckName = Dir$("programs.mwd")  ' @1719
    If (Len(CheckName) <> 0) Then  ' @1735
        FileNum = FreeFile  ' @174b
        Open "programs.mwd" For mode1 As #FileNum ' Open（推測）  ' @1753
        Print #1, NumberPrograms ' Print#（推測）  ' @1771
        If (NumberPrograms >= 14) Then Exit Sub  ' @1783
        For x = 1 To NumberPrograms  ' @1797
            Print #1, ProgramLocation(x) ' Print#（推測）  ' @17a9
            Print #1, ProgramName(x) ' Print#（推測）  ' @17c1
            Print #1, ProgramParam(x) ' Print#（推測）  ' @17d9
    Next ' 本體跳回 @17a9  ' @17f1
        DoEvents  ' @17fd
        ' End If/Else 標記（kind35）  ' @1807
    x = DoEvents()  ' @180b
    NumberPrograms = (NumberPrograms + 1)  ' @181f
    If (Right$(Dir1.Path, 1) <> "\") Then  ' @182d
        ProgramLocation(NumberPrograms) = ((Dir1.Path & "\") & file1.filename)  ' @184f
        GoTo @18a7  ' @187d
    Else
    ProgramLocation(NumberPrograms) = (Dir1.Path + file1.filename)  ' @1883
    ' End If/Else 標記（kind35）  ' @18a3
    ProgramName(NumberPrograms) = file1.filename  ' @18a7
    ProgramParam(NumberPrograms) = text1.text  ' @18bd
    FileNum = FreeFile  ' @18d7
    Open "programs.mwd" For mode2 As #FileNum ' Open（推測）  ' @18df
    Input #1, NumberPrograms ' Input#（推測）  ' @18fd
    For x = 1 To NumberPrograms  ' @1915
        Close/Input# 段 ['FileNum', 'ProgramLocation(x)'] ' 檔案敘述（推測）  ' @1927
        Close/Input# 段 ['FileNum', 'ProgramName(x)'] ' 檔案敘述（推測）  ' @1943
        Close/Input# 段 ['FileNum', 'ProgramParam(x)'] ' 檔案敘述（推測）  ' @195f
        If ((x = 1) Or (x = 2)) Then  ' @197b
            ShellParam(x) = ProgramParam(x)  ' @1993
            ShellLocation(x) = ProgramLocation(x)  ' @19a9
            ShellName(x) = ProgramName(x)  ' @19bf
            y = InStr(ProgramName(x), ".")  ' @19d5
            If (y > 0) Then  ' @19f3
                ProgramCaption = Left$(ProgramName(x), (y - 1))  ' @1a01
                ShellCaption(x) = ProgramCaption  ' @1a1d
                ' End If/Else 標記（kind35）  ' @1a2f
                ' End If/Else 標記（kind35）  ' @1a33
        Command3D1((x + 3)).Caption = ProgramName(x)  ' @1a37
        Command3D1((x + 3)).Visible = True  ' @1a57
        Command3D1((x + 3)).enabled = True  ' @1a71
    Next ' 本體跳回 @1927  ' @1a8b
    DoEvents  ' @1a97
    ' End If/Else 標記（kind35）  ' @1aa1
    x = DoEvents()  ' @1aa5
    On Error GoTo 0 ' 推測  ' @1ab5
    Exit Sub  ' @1abb
    Action = FileErrors(Err)  ' @1acb
    Select Case Action  ' @1adf
        Case 0  ' @1ae9
            Err = 0 ' 4a95 錯誤清理（推測）  ' @1af9
        Case 1  ' @1afd
            Resume Next ' 4a8f（推測）  ' @1b0d
        Case 2  ' @1b11
            Exit Sub  ' @1b21
        Case Else  ' @1b27
            Err  ' @1b2f
    End Select  ' @1b35
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1b3d
End Sub

Sub Form_Load()  ' desc=5482
    ' PROCENTRY 參數描述子  ' @1b52
    On Error GoTo @1d1c ' 推測  ' @1b5e
    mode = 1  ' @1b64
    CheckName = Dir$("programs.mwd")  ' @1b6c
    If (Len(CheckName) <> 0) Then  ' @1b88
        FileNum = FreeFile  ' @1b9e
        Open "programs.mwd" For mode1 As #FileNum ' Open（推測）  ' @1ba6
        Print #1, NumberPrograms ' Print#（推測）  ' @1bc4
        For x = 1 To NumberPrograms  ' @1bd6
            Print #1, ProgramLocation(x) ' Print#（推測）  ' @1be8
            Print #1, ProgramName(x) ' Print#（推測）  ' @1c00
            Print #1, ProgramParam(x) ' Print#（推測）  ' @1c18
            If ((x = 1) Or (x = 2)) Then  ' @1c30
                ShellLocation(x) = ProgramLocation(x)  ' @1c48
                ShellName(x) = ProgramName(x)  ' @1c5e
                ShellParam(x) = ProgramParam(x)  ' @1c74
                ' End If/Else 標記（kind35）  ' @1c8a
            Command3D1((x + 3)).Caption = ProgramName(x)  ' @1c8e
            Command3D1((x + 3)).Visible = True  ' @1cae
            Command3D1((x + 3)).enabled = True  ' @1cc8
    Next ' 本體跳回 @1be8  ' @1ce2
        DoEvents  ' @1cee
        ' End If/Else 標記（kind35）  ' @1cf8
    x = DoEvents()  ' @1cfc
    On Error GoTo 0 ' 推測  ' @1d0c
    Exit Sub  ' @1d12
    Action = FileErrors(Err)  ' @1d22
    Select Case Action  ' @1d36
        Case 0  ' @1d40
            Err = 0 ' 4a95 錯誤清理（推測）  ' @1d50
        Case 1  ' @1d54
            Resume Next ' 4a8f（推測）  ' @1d64
        Case 2  ' @1d68
            Exit Sub  ' @1d78
        Case Else  ' @1d7e
            Err  ' @1d86
    End Select  ' @1d8c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1d94
End Sub

Sub Option3D1_Click(index, value)  ' desc=5528
    ' PROCENTRY 參數描述子  ' @1da9
    If (option1(1).value = True) Then  ' @1dc5
        mode = 1  ' @1ddf
    ElseIf (option1(2).value = True) Then  ' @1de7
        mode = 2  ' @1e05
    ElseIf (option1(3).value = True) Then  ' @1e0d
        mode = 3  ' @1e2b
        ' End If/Else 標記（kind35）  ' @1e33
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1e37
End Sub

Sub Option1_Click(index, value)  ' desc=5574
    ' PROCENTRY 參數描述子  ' @1e4c
    If (index = 0) Then  ' @1e68
        mode = 1  ' @1e76
    ElseIf (index = 1) Then  ' @1e7e
        mode = 4  ' @1e90
    ElseIf (index = 2) Then  ' @1e98
        mode = 7  ' @1eaa
        ' End If/Else 標記（kind35）  ' @1eb2
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1eb6
End Sub

Sub File1_Click()  ' desc=5620
    ' PROCENTRY 參數描述子  ' @1ecb
    If (file1.filename = "") Then  ' @1ed7
        Command3D1(0).enabled = False  ' @1ef1
        Command3D1(3).enabled = False  ' @1f05
        GoTo @1f4b  ' @1f19
    Else
    Command3D1(0).enabled = True  ' @1f1f
    Command3D1(3).enabled = True  ' @1f33
    ' End If/Else 標記（kind35）  ' @1f47
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1f4b
End Sub

Sub Form_Paint()  ' desc=5666
    ' PROCENTRY 參數描述子  ' @1f60
    If (file1.filename = "") Then  ' @1f6c
        Command3D1(0).enabled = False  ' @1f86
        Command3D1(3).enabled = False  ' @1f9a
        GoTo @1fe0  ' @1fae
    Else
    Command3D1(0).enabled = True  ' @1fb4
    Command3D1(3).enabled = True  ' @1fc8
    ' End If/Else 標記（kind35）  ' @1fdc
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1fe0
End Sub

