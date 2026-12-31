VERSION 5.00
Begin VB.Form MainMenu
   BackColor       =   &H00808000&
   Caption         =   "ARCHIVER for Windows"
   ForeColor       =   &H0000FFFF&
   Height          =   6810
   Icon            =   "MainMenu.frx":0000
   Left            =   15
   LinkTopic       =   "Form1"
   ScaleMode       =   2
   Top             =   345
   Width           =   9525
   WindowState     =   2
   Begin VB.CommandButton GoCommand
      Caption         =   "&Go"
      Enabled         =   0   'False
      Height          =   735
      Left            =   0
      MousePointer    =   10
      TabIndex        =   33
      Top             =   0
      Width           =   1095
   End
   Begin VB.CommandButton Command4
      Caption         =   "&Select All"
      Height          =   375
      Left            =   1080
      MousePointer    =   10
      TabIndex        =   34
      Top             =   0
      Width           =   1095
   End
   Begin VB.CommandButton Command6
      Caption         =   "&Launch"
      Height          =   735
      Left            =   2160
      MousePointer    =   10
      TabIndex        =   36
      Top             =   0
      Width           =   1095
   End
   Begin VB.CommandButton Command3D3
      Caption         =   ""
      Enabled         =   0   'False
      Height          =   375
      Left            =   3240
      MousePointer    =   10
      TabIndex        =   37
      Top             =   0
      Width           =   1095
   End
   Begin VB.CommandButton Command2
      Caption         =   "S&witches"
      Height          =   735
      Left            =   4320
      MousePointer    =   10
      TabIndex        =   39
      Top             =   0
      Width           =   1095
   End
   Begin VB.CommandButton Command1
      Caption         =   "Con&figure"
      Height          =   375
      Left            =   5400
      MousePointer    =   10
      TabIndex        =   40
      Top             =   0
      Width           =   1095
   End
   Begin VB.CommandButton QuitCommand
      Caption         =   "&Quit"
      Height          =   735
      Left            =   6480
      MousePointer    =   10
      TabIndex        =   42
      Top             =   0
      Width           =   1095
   End
   Begin VB.PictureBox Picture1
      Height          =   735
      Left            =   7560
      ScaleMode       =   1
      TabIndex        =   32
      Top             =   0
      Width           =   2055
      Begin VB.Label Label1
         Alignment       =   2
         BackColor       =   &H00FFFF00&
         Caption         =   "(C)opyright 1989-1992 Miller-Ware Development"
         ForeColor       =   &H00800000&
         Height          =   735
         Left            =   0
         MousePointer    =   12
         TabIndex        =   32
         Top             =   0
         Width           =   2055
      End
   End
   Begin VB.CommandButton Command5
      Caption         =   "&Clear All"
      Height          =   375
      Left            =   1080
      MousePointer    =   10
      TabIndex        =   35
      Top             =   360
      Width           =   1095
   End
   Begin VB.CommandButton Command3D4
      Caption         =   ""
      Enabled         =   0   'False
      Height          =   375
      Left            =   3240
      MousePointer    =   10
      TabIndex        =   38
      Top             =   360
      Width           =   1095
   End
   Begin VB.CommandButton Command3D1
      Caption         =   "&About"
      Height          =   375
      Left            =   5400
      MousePointer    =   10
      TabIndex        =   41
      Top             =   360
      Width           =   1095
   End
   Begin VB.Frame Frame6
      BackColor       =   &H00808000&
      Caption         =   "Source"
      ForeColor       =   &H0000FFFF&
      Height          =   3855
      Left            =   120
      TabIndex        =   25
      Top             =   840
      Width           =   4335
      Begin VB.DriveListBox Drive1
         BackColor       =   &H00808000&
         ForeColor       =   &H00FFFFFF&
         Height          =   315
         Left            =   120
         TabIndex        =   0
         Top             =   240
         Width           =   2295
      End
      Begin VB.FileListBox File1
         BackColor       =   &H00808000&
         ForeColor       =   &H00FFFFFF&
         Height          =   3540
         Left            =   2520
         TabIndex        =   2
         Top             =   240
         Width           =   1695
      End
      Begin VB.DirListBox Dir1
         BackColor       =   &H00808000&
         ForeColor       =   &H00FFFFFF&
         Height          =   3015
         Left            =   120
         TabIndex        =   1
         Top             =   720
         Width           =   2295
      End
   End
   Begin VB.Frame Frame7
      BackColor       =   &H00808000&
      Caption         =   "Target"
      ForeColor       =   &H0000FFFF&
      Height          =   3855
      Left            =   4680
      TabIndex        =   26
      Top             =   840
      Width           =   2535
      Begin VB.DriveListBox Drive2
         BackColor       =   &H00808000&
         ForeColor       =   &H00FFFFFF&
         Height          =   315
         Left            =   120
         TabIndex        =   3
         Top             =   240
         Width           =   2295
      End
      Begin VB.DirListBox Dir2
         BackColor       =   &H00808000&
         ForeColor       =   &H00FFFFFF&
         Height          =   3015
         Left            =   120
         TabIndex        =   4
         Top             =   720
         Width           =   2295
      End
   End
   Begin VB.Frame Frame1
      BackColor       =   &H00808000&
      Caption         =   "Procedure"
      ForeColor       =   &H0000FFFF&
      Height          =   4575
      Left            =   7440
      TabIndex        =   5
      Top             =   840
      Width           =   2055
      Begin VB.OptionButton Procedure
         BackColor       =   &H00808000&
         Caption         =   "Archive"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Index           =   0
         Left            =   120
         TabIndex        =   255
         Top             =   240
         Value           =   -1   'True
         Width           =   1215
      End
      Begin VB.OptionButton Procedure
         BackColor       =   &H00808000&
         Caption         =   "Un-Archive"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Index           =   1
         Left            =   120
         TabIndex        =   7
         Top             =   600
         Width           =   1335
      End
      Begin VB.OptionButton Procedure
         BackColor       =   &H00808000&
         Caption         =   "Un-Archive Select"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Index           =   7
         Left            =   120
         TabIndex        =   11
         Top             =   960
         Width           =   1815
      End
      Begin VB.OptionButton Procedure
         BackColor       =   &H00808000&
         Caption         =   "Archive Info"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Index           =   2
         Left            =   120
         TabIndex        =   12
         Top             =   1320
         Width           =   1815
      End
      Begin VB.OptionButton Procedure
         BackColor       =   &H00808000&
         Caption         =   "View/Print"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Index           =   3
         Left            =   120
         TabIndex        =   13
         Top             =   1680
         Width           =   1815
      End
      Begin VB.OptionButton Procedure
         BackColor       =   &H00808000&
         Caption         =   "Convert Format"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Index           =   4
         Left            =   120
         TabIndex        =   14
         Top             =   2040
         Width           =   1815
      End
      Begin VB.OptionButton Procedure
         BackColor       =   &H00808000&
         Caption         =   "Self-Extracting"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Index           =   5
         Left            =   120
         TabIndex        =   15
         Top             =   2400
         Width           =   1815
      End
      Begin VB.OptionButton Procedure
         BackColor       =   &H00808000&
         Caption         =   "Comments"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Index           =   6
         Left            =   120
         TabIndex        =   16
         Top             =   2760
         Width           =   1815
      End
      Begin VB.OptionButton Procedure
         BackColor       =   &H00808000&
         Caption         =   "Delete File"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Index           =   8
         Left            =   120
         TabIndex        =   17
         Top             =   3120
         Width           =   1815
      End
      Begin VB.OptionButton Procedure
         BackColor       =   &H00808000&
         Caption         =   "Freshen Files"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Index           =   9
         Left            =   120
         TabIndex        =   18
         Top             =   3480
         Width           =   1815
      End
      Begin VB.OptionButton Procedure
         BackColor       =   &H00808000&
         Caption         =   "Test Archive"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Index           =   10
         Left            =   120
         TabIndex        =   19
         Top             =   3840
         Width           =   1815
      End
      Begin VB.OptionButton Procedure
         BackColor       =   &H00808000&
         Caption         =   "Fix Archive"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Index           =   11
         Left            =   120
         TabIndex        =   44
         Top             =   4200
         Width           =   1815
      End
   End
   Begin VB.ListBox Selected
      BackColor       =   &H00808000&
      ForeColor       =   &H00FFFFFF&
      Height          =   1395
      Left            =   120
      Sorted          =   -1   'True
      TabIndex        =   6
      Top             =   4800
      Width           =   7095
   End
   Begin VB.ComboBox Method
      BackColor       =   &H00808000&
      ForeColor       =   &H00FFFFFF&
      Height          =   300
      Left            =   7440
      Style           =   2
      TabIndex        =   8
      Text            =   ""
      Top             =   5520
      Width           =   2055
   End
   Begin VB.Frame Frame4
      BackColor       =   &H00808000&
      Caption         =   "AutoScan"
      Enabled         =   0   'False
      ForeColor       =   &H0000FFFF&
      Height          =   975
      Left            =   7440
      TabIndex        =   9
      Top             =   5880
      Width           =   2055
      Begin VB.CheckBox VirusOpt1
         BackColor       =   &H00808000&
         Caption         =   "McAfee Scan"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   20
         Top             =   240
         Width           =   1815
      End
      Begin VB.CheckBox VirusOpt2
         BackColor       =   &H00808000&
         Caption         =   "VIRx Scan"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   21
         Top             =   600
         Width           =   1815
      End
   End
   Begin VB.Frame Frame2
      BackColor       =   &H00808000&
      Caption         =   "Files Selected"
      ForeColor       =   &H0000FFFF&
      Height          =   615
      Left            =   120
      Top             =   6240
      Width           =   1935
      Begin VB.Label Label8
         BackColor       =   &H00808000&
         Caption         =   "Label8"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   22
         Top             =   240
         Width           =   1695
      End
   End
   Begin VB.Frame Frame3
      BackColor       =   &H00808000&
      Caption         =   "Bytes Selected"
      ForeColor       =   &H0000FFFF&
      Height          =   615
      Left            =   2280
      Top             =   6240
      Width           =   2175
      Begin VB.Label Label9
         BackColor       =   &H00808000&
         Caption         =   "Label9"
         ForeColor       =   &H00FFFFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   23
         Top             =   240
         Width           =   1815
      End
   End
   Begin VB.Frame Frame5
      BackColor       =   &H00808000&
      Caption         =   "File Mask"
      ForeColor       =   &H0000FFFF&
      Height          =   615
      Left            =   4680
      TabIndex        =   10
      Top             =   6240
      Width           =   2535
      Begin VB.TextBox Text1
         BackColor       =   &H00808000&
         BorderStyle     =   0
         ForeColor       =   &H00FFFFFF&
         Height          =   285
         Left            =   120
         TabIndex        =   24
         Text            =   "*.*"
         Top             =   240
         Width           =   2295
      End
   End
End
Attribute VB_Name = "MainMenu"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [MainMenu] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [MainMenu] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

Declare Function GetFocus Lib "User" () As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
' [declare unresolved] Declare Function SendMessage Lib "User" (ByVal ? As Integer, ByVal ViewerShell As Integer, ByVal GetSystemDirectory As Integer, ByVal ? As Long) As Integer

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（MainMenu） ===
    Dim count As Integer  ' @22db
    ' Declare 記錄（見 Declare 清單）  ' @22eb
    ' Declare 記錄（見 Declare 清單）  ' @22fd
    Const WM_USER = 1024  ' @232f
    Const LB_RESETCONTENT = (WM_USER + 5)  ' @233b
    ' ENDPROC  ' @234b

Sub Form_Load()  ' desc=166
    ' PROCENTRY 參數描述子  ' @235e
    RegistrationNo = "Un-Registered"  ' @236a
    VersionNo = "2.10"  ' @2386
    vers = VersionNo  ' @239a
    method.Method_4("PKZIP") ' 方法碼推測  ' @23a6
    method.Method_4("LHA") ' 方法碼推測  ' @23c6
    method.Method_4("ARJ") ' 方法碼推測  ' @23e4
    ShellInfo()  ' @2404
    Command3d3.caption = ShellCaption(1)  ' @240c
    Command3d4.caption = ShellCaption(2)  ' @2420
    label8.caption = selected.listcount  ' @2436
    label9.caption = selected.listcount  ' @2460
    ZipSwitchOptions = " "  ' @248a
    LhaSwitchOptions = " a "  ' @249a
    ArjSwitchOptions = " a "  ' @24ac
    method.ListIndex = 0  ' @24be
    GoCommand.Enabled = FALSE  ' @24cc
    procedure(0).value = (-1)  ' @24dc
    label8.caption = "0"  ' @24f0
    Introduction.Show(1)  ' @2506
    ExistConfig()  ' @2518
    Check_Files()  ' @2520
    If (ConfigFile = FALSE) Then  ' @2528
        NoConfig()  ' @2538
        Screen.MousePointer = HOURGLASS  ' @2540
        Configure.Show(1)  ' @2550
        ' End If/Else 標記（kind35）  ' @2562
    Screen.MousePointer = DEFAULT  ' @2568
    x = DoEvents()  ' @2578
    DoEvents  ' @2588
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @258e
End Sub

Sub QuitCommand_Click()  ' desc=212
    ' PROCENTRY 參數描述子  ' @25a3
    On Error GoTo @265b ' 推測  ' @25af
    DoEvents  ' @25b5
    FileNum = FreeFile  ' @25bd
    Open "temp.dat" For mode2 As #FileNum ' Open（推測）  ' @25c5
    DoEvents  ' @25df
    FileNum = FreeFile  ' @25eb
    Open "arch.bat" For mode2 As #FileNum ' Open（推測）  ' @25f3
    DoEvents  ' @260d
    FileNum = FreeFile  ' @2619
    Open "detail.bat" For mode2 As #FileNum ' Open（推測）  ' @2621
    DoEvents  ' @263d
    End ' 1337 清理跳轉（推測）  ' @2647
    On Error GoTo 0 ' 推測  ' @264b
    Exit Sub  ' @2651
    Action = FileErrors(Err)  ' @2661
    Select Case Action  ' @2675
        Case 0  ' @267f
            Err = 0 ' 4a95 錯誤清理（推測）  ' @268f
        Case 1  ' @2693
            Resume Next ' 4a8f（推測）  ' @26a3
        Case 2  ' @26a7
            Exit Sub  ' @26b7
        Case Else  ' @26bd
            Err  ' @26c5
    End Select  ' @26cb
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @26d3
End Sub

Sub AboutCommand_Click()  ' desc=258
    ' PROCENTRY 參數描述子  ' @26e8
    Screen.MousePointer = HOURGLASS  ' @26f4
    About.Show(1)  ' @2704
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2716
End Sub

Sub Drive1_Change()  ' desc=304
    ' PROCENTRY 參數描述子  ' @272b
    On Error GoTo @2763 ' 推測  ' @2737
    Dir1.Path = drive1.drive  ' @273d
    On Error GoTo 0 ' 推測  ' @2753
    Exit Sub  ' @2759
    Action = FileErrors(Err)  ' @2769
    Select Case Action  ' @277d
        Case 0  ' @2787
            Err = 0 ' 4a95 錯誤清理（推測）  ' @2797
        Case 1  ' @279b
            Resume Next ' 4a8f（推測）  ' @27ab
        Case 2  ' @27af
            Exit Sub  ' @27bf
        Case Else  ' @27c5
            Err  ' @27cd
    End Select  ' @27d3
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @27db
End Sub

Sub Drive2_Change()  ' desc=350
    ' PROCENTRY 參數描述子  ' @27f0
    On Error GoTo @2828 ' 推測  ' @27fc
    dir2.Path = drive2.drive  ' @2802
    On Error GoTo 0 ' 推測  ' @2818
    Exit Sub  ' @281e
    Action = FileErrors(Err)  ' @282e
    Select Case Action  ' @2842
        Case 0  ' @284c
            Err = 0 ' 4a95 錯誤清理（推測）  ' @285c
        Case 1  ' @2860
            Resume Next ' 4a8f（推測）  ' @2870
        Case 2  ' @2874
            Exit Sub  ' @2884
        Case Else  ' @288a
            Err  ' @2892
    End Select  ' @2898
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @28a0
End Sub

Sub Dir1_Change()  ' desc=396
    ' PROCENTRY 參數描述子  ' @28b5
    File1.Path = Dir1.Path  ' @28c1
    File1.Method_38() ' 方法碼推測  ' @28d3
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @28e3
End Sub

Sub File1_Click()  ' desc=442
    ' PROCENTRY 參數描述子  ' @28f8
    On Error GoTo @2ae4 ' 推測  ' @2904
    FileNum = FreeFile  ' @290a
    If (Right$(Dir1.Path, 1) <> "\") Then  ' @2912
        Open ((Dir1.Path & "\") & File1.FileName) For mode1 As #FileNum ' Open（推測）  ' @2934
        FileLength  ' @2962
        DoEvents  ' @2970
        selected.Method_4(((Dir1.Path & "\") & File1.FileName)) ' 方法碼推測  ' @297c
        BytesSelected = (BytesSelected + FileLength)  ' @29b0
        GoTo @2a42  ' @29c4
    Else
    Open (Dir1.Path + File1.FileName) For mode1 As #FileNum ' Open（推測）  ' @29ca
    FileLength  ' @29ea
    DoEvents  ' @29f8
    selected.Method_4((Dir1.Path + File1.FileName)) ' 方法碼推測  ' @2a04
    BytesSelected = (BytesSelected + FileLength)  ' @2a2a
    Label_2a3e:
    ' End If/Else 標記（kind35）  ' @2a3e
    label8.caption = selected.listcount  ' @2a48
    label9.caption = BytesSelected  ' @2a72
    If (selected.listcount > 0) Then  ' @2a98
        GoCommand.Enabled = TRUE  ' @2aac
        GoTo @2ad6  ' @2abc
    Else
    GoCommand.Enabled = FALSE  ' @2ac2
    ' End If/Else 標記（kind35）  ' @2ad2
    On Error GoTo 0 ' 推測  ' @2ad6
    Exit Sub  ' @2ade
    file = ((Dir1.Path & "\") & File1.list(x))  ' @2aea
    FileSelectError()  ' @2b18
    GoTo @2a42  ' @2b20
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2b26
End Sub

Sub Selected_Click()  ' desc=488
    ' PROCENTRY 參數描述子  ' @2b3b
    On Error GoTo @2c59 ' 推測  ' @2b47
    FileNum = FreeFile  ' @2b4d
    Open selected.text For mode1 As #FileNum ' Open（推測）  ' @2b55
    FileLength  ' @2b6b
    DoEvents  ' @2b79
    BytesSelected = (BytesSelected - FileLength)  ' @2b85
    selected.Method_6(selected.ListIndex) ' 方法碼推測  ' @2b9b
    label8.caption = selected.listcount  ' @2bb5
    label9.caption = BytesSelected  ' @2bdf
    If (selected.listcount > 0) Then  ' @2c0b
        GoCommand.Enabled = TRUE  ' @2c1f
        GoTo @2c49  ' @2c2f
    Else
    GoCommand.Enabled = FALSE  ' @2c35
    ' End If/Else 標記（kind35）  ' @2c45
    On Error GoTo 0 ' 推測  ' @2c49
    Exit Sub  ' @2c4f
    FileSelectError()  ' @2c5f
    Err = 0 ' 4a95 錯誤清理（推測）  ' @2c67
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2c6b
End Sub

Sub TgtFile_KeyPress(KeyAscii)  ' desc=534
    ' PROCENTRY 參數描述子  ' @2c80
    C = Chr$(KeyAscii)  ' @2c94
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2ca0
End Sub

Sub VirusOpt1_Click()  ' desc=580
    ' PROCENTRY 參數描述子  ' @2cb5
    If (virusopt1.value = 1) Then  ' @2cc1
        virusopt2.value = 0  ' @2cd5
        VirusSwitch = 1  ' @2ce3
        GoTo @2cfd  ' @2ceb
    Else
    VirusSwitch = 0  ' @2cf1
    ' End If/Else 標記（kind35）  ' @2cf9
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2cfd
End Sub

Sub VirusOpt2_Click()  ' desc=626
    ' PROCENTRY 參數描述子  ' @2d12
    If (virusopt2.value = 1) Then  ' @2d1e
        virusopt1.value = 0  ' @2d32
        VirusSwitch = 2  ' @2d40
        GoTo @2d5a  ' @2d48
    Else
    VirusSwitch = 0  ' @2d4e
    ' End If/Else 標記（kind35）  ' @2d56
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2d5a
End Sub

Sub Method_Click()  ' desc=672
    ' PROCENTRY 參數描述子  ' @2d6f
    MethodNo = method.ListIndex  ' @2d7b
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2d8b
End Sub

Sub Check_Files()  ' desc=718
    ' PROCENTRY 參數描述子  ' @2da0
    On Error GoTo @2ef2 ' 推測  ' @2dac
    CheckName = Dir$("temp.dat")  ' @2db4
    If (Len(CheckName) <> 0) Then  ' @2dcc
        FileNum = FreeFile  ' @2de0
        Open "temp.dat" For mode2 As #FileNum ' Open（推測）  ' @2de8
        DoEvents  ' @2e02
        ' End If/Else 標記（kind35）  ' @2e0c
    CheckName = Dir$("arch.bat")  ' @2e12
    If (Len(CheckName) <> 0) Then  ' @2e2a
        FileNum = FreeFile  ' @2e3e
        Open "arch.bat" For mode2 As #FileNum ' Open（推測）  ' @2e46
        DoEvents  ' @2e60
        ' End If/Else 標記（kind35）  ' @2e6a
    CheckName = Dir$("detail.bat")  ' @2e70
    If (Len(CheckName) <> 0) Then  ' @2e8a
        FileNum = FreeFile  ' @2e9e
        Open "detail.bat" For mode2 As #FileNum ' Open（推測）  ' @2ea6
        DoEvents  ' @2ec2
        ' End If/Else 標記（kind35）  ' @2ecc
    x = DoEvents()  ' @2ed2
    On Error GoTo 0 ' 推測  ' @2ee2
    Exit Sub  ' @2ee8
    Action = FileErrors(Err)  ' @2ef8
    Select Case Action  ' @2f0c
        Case 0  ' @2f16
            Err = 0 ' 4a95 錯誤清理（推測）  ' @2f26
        Case 1  ' @2f2a
            Resume Next ' 4a8f（推測）  ' @2f3a
        Case 2  ' @2f3e
            Exit Sub  ' @2f4e
        Case Else  ' @2f54
            Err  ' @2f5c
    End Select  ' @2f62
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2f6a
End Sub

Sub Command1_Click()  ' desc=764
    ' PROCENTRY 參數描述子  ' @2f7f
    Screen.MousePointer = HOURGLASS  ' @2f8b
    Configure.Show(1)  ' @2f9b
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2fad
End Sub

Sub Command2_Click()  ' desc=810
    ' PROCENTRY 參數描述子  ' @2fc2
    Switches.Show(1)  ' @2fce
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2fe0
End Sub

Sub Command3_Click()  ' desc=856
    ' PROCENTRY 參數描述子  ' @2ff5
    If (ShellName(2) > "") Then  ' @3001
        x = RuntimeFn_9(((ShellLocation(2) & " ") & ShellParam(2)), 1)  ' @3019
        ' End If/Else 標記（kind35）  ' @3049
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @304d
End Sub

Sub Archive()  ' desc=902
    ' PROCENTRY 參數描述子  ' @3062
    On Error GoTo @332c ' 推測  ' @3070
    FileNum = FreeFile  ' @307a
    Open "temp.dat" For mode2 As #FileNum ' Open（推測）  ' @3082
    For count = 1 To selected.listcount  ' @309c
        selected.list((count - 1))  ' @30b4
    Next ' 本體跳回 @30b4  ' @30d6
    DoEvents  ' @30e2
    x = DoEvents()  ' @30ec
    If (method.ListIndex = 0) Then  ' @30fe
        If (PkzipFile = FALSE) Then  ' @3112
            file = "PKZIP.EXE"  ' @3122
            NoFile()  ' @313a
            Exit Sub  ' @3142
            GoTo @31a4  ' @3148
    Else
        CheckEncryption()  ' @314e
        a = ((((((PkzipLocation & " ") & ZipSwitchOptions) & Target) & TargetFileName) & " ") & "@temp.dat")  ' @3158
        ' End If/Else 標記（kind35）  ' @31a0
    ElseIf (method.ListIndex = 1) Then  ' @31a4
        If (Lhafile = FALSE) Then  ' @31bc
            file = "LHA.EXE"  ' @31cc
            NoFile()  ' @31e2
            GoTo @3230  ' @31ea
    Else
        a = (((((LhaLocation & LhaSwitchOptions) & Target) & TargetFileName) & " ") & "@temp.dat")  ' @31f0
        ' End If/Else 標記（kind35）  ' @322c
    ElseIf (method.ListIndex = 2) Then  ' @3230
        If (Arjfile = FALSE) Then  ' @3248
            file = "ARJ.EXE"  ' @3258
            NoFile()  ' @326e
            GoTo @32c4  ' @3276
    Else
        CheckEncryption()  ' @327c
        a = (((((ArjLocation & ArjSwitchOptions) & Target) & TargetFileName) & " ") & "!temp.dat")  ' @3284
        ' End If/Else 標記（kind35）  ' @32c0
        ' End If/Else 標記（kind35）  ' @32c6
    FileNum = FreeFile  ' @32ca
    Open "arch.bat" For mode2 As #FileNum ' Open（推測）  ' @32d2
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @32ec
    DoEvents  ' @3300
    x = DoEvents()  ' @330c
    On Error GoTo 0 ' 推測  ' @331c
    Exit Sub  ' @3322
    Action = FileErrors(Err)  ' @3332
    Select Case Action  ' @3346
        Case 0  ' @3350
            Err = 0 ' 4a95 錯誤清理（推測）  ' @3360
        Case 1  ' @3364
            Resume Next ' 4a8f（推測）  ' @3374
        Case 2  ' @3378
            Exit Sub  ' @3388
        Case Else  ' @338e
            Err  ' @3396
    End Select  ' @339c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @33a4
End Sub

Sub NoFile()  ' desc=948
    ' PROCENTRY 參數描述子  ' @33b9
    CancelFlag = TRUE  ' @33c5
    Msg = (("The file " & file) & " can not be found.  ")  ' @33cf
    Msg = (Msg & "Because of this, ARCHIVER is unable ")  ' @340b
    Msg = (Msg & "to the complete the procedure attempted.  ")  ' @3443
    Msg = (Msg & "Please verify your configuration.")  ' @3481
    MsgBox(Msg, 32, "Where's the File?")  ' @34b7
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @34e7
End Sub

Sub Unarchive()  ' desc=994
    ' PROCENTRY 參數描述子  ' @34fc
    On Error GoTo @38b2 ' 推測  ' @3508
    If (Right$(selected.list((count - 1)), 3) = "zip") Then  ' @3510
        If (Pkunzipfile = FALSE) Then  ' @353e
            file = "PKUNZIP.EXE"  ' @354e
            NoFile()  ' @3568
            GoTo @35be  ' @3570
    Else
        a = (((((PkunzipLocation & " ") & UnZipSwitchOptions) & selected.list((count - 1))) & " ") & Target)  ' @3576
        ' End If/Else 標記（kind35）  ' @35ba
    ElseIf (Right$(selected.list((count - 1)), 3) = "lzh") Then  ' @35be
        If (Lhafile = FALSE) Then  ' @35f0
            file = "LHA.EXE"  ' @3600
            NoFile()  ' @3616
            GoTo @3668  ' @361e
    Else
        a = ((((LhaLocation & " e ") & selected.list((count - 1))) & " ") & Target)  ' @3624
        ' End If/Else 標記（kind35）  ' @3664
    ElseIf (Right$(selected.list((count - 1)), 3) = "arj") Then  ' @3668
        If (Arjfile = FALSE) Then  ' @369a
            file = "ARJ.EXE"  ' @36aa
            NoFile()  ' @36c0
            GoTo @3700  ' @36c8
    Else
        a = ((ArjLocation & " e ") & selected.list((count - 1)))  ' @36ce
        ' End If/Else 標記（kind35）  ' @36fc
    ElseIf (Right$(selected.list((count - 1)), 3) = "arc") Then  ' @3700
        If (Arcefile = FALSE) Then  ' @3732
            file = "ARCE.COM"  ' @3742
            NoFile()  ' @3758
            GoTo @37a8  ' @3760
    Else
        a = ((((ArceLocation & " ") & selected.list((count - 1))) & " ") & Target)  ' @3766
        ' End If/Else 標記（kind35）  ' @37a4
    ElseIf (Right$(selected.list((count - 1)), 3) = "zoo") Then  ' @37a8
        If (ZooFile = FALSE) Then  ' @37da
            file = "ZOO.EXE"  ' @37ea
            NoFile()  ' @3800
            GoTo @384a  ' @3808
    Else
        ZooFileNotice = TRUE  ' @380e
        a = ((ZooLocation & " x ") & selected.list((count - 1)))  ' @3818
        ' End If/Else 標記（kind35）  ' @3846
        ' End If/Else 標記（kind35）  ' @384a
    FileNum = FreeFile  ' @3852
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @385a
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @3874
    DoEvents  ' @3888
    x = DoEvents()  ' @3892
    On Error GoTo 0 ' 推測  ' @38a2
    Exit Sub  ' @38a8
    Action = FileErrors(Err)  ' @38b8
    Select Case Action  ' @38cc
        Case 0  ' @38d6
            Err = 0 ' 4a95 錯誤清理（推測）  ' @38e6
        Case 1  ' @38ea
            Resume Next ' 4a8f（推測）  ' @38fa
        Case 2  ' @38fe
            Exit Sub  ' @390e
        Case Else  ' @3914
            Err  ' @391c
    End Select  ' @3922
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @392a
End Sub

Sub Convert()  ' desc=1040
    ' PROCENTRY 參數描述子  ' @393f
    On Error GoTo @4179 ' 推測  ' @394d
    SelectedFile = selected.list((count - 1))  ' @3953
    ConvertFormatForm.Show(1)  ' @396d
    If ((Right$(selected.list((count - 1)), 3) = "zip") And (ConvertToMethod = 0)) Then  ' @3983
        CancelFlag = TRUE  ' @39bb
    ElseIf ((Right$(selected.list((count - 1)), 3) = "lzh") And (ConvertToMethod = 1)) Then  ' @39c5
        CancelFlag = TRUE  ' @3a01
    ElseIf ((Right$(selected.list((count - 1)), 3) = "arj") And (ConvertToMethod = 2)) Then  ' @3a0b
        CancelFlag = TRUE  ' @3a47
        ' End If/Else 標記（kind35）  ' @3a51
    If ((CovertToMethod = 0#) And (Pkunzipfile = FALSE)) Then  ' @3a57
        file = "PKUNZIP.EXE"  ' @3a71
        NoFile()  ' @3a8b
        ' End If/Else 標記（kind35）  ' @3a93
    If (CancelFlag = TRUE) Then Exit Sub  ' @3a9b
    If (Right$(selected.list((count - 1)), 3) = "zip") Then  ' @3ab3
        If (Pkunzipfile = FALSE) Then  ' @3ae1
            file = "PKUNZIP.EXE"  ' @3af1
            NoFile()  ' @3b0b
            GoTo @3b59  ' @3b13
    Else
        a = (((PkunzipLocation & " ") & selected.list((count - 1))) & " work\")  ' @3b19
        ' End If/Else 標記（kind35）  ' @3b55
    ElseIf (Right$(selected.list((count - 1)), 3) = "lzh") Then  ' @3b5b
        If (Lhafile = FALSE) Then  ' @3b8d
            file = "LHA.EXE"  ' @3b9d
            NoFile()  ' @3bb3
            GoTo @3c03  ' @3bbb
    Else
        a = (((LhaLocation & " e ") & selected.list((count - 1))) & " work\")  ' @3bc1
        ' End If/Else 標記（kind35）  ' @3bff
    ElseIf (Right$(selected.list((count - 1)), 3) = "arj") Then  ' @3c05
        If (Arjfile = FALSE) Then  ' @3c37
            file = "ARJ.EXE"  ' @3c47
            NoFile()  ' @3c5d
            GoTo @3cad  ' @3c65
    Else
        a = (((ArjLocation & " e ") & selected.list((count - 1))) & " work\")  ' @3c6b
        ' End If/Else 標記（kind35）  ' @3ca9
    ElseIf (Right$(selected.list((count - 1)), 3) = "arc") Then  ' @3caf
        If (Arcefile = FALSE) Then  ' @3ce1
            file = "ARCE.COM"  ' @3cf1
            NoFile()  ' @3d07
            GoTo @3d55  ' @3d0f
    Else
        a = (((ArceLocation & " ") & selected.list((count - 1))) & " work\")  ' @3d15
        ' End If/Else 標記（kind35）  ' @3d51
        ' End If/Else 標記（kind35）  ' @3d55
    If (CancelFlag = TRUE) Then Exit Sub  ' @3d5b
    FileNum = FreeFile  ' @3d73
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @3d7b
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @3d95
    DoEvents  ' @3da9
    x = DoEvents()  ' @3db5
    FileNameLength = (Len(selected.list((count - 1))) - 4)  ' @3dc9
    TargetFileName = Left$(selected.list((count - 1)), FileNameLength)  ' @3ded
    For x = FileNameLength To 1 Step (-1)  ' @3e11
        TargetFileName = Right$(TargetFileName, x)  ' @3e29
        If ((InStr(TargetFileName, "/") = 0) And (InStr(TargetFileName, "\") = 0)) Then Exit For  ' @3e3b
    Next ' 本體跳回 @3e29  ' @3e73
    If (ConvertToMethod = 0) Then  ' @3e83
        If (ZipPasswordSwitch = TRUE) Then  ' @3e91
            password = InputBox("Input your password")  ' @3ea1
            ZipSwitchOptions = ((ZipSwitchOptions & password) & " ")  ' @3ecd
            ' End If/Else 標記（kind35）  ' @3eed
        a = (((((PkzipLocation & " -m ") & "work\") & TargetFileName) & ZipSwitchOptions) & " work\*.*")  ' @3ef1
    ElseIf (ConvertToMethod = 1) Then  ' @3f3b
        a = ((((LhaLocation & " m ") & "work\") & TargetFileName) & " work\*.*")  ' @3f4d
    ElseIf (ConvertToMethod = 2) Then  ' @3f91
        a = ((((ArjLocation & " m ") & "work\") & TargetFileName) & " work\*.*")  ' @3fa3
        ' End If/Else 標記（kind35）  ' @3fe7
    x = DoEvents()  ' @3feb
    FileNum = FreeFile  ' @3fff
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @4007
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @4021
    DoEvents  ' @4035
    VirusCheck()  ' @4041
    AutoPauseRoutine()  ' @404d
    FileNum = FreeFile  ' @4055
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @405d
    If ((Len(Target) > 3) And (Right$(Target, 1) = "\")) Then  ' @4077
        Target = Left$(Target, (Len(Target) - 1))  ' @40a3
        ' End If/Else 標記（kind35）  ' @40bd
    Close/Input# 段 ['FileNum', '(("copy " & "work\\*.* ") & Target)'] ' 檔案敘述（推測）  ' @40c1
    Close/Input# 段 ['FileNum', '("del " & selected.list((count - 1)))'] ' 檔案敘述（推測）  ' @40f9
    DoEvents  ' @412b
    x = DoEvents()  ' @4137
    ShellRoutine("arch.bat")  ' @4147
    On Error GoTo 0 ' 推測  ' @4169
    Exit Sub  ' @416f
    Action = FileErrors(Err)  ' @417f
    Select Case Action  ' @4193
        Case 0  ' @419d
            Err = 0 ' 4a95 錯誤清理（推測）  ' @41ad
        Case 1  ' @41b1
            Resume Next ' 4a8f（推測）  ' @41c1
        Case 2  ' @41c5
            Exit Sub  ' @41d5
        Case Else  ' @41db
            Err  ' @41e3
    End Select  ' @41e9
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @41f1
End Sub

Sub SelfExtract()  ' desc=1086
    ' PROCENTRY 參數描述子  ' @4206
    On Error GoTo @47e0 ' 推測  ' @4212
    x = DoEvents()  ' @4218
    FileNum = FreeFile  ' @422c
    Open "temp.dat" For mode2 As #FileNum ' Open（推測）  ' @4234
    For count = 1 To selected.listcount  ' @424e
        selected.list((count - 1))  ' @4266
    Next ' 本體跳回 @4266  ' @4288
    DoEvents  ' @4294
    x = DoEvents()  ' @429e
    If (method.ListIndex = 0) Then  ' @42b0
        If (PkzipFile = FALSE) Then  ' @42c4
            file = "PKZIP.EXE"  ' @42d4
            NoFile()  ' @42ec
    ElseIf (Zip2exefile = FALSE) Then  ' @42f4
        file = "ZIP2EXE.EXE"  ' @4308
        NoFile()  ' @4322
        GoTo @43a8  ' @432a
    Else
    CheckEncryption()  ' @4330
    a = ((((((PkzipLocation & " ") & Target) & TargetFileName) & ZipSwitchOptions) & " ") & "@temp.dat")  ' @433a
    b = (((Zip2exeLocation & " ") & Target) & TargetFileName)  ' @4382
    ' End If/Else 標記（kind35）  ' @43a4
    ElseIf (method.ListIndex = 1) Then  ' @43aa
        If (Lhafile = FALSE) Then  ' @43c2
            file = "LHA.EXE"  ' @43d2
            NoFile()  ' @43e8
            GoTo @4468  ' @43f0
    Else
        a = (((((LhaLocation & " u ") & Target) & TargetFileName) & " ") & "@temp.dat")  ' @43f8
        b = (((LhaLocation & " s /x1 ") & Target) & TargetFileName)  ' @443c
        ' End If/Else 標記（kind35）  ' @4464
    ElseIf (method.ListIndex = 2) Then  ' @446a
        If (Arjfile = FALSE) Then  ' @4482
            file = "ARJ.EXE"  ' @4492
            NoFile()  ' @44a8
            GoTo @4528  ' @44b0
    Else
        a = (((((ArjLocation & " a ") & Target) & TargetFileName) & " ") & "!temp.dat")  ' @44b8
        b = (((ArjLocation & " f -je ") & Target) & TargetFileName)  ' @44fc
        ' End If/Else 標記（kind35）  ' @4524
        ' End If/Else 標記（kind35）  ' @4528
    If (CancelFlag = TRUE) Then Exit Sub  ' @452e
    FileNum = FreeFile  ' @4546
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @454e
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @4568
    Close/Input# 段 ['FileNum', 'b'] ' 檔案敘述（推測）  ' @457c
    DoEvents  ' @4590
    AutoPauseRoutine()  ' @459c
    FileNum = FreeFile  ' @45a6
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @45ae
    If ((Target <> (CurDir$ & "\")) And (Target <> CurDir$)) Then  ' @45c8
        Close/Input# 段 ['FileNum', '((((("copy " & TargetFileName) & ".exe ") & Target) & TargetFileName) & ".exe")'] ' 檔案敘述（推測）  ' @45f4
        ' End If/Else 標記（kind35）  ' @4642
    If (method.ListIndex = 0) Then  ' @464a
        Close/Input# 段 ['FileNum', '((("del " & Target) & TargetFileName) & ".zip")'] ' 檔案敘述（推測）  ' @465e
    ElseIf (method.ListIndex = 1) Then  ' @4694
        Close/Input# 段 ['FileNum', '((("del " & Target) & TargetFileName) & ".lzh")'] ' 檔案敘述（推測）  ' @46ae
    ElseIf (method.ListIndex = 2) Then  ' @46e4
        Close/Input# 段 ['FileNum', '((("del " & Target) & TargetFileName) & ".arj")'] ' 檔案敘述（推測）  ' @46fe
        ' End If/Else 標記（kind35）  ' @4734
    If ((Target <> (CurDir$ & "\")) And (Target <> CurDir$)) Then  ' @473c
        Close/Input# 段 ['FileNum', '(("del " & TargetFileName) & ".exe")'] ' 檔案敘述（推測）  ' @4768
        ' End If/Else 標記（kind35）  ' @4798
    DoEvents  ' @479e
    ShellRoutine("arch.bat")  ' @47ac
    On Error GoTo 0 ' 推測  ' @47ce
    Exit Sub  ' @47d4
    Action = FileErrors(Err)  ' @47e6
    Select Case Action  ' @47fa
        Case 0  ' @4804
            Err = 0 ' 4a95 錯誤清理（推測）  ' @4814
        Case 1  ' @4818
            Resume Next ' 4a8f（推測）  ' @4828
        Case 2  ' @482c
            Exit Sub  ' @483c
        Case Else  ' @4842
            Err  ' @484a
    End Select  ' @4850
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @4858
End Sub

Sub FileComments()  ' desc=1132
    ' PROCENTRY 參數描述子  ' @486d
    On Error GoTo @4a1d ' 推測  ' @4879
    x = DoEvents()  ' @487f
    If ((Right$(selected.list((count - 1)), 3) = "zip") Or (Right$(selected.list((count - 1)), 3) = "arj")) Then  ' @488f
        If (Right$(selected.list((count - 1)), 3) = "zip") Then  ' @48e7
            a = (((PkzipLocation & " -z -c ") & selected.list((count - 1))) & " -z ")  ' @4915
    ElseIf (Right$(selected.list((count - 1)), 3) = "arj") Then  ' @4955
        a = ((ArjLocation & " c ") & selected.list((count - 1)))  ' @4987
        ' End If/Else 標記（kind35）  ' @49b5
    FileNum = FreeFile  ' @49b9
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @49c1
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @49db
    DoEvents  ' @49ef
    x = DoEvents()  ' @49f9
    ' End If/Else 標記（kind35）  ' @4a09
    On Error GoTo 0 ' 推測  ' @4a0d
    Exit Sub  ' @4a13
    Action = FileErrors(Err)  ' @4a23
    Select Case Action  ' @4a37
        Case 0  ' @4a41
            Err = 0 ' 4a95 錯誤清理（推測）  ' @4a51
        Case 1  ' @4a55
            Resume Next ' 4a8f（推測）  ' @4a65
        Case 2  ' @4a69
            Exit Sub  ' @4a79
        Case Else  ' @4a7f
            Err  ' @4a87
    End Select  ' @4a8d
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @4a95
End Sub

Sub FreshenArchive()  ' desc=1178
    ' PROCENTRY 參數描述子  ' @4aaa
    On Error GoTo @4d04 ' 推測  ' @4ab6
    x = DoEvents()  ' @4abc
    FileNum = FreeFile  ' @4acc
    If (Right$(selected.list((count - 1)), 3) = "zip") Then  ' @4ad4
        If (PkzipFile = FALSE) Then  ' @4b02
            file = "PKZIP.EXE"  ' @4b12
            NoFile()  ' @4b2a
            GoTo @4b6a  ' @4b32
    Else
        a = ((PkzipLocation & " -f ") & selected.list((count - 1)))  ' @4b38
        ' End If/Else 標記（kind35）  ' @4b66
    ElseIf (Right$(selected.list((count - 1)), 3) = "lzh") Then  ' @4b6c
        If (Lhafile = FALSE) Then  ' @4b9e
            file = "LHA.EXE"  ' @4bae
            NoFile()  ' @4bc4
            GoTo @4c04  ' @4bcc
    Else
        a = ((LhaLocation & " f ") & selected.list((count - 1)))  ' @4bd2
        ' End If/Else 標記（kind35）  ' @4c00
    ElseIf (Right$(selected.list((count - 1)), 3) = "arj") Then  ' @4c06
        If (Arjfile = FALSE) Then  ' @4c38
            file = "ARJ.EXE"  ' @4c48
            NoFile()  ' @4c5e
            GoTo @4c9e  ' @4c66
    Else
        a = ((ArjLocation & " f ") & selected.list((count - 1)))  ' @4c6c
        ' End If/Else 標記（kind35）  ' @4c9a
        ' End If/Else 標記（kind35）  ' @4ca0
    FileNum = FreeFile  ' @4ca4
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @4cac
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @4cc6
    DoEvents  ' @4cda
    x = DoEvents()  ' @4ce4
    On Error GoTo 0 ' 推測  ' @4cf4
    Exit Sub  ' @4cfa
    Action = FileErrors(Err)  ' @4d0a
    Select Case Action  ' @4d1e
        Case 0  ' @4d28
            Err = 0 ' 4a95 錯誤清理（推測）  ' @4d38
        Case 1  ' @4d3c
            Resume Next ' 4a8f（推測）  ' @4d4c
        Case 2  ' @4d50
            Exit Sub  ' @4d60
        Case Else  ' @4d66
            Err  ' @4d6e
    End Select  ' @4d74
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @4d7c
End Sub

Sub TestArchive()  ' desc=1224
    ' PROCENTRY 參數描述子  ' @4d91
    On Error GoTo @4feb ' 推測  ' @4d9d
    x = DoEvents()  ' @4da3
    FileNum = FreeFile  ' @4db3
    If (Right$(selected.list((count - 1)), 3) = "zip") Then  ' @4dbd
        If (PkzipFile = FALSE) Then  ' @4deb
            file = "PKZIP.EXE"  ' @4dfb
            NoFile()  ' @4e13
            GoTo @4e53  ' @4e1b
    Else
        a = ((PkunzipLocation & " -t ") & selected.list((count - 1)))  ' @4e21
        ' End If/Else 標記（kind35）  ' @4e4f
    ElseIf (Right$(selected.list((count - 1)), 3) = "lzh") Then  ' @4e55
        If (Lhafile = FALSE) Then  ' @4e87
            file = "LHA.EXE"  ' @4e97
            NoFile()  ' @4ead
            GoTo @4eed  ' @4eb5
    Else
        a = ((LhaLocation & " t ") & selected.list((count - 1)))  ' @4ebb
        ' End If/Else 標記（kind35）  ' @4ee9
    ElseIf (Right$(selected.list((count - 1)), 3) = "arj") Then  ' @4eef
        If (Arjfile = FALSE) Then  ' @4f21
            file = "ARJ.EXE"  ' @4f31
            NoFile()  ' @4f47
            GoTo @4f87  ' @4f4f
    Else
        a = ((ArjLocation & " t ") & selected.list((count - 1)))  ' @4f55
        ' End If/Else 標記（kind35）  ' @4f83
        ' End If/Else 標記（kind35）  ' @4f87
    FileNum = FreeFile  ' @4f8b
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @4f93
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @4fad
    DoEvents  ' @4fc1
    x = DoEvents()  ' @4fcb
    On Error GoTo 0 ' 推測  ' @4fdb
    Exit Sub  ' @4fe1
    Action = FileErrors(Err)  ' @4ff1
    Select Case Action  ' @5005
        Case 0  ' @500f
            Err = 0 ' 4a95 錯誤清理（推測）  ' @501f
        Case 1  ' @5023
            Resume Next ' 4a8f（推測）  ' @5033
        Case 2  ' @5037
            Exit Sub  ' @5047
        Case Else  ' @504d
            Err  ' @5055
    End Select  ' @505b
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @5063
End Sub

Sub FixTarget()  ' desc=1270
    ' PROCENTRY 參數描述子  ' @5078
    If (Right$(dir2.Path, 1) <> "\") Then  ' @5084
        Target = (dir2.Path & "\")  ' @50a6
        GoTo @50dc  ' @50c2
    Else
    Target = dir2.Path  ' @50c8
    ' End If/Else 標記（kind35）  ' @50d8
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @50dc
End Sub

Sub DeleteFile()  ' desc=1316
    ' PROCENTRY 參數描述子  ' @50f1
    On Error GoTo @54a9 ' 推測  ' @50fd
    If (((Right$(selected.list((count - 1)), 3) = "zip") Or (Right$(selected.list((count - 1)), 3) = "lzh")) Or (Right$(selected.list((count - 1)), 3) = "arj")) Then  ' @5103
        If (Right$(selected.list((count - 1)), 3) = "zip") Then  ' @5185
            If (PkzipFile = FALSE) Then  ' @51b3
                file = "PKZIP.EXE"  ' @51c3
                NoFile()  ' @51db
                ' End If/Else 標記（kind35）  ' @51e3
            SelectedFile = selected.list((count - 1))  ' @51e7
            x = DoEvents()  ' @5201
            ArchiveSelect.Show(1)  ' @5211
            If (CancelFlag = FALSE) Then  ' @5223
                x = DoEvents()  ' @5233
                a = ((((PkzipLocation & " -d ") & SelectedFile) & " ") & ArchiveSelectFileName)  ' @5243
                ' End If/Else 標記（kind35）  ' @5273
    ElseIf (Right$(selected.list((count - 1)), 3) = "lzh") Then  ' @5277
        If (Lhafile = FALSE) Then  ' @52a9
            file = "LHA.EXE"  ' @52b9
            NoFile()  ' @52cf
            ' End If/Else 標記（kind35）  ' @52d7
        SelectedFile = selected.list((count - 1))  ' @52db
        ArchiveSelect.Show(1)  ' @52f5
        If (CancelFlag = FALSE) Then  ' @5307
            x = DoEvents()  ' @5317
            a = ((((LhaLocation & " d ") & SelectedFile) & " ") & ArchiveSelectFileName)  ' @5327
            ' End If/Else 標記（kind35）  ' @5357
    ElseIf (Right$(selected.list((count - 1)), 3) = "arj") Then  ' @535b
        If (Arjfile = FALSE) Then  ' @538d
            file = "ARJ.EXE"  ' @539d
            NoFile()  ' @53b3
            ' End If/Else 標記（kind35）  ' @53bb
        SelectedFile = selected.list((count - 1))  ' @53bf
        ArchiveSelect.Show(1)  ' @53d9
        If (CancelFlag = FALSE) Then  ' @53eb
            x = DoEvents()  ' @53fb
            a = ((((ArjLocation & " d ") & SelectedFile) & " ") & ArchiveSelectFileName)  ' @540b
            ' End If/Else 標記（kind35）  ' @543b
        ' End If/Else 標記（kind35）  ' @543f
    FileNum = FreeFile  ' @5445
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @544d
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @5467
    DoEvents  ' @547b
    x = DoEvents()  ' @5485
    ' End If/Else 標記（kind35）  ' @5495
    On Error GoTo 0 ' 推測  ' @5499
    Exit Sub  ' @549f
    Action = FileErrors(Err)  ' @54af
    Select Case Action  ' @54c3
        Case 0  ' @54cd
            Err = 0 ' 4a95 錯誤清理（推測）  ' @54dd
        Case 1  ' @54e1
            Resume Next ' 4a8f（推測）  ' @54f1
        Case 2  ' @54f5
            Exit Sub  ' @5505
        Case Else  ' @550b
            Err  ' @5513
    End Select  ' @5519
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @5521
End Sub

Sub Procedure_Click(index)  ' desc=1362
    ' PROCENTRY 參數描述子  ' @5536
    ProcedureNumber = 0  ' @554a
    If (index = 0) Then  ' @5552
        File1.Pattern = "*.*"  ' @5560
        text1.text = "*.*"  ' @5578
        frame4.Enabled = FALSE  ' @5590
    ElseIf (index = 1) Then  ' @55a0
        File1.Pattern = "*.ZIP;*.LZH;*.ARJ;*.ARC;*.ZOO"  ' @55b2
        text1.text = "*.ZIP;*.LZH;*.ARJ;*.ARC;*.ZOO"  ' @55e4
        frame4.Enabled = TRUE  ' @5616
    ElseIf (index = 2) Then  ' @5626
        ProcedureNumber = 2  ' @5638
        File1.Pattern = "*.ZIP;*.LZH;*.ARJ"  ' @5640
        text1.text = "*.ZIP;*.LZH;*.ARJ"  ' @5666
        frame4.Enabled = FALSE  ' @568c
    ElseIf (index = 3) Then  ' @569c
        ProcedureNumber = 3  ' @56ae
        File1.Pattern = "*.ZIP;*.LZH;*.ARJ"  ' @56b6
        text1.text = "*.ZIP;*.LZH;*.ARJ"  ' @56dc
        frame4.Enabled = TRUE  ' @5702
    ElseIf (index = 4) Then  ' @5712
        File1.Pattern = "*.ZIP;*.LZH;*.ARJ;*.ARC"  ' @5724
        text1.text = "*.ZIP;*.LZH;*.ARJ;*.ARC"  ' @5750
        frame4.Enabled = TRUE  ' @577c
    ElseIf (index = 5) Then  ' @578c
        ProcedureNumber = 5  ' @579e
        File1.Pattern = "*.*"  ' @57a6
        text1.text = "*.*"  ' @57be
        frame4.Enabled = FALSE  ' @57d6
    ElseIf (index = 6) Then  ' @57e6
        File1.Pattern = "*.ZIP;*.ARJ"  ' @57f8
        text1.text = "*.ZIP;*.ARJ"  ' @5818
        frame4.Enabled = FALSE  ' @5838
    ElseIf (index = 7) Then  ' @5848
        File1.Pattern = "*.ZIP;*.LZH;*.ARJ"  ' @585a
        text1.text = "*.ZIP;*.LZH;*.ARJ"  ' @5880
        frame4.Enabled = TRUE  ' @58a6
    ElseIf (index = 8) Then  ' @58b6
        File1.Pattern = "*.ZIP;*.LZH;*.ARJ"  ' @58c8
        text1.text = "*.ZIP;*.LZH;*.ARJ"  ' @58ee
        frame4.Enabled = FALSE  ' @5914
    ElseIf (index = 9) Then  ' @5924
        File1.Pattern = "*.ZIP;*.LZH;*.ARJ"  ' @5936
        text1.text = "*.ZIP;*.LZH;*.ARJ"  ' @595c
        frame4.Enabled = TRUE  ' @5982
    ElseIf (index = 10) Then  ' @5992
        File1.Pattern = "*.ZIP;*.LZH;*.ARJ"  ' @59a4
        text1.text = "*.ZIP;*.LZH;*.ARJ"  ' @59ca
        frame4.Enabled = TRUE  ' @59f0
    ElseIf (index = 11) Then  ' @5a00
        File1.Pattern = "*.ZIP;*.ARJ"  ' @5a14
        text1.text = "*.ZIP;*.ARJ"  ' @5a34
        frame4.Enabled = TRUE  ' @5a54
        ' End If/Else 標記（kind35）  ' @5a64
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @5a68
End Sub

Sub VirusCheck()  ' desc=1408
    ' PROCENTRY 參數描述子  ' @5a7d
    If ((virusopt1.value = 1) Or (virusopt2.value = 1)) Then  ' @5a89
        On Error GoTo @5c01 ' 推測  ' @5aad
        If (virusopt1.value = 1) Then  ' @5ab5
            If (Scanfile = FALSE) Then  ' @5ac9
                file = "SCAN.EXE"  ' @5ad9
                NoFile()  ' @5aef
                GoTo @5b1d  ' @5af7
        Else
            a = ((ScanLocation & " ") & Target)  ' @5afd
            ' End If/Else 標記（kind35）  ' @5b19
    ElseIf (virusopt2.value = 1) Then  ' @5b1d
        If (Virxfile = FALSE) Then  ' @5b35
            file = "VIRX.EXE"  ' @5b45
            NoFile()  ' @5b5b
            GoTo @5b97  ' @5b63
    Else
        a = (((VirxLocation & " ") & Target) & "*.*")  ' @5b69
        ' End If/Else 標記（kind35）  ' @5b93
        ' End If/Else 標記（kind35）  ' @5b97
    FileNum = FreeFile  ' @5b9d
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @5ba5
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @5bbf
    DoEvents  ' @5bd3
    On Error GoTo 0 ' 推測  ' @5bdd
    x = DoEvents()  ' @5be3
    ' End If/Else 標記（kind35）  ' @5bf3
    Exit Sub  ' @5bf7
    Action = FileErrors(Err)  ' @5c07
    Select Case Action  ' @5c1b
        Case 0  ' @5c25
            Err = 0 ' 4a95 錯誤清理（推測）  ' @5c35
        Case 1  ' @5c39
            Resume Next ' 4a8f（推測）  ' @5c49
        Case 2  ' @5c4d
            Exit Sub  ' @5c5d
        Case Else  ' @5c63
            Err  ' @5c6b
    End Select  ' @5c71
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @5c79
End Sub

Sub CheckDecryption()  ' desc=1454
    ' PROCENTRY 參數描述子  ' @5c8e
    If ((UnZipPasswordSwitch = TRUE) Or (ArjPasswordSwitch = TRUE)) Then  ' @5c9c
        Msg = "You have chosen to unarchive a file using a password to "  ' @5cb8
        Msg = (Msg & "decrypt it. Please input your password in the input box below.")  ' @5cfe
        Msg = (Msg & "If you wish to do multiple files with different or no passwords,")  ' @5d50
        Msg = (Msg & "they must be processed separately.")  ' @5da4
        password = InputBox(Msg, "Password")  ' @5dda
        If (password = "") Then  ' @5dfe
            CancelFlag = TRUE  ' @5e12
            Exit Sub  ' @5e1c
            ' End If/Else 標記（kind35）  ' @5e22
            ' End If/Else 標記（kind35）  ' @5e26
    If (UnZipPasswordSwitch = TRUE) Then  ' @5e2a
        UnZipSwitchOptions = ((UnZipSwitchOptions & password) & " ")  ' @5e3a
    ElseIf (ArjPasswordSwitch = TRUE) Then  ' @5e5a
        ArjSwitchOptions = ((ArjSwitchOptions & password) & " ")  ' @5e6e
        ' End If/Else 標記（kind35）  ' @5e8e
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @5e92
End Sub

Sub ZooFileMsg()  ' desc=1500
    ' PROCENTRY 參數描述子  ' @5ea7
    Msg = "One or more of the files you are unarchiving is in "  ' @5eb3
    Msg = (Msg & "the ZOO format.  ZOO does not have the ability to ")  ' @5ef5
    Msg = (Msg & "unarchive to another drive/path. Because of this, the ")  ' @5f3b
    Msg = (Msg & "files from the ZOO file will be found in the same directory ")  ' @5f85
    Msg = (Msg & "as the source file.")  ' @5fd5
    MsgBox(Msg, 64, "ZOO File Note")  ' @5ffd
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @6029
End Sub

Sub NoConfig()  ' desc=1546
    ' PROCENTRY 參數描述子  ' @603e
    Msg = "No configuration file for ARCHIVER for Windows has been located. "  ' @604a
    Msg = (Msg & "The configuration program will now be run.")  ' @609a
    MsgBox(Msg, 32, "Configuration Warning")  ' @60d8
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @610c
End Sub

Sub CheckEncryption()  ' desc=1592
    ' PROCENTRY 參數描述子  ' @6121
    If ((ZipPasswordSwitch = TRUE) Or (ArjPasswordSwitch = TRUE)) Then  ' @612f
        Msg = "You have chosen to archive a file using a password to "  ' @614b
        Msg = (Msg & "encrypt it. Please input your password in the input box below. ")  ' @618f
        Msg = (Msg & "Please remember your password for you will need it to un-archive ")  ' @61e3
        Msg = (Msg & "the file.")  ' @6239
        password = InputBox(Msg, "Password")  ' @6257
        If (password = "") Then  ' @627b
            CancelFlag = TRUE  ' @628f
            Exit Sub  ' @6299
            ' End If/Else 標記（kind35）  ' @629f
            ' End If/Else 標記（kind35）  ' @62a3
    If (ZipPasswordSwitch = TRUE) Then  ' @62a7
        ZipSwitchOptions = ((ZipSwitchOptions & password) & " ")  ' @62b7
    ElseIf (ArjPasswordSwitch = TRUE) Then  ' @62d7
        ArjSwitchOptions = ((ArjSwitchOptions & password) & " ")  ' @62eb
        ' End If/Else 標記（kind35）  ' @630b
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @630f
End Sub

Sub CheckExtension()  ' desc=1638
    ' PROCENTRY 參數描述子  ' @6324
    For count = 1 To selected.listcount  ' @6330
        If ((((procedure(1).value = (-1)) And (Right$(selected.list((count - 1)), 3) <> "zip")) And (Right$(selected.list((count - 1)), 3) <> "lzh")) And (Right$(selected.list((count - 1)), 3) <> "arj")) Then  ' @6348
            If ((Right$(selected.list((count - 1)), 3) <> "arc") And (Right$(selected.list((count - 1)), 3) <> "zoo")) Then  ' @63e0
                CancelFlag = TRUE  ' @6438
                ' End If/Else 標記（kind35）  ' @6442
    ElseIf ((((procedure(2).value = (-1)) And (Right$(selected.list((count - 1)), 3) <> "zip")) And (Right$(selected.list((count - 1)), 3) <> "lzh")) And (Right$(selected.list((count - 1)), 3) <> "arj")) Then  ' @6446
            CancelFlag = TRUE  ' @64e2
    ElseIf ((((procedure(3).value = (-1)) And (Right$(selected.list((count - 1)), 3) <> "zip")) And (Right$(selected.list((count - 1)), 3) <> "lzh")) And (Right$(selected.list((count - 1)), 3) <> "arj")) Then  ' @64ec
            CancelFlag = TRUE  ' @6588
    ElseIf ((((procedure(4).value = (-1)) And (Right$(selected.list((count - 1)), 3) <> "zip")) And (Right$(selected.list((count - 1)), 3) <> "lzh")) And (Right$(selected.list((count - 1)), 3) <> "arj")) Then  ' @6592
            If (Right$(selected.list((count - 1)), 3) <> "arc") Then  ' @662e
                CancelFlag = TRUE  ' @665c
                ' End If/Else 標記（kind35）  ' @6666
    ElseIf (((procedure(6).value = (-1)) And (Right$(selected.list((count - 1)), 3) <> "zip")) And (Right$(selected.list((count - 1)), 3) <> "arj")) Then  ' @666a
            CancelFlag = TRUE  ' @66dc
    ElseIf ((((procedure(7).value = (-1)) And (Right$(selected.list((count - 1)), 3) <> "zip")) And (Right$(selected.list((count - 1)), 3) <> "lzh")) And (Right$(selected.list((count - 1)), 3) <> "arj")) Then  ' @66e6
            CancelFlag = TRUE  ' @6782
    ElseIf ((((procedure(8).value = (-1)) And (Right$(selected.list((count - 1)), 3) <> "zip")) And (Right$(selected.list((count - 1)), 3) <> "lzh")) And (Right$(selected.list((count - 1)), 3) <> "arj")) Then  ' @678c
            CancelFlag = TRUE  ' @6828
    ElseIf ((((procedure(9).value = (-1)) And (Right$(selected.list((count - 1)), 3) <> "zip")) And (Right$(selected.list((count - 1)), 3) <> "lzh")) And (Right$(selected.list((count - 1)), 3) <> "arj")) Then  ' @6832
            CancelFlag = TRUE  ' @68ce
    ElseIf ((((procedure(10).value = (-1)) And (Right$(selected.list((count - 1)), 3) <> "zip")) And (Right$(selected.list((count - 1)), 3) <> "lzh")) And (Right$(selected.list((count - 1)), 3) <> "arj")) Then  ' @68d8
            CancelFlag = TRUE  ' @6974
    ElseIf (((procedure(11).value = (-1)) And (Right$(selected.list((count - 1)), 3) <> "zip")) And (Right$(selected.list((count - 1)), 3) <> "arj")) Then  ' @697e
            CancelFlag = TRUE  ' @69f2
            ' End If/Else 標記（kind35）  ' @69fc
    Next ' 本體跳回 @6348  ' @6a00
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @6a0c
End Sub

Sub ErrorData()  ' desc=1684
    ' PROCENTRY 參數描述子  ' @6a21
    Msg = "ARCHIVER has not processed the files you requested. "  ' @6a2d
    Msg = (Msg & "There appears to be a problem in your request. ")  ' @6a6f
    Msg = (Msg & "An example would be requesting to unarchive a ")  ' @6ab3
    Msg = (Msg & "non-archived file. Please try again!")  ' @6af5
    MsgBox(Msg, 32, "You want what?")  ' @6b2d
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @6b59
End Sub

Sub UnarchSelect()  ' desc=1730
    ' PROCENTRY 參數描述子  ' @6b6e
    On Error GoTo @6f26 ' 推測  ' @6b7a
    If (Right$(selected.list((count - 1)), 3) = "zip") Then  ' @6b80
        If (Pkunzipfile = FALSE) Then  ' @6bae
            file = "PKUNZIP.EXE"  ' @6bbe
            NoFile()  ' @6bd8
            ' End If/Else 標記（kind35）  ' @6be0
        SelectedFile = selected.list((count - 1))  ' @6be4
        x = DoEvents()  ' @6bfe
        ArchiveSelect.Show(1)  ' @6c0e
        If (CancelFlag = FALSE) Then  ' @6c20
            x = DoEvents()  ' @6c30
            a = (((((((PkunzipLocation & " ") & UnZipSwitchOptions) & selected.list((count - 1))) & " ") & Target) & " ") & ArchiveSelectFileName)  ' @6c40
            ' End If/Else 標記（kind35）  ' @6c96
    ElseIf (Right$(selected.list((count - 1)), 3) = "lzh") Then  ' @6c9c
        If (Lhafile = FALSE) Then  ' @6cce
            file = "LHA.EXE"  ' @6cde
            NoFile()  ' @6cf4
            ' End If/Else 標記（kind35）  ' @6cfc
        SelectedFile = selected.list((count - 1))  ' @6d00
        ArchiveSelect.Show(1)  ' @6d1a
        If (CancelFlag = FALSE) Then  ' @6d2c
            x = DoEvents()  ' @6d3c
            a = ((((((LhaLocation & " e ") & selected.list((count - 1))) & " ") & Target) & " ") & ArchiveSelectFileName)  ' @6d4c
            ' End If/Else 標記（kind35）  ' @6d9e
    ElseIf (Right$(selected.list((count - 1)), 3) = "arj") Then  ' @6da4
        If (Arjfile = FALSE) Then  ' @6dd6
            file = "ARJ.EXE"  ' @6de6
            NoFile()  ' @6dfc
            ' End If/Else 標記（kind35）  ' @6e04
        SelectedFile = selected.list((count - 1))  ' @6e08
        ArchiveSelect.Show(1)  ' @6e22
        If (CancelFlag = FALSE) Then  ' @6e34
            x = DoEvents()  ' @6e44
            a = ((((((ArjLocation & " e ") & selected.list((count - 1))) & " ") & Target) & " ") & ArchiveSelectFileName)  ' @6e54
            ' End If/Else 標記（kind35）  ' @6ea6
        ' End If/Else 標記（kind35）  ' @6eac
    If (CancelFlag = FALSE) Then  ' @6eb0
        FileNum = FreeFile  ' @6ec2
        Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @6eca
        Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @6ee4
        DoEvents  ' @6ef8
        ' End If/Else 標記（kind35）  ' @6f02
    x = DoEvents()  ' @6f06
    On Error GoTo 0 ' 推測  ' @6f16
    Exit Sub  ' @6f1c
    Action = FileErrors(Err)  ' @6f2c
    Select Case Action  ' @6f40
        Case 0  ' @6f4a
            Err = 0 ' 4a95 錯誤清理（推測）  ' @6f5a
        Case 1  ' @6f5e
            Resume Next ' 4a8f（推測）  ' @6f6e
        Case 2  ' @6f72
            Exit Sub  ' @6f82
        Case Else  ' @6f88
            Err  ' @6f90
    End Select  ' @6f96
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @6f9e
End Sub

Sub Form_Paint()  ' desc=1776
    ' PROCENTRY 參數描述子  ' @6fb3
    If (ShellCaption(1) = "") Then  ' @6fbf
        Command3d3.caption = ""  ' @6fd7
        Command3d3.Enabled = FALSE  ' @6feb
        Command3d3.MousePointer = NODROP  ' @6ffb
        GoTo @7049  ' @700b
    Else
    Command3d3.Enabled = TRUE  ' @7011
    Command3d3.caption = ShellCaption(1)  ' @7021
    Command3d3.MousePointer = ARROWUP  ' @7035
    ' End If/Else 標記（kind35）  ' @7045
    If (ShellCaption(2) = "") Then  ' @704b
        Command3d4.caption = ""  ' @7063
        Command3d4.Enabled = FALSE  ' @7077
        Command3d4.MousePointer = NODROP  ' @7087
        GoTo @70d5  ' @7097
    Else
    Command3d4.Enabled = TRUE  ' @709d
    Command3d4.caption = ShellCaption(2)  ' @70ad
    Command3d4.MousePointer = ARROWUP  ' @70c1
    ' End If/Else 標記（kind35）  ' @70d1
    selected.forecolor = CRed(0)  ' @70d7
    drive1.forecolor = CRed(0)  ' @70fd
    Dir1.forecolor = CRed(0)  ' @7123
    File1.forecolor = CRed(0)  ' @7149
    drive2.forecolor = CRed(0)  ' @716f
    dir2.forecolor = CRed(0)  ' @7195
    For x = 0 To 11  ' @71bb
        procedure(x).forecolor = CRed(0)  ' @71cd
    Next ' 本體跳回 @71cd  ' @71f9
    method.forecolor = CRed(0)  ' @7205
    virusopt1.forecolor = CRed(0)  ' @722b
    virusopt2.forecolor = CRed(0)  ' @7251
    label8.forecolor = CRed(0)  ' @7277
    label9.forecolor = CRed(0)  ' @729d
    text1.forecolor = CRed(0)  ' @72c3
    frame6.forecolor = CRed(0)  ' @72e9
    frame7.forecolor = CRed(0)  ' @730f
    MainMenu.backcolor = CRed(1)  ' @7339
    selected.backcolor = CRed(1)  ' @735f
    drive1.backcolor = CRed(1)  ' @7385
    Dir1.backcolor = CRed(1)  ' @73ab
    File1.backcolor = CRed(1)  ' @73d1
    drive2.backcolor = CRed(1)  ' @73f7
    dir2.backcolor = CRed(1)  ' @741d
    For x = 0 To 11  ' @7443
        procedure(x).backcolor = CRed(1)  ' @7455
    Next ' 本體跳回 @7455  ' @7481
    method.backcolor = CRed(1)  ' @748d
    virusopt1.backcolor = CRed(1)  ' @74b3
    virusopt2.backcolor = CRed(1)  ' @74d9
    label8.backcolor = CRed(1)  ' @74ff
    label9.backcolor = CRed(1)  ' @7525
    text1.backcolor = CRed(1)  ' @754b
    frame6.backcolor = CRed(1)  ' @7571
    frame7.backcolor = CRed(1)  ' @7597
    frame1.backcolor = CRed(1)  ' @75bd
    frame2.backcolor = CRed(1)  ' @75e3
    frame3.backcolor = CRed(1)  ' @7609
    frame5.backcolor = CRed(1)  ' @762f
    frame4.backcolor = CRed(1)  ' @7655
    frame1.forecolor = CRed(2)  ' @767f
    frame2.forecolor = CRed(2)  ' @76a5
    frame3.forecolor = CRed(2)  ' @76cb
    frame4.forecolor = CRed(2)  ' @76f1
    frame5.forecolor = CRed(2)  ' @7717
    Dir1.Refresh()  ' @7741
    dir2.Refresh()  ' @7751
    File1.Refresh()  ' @7761
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @7771
End Sub

Sub Text1_Change()  ' desc=1822
    ' PROCENTRY 參數描述子  ' @7786
    On Error Resume Next ' 推測  ' @7792
    File1.Pattern = text1.text  ' @7798
    On Error GoTo 0 ' 推測  ' @77aa
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @77b0
End Sub

Sub Command3D1_Click()  ' desc=1868
    ' PROCENTRY 參數描述子  ' @77c5
    About.Show(0)  ' @77d1
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @77e3
End Sub

Function SendMessageToControl(Ctl, wMsg, wParam, LParam)  ' desc=1914
    ' PROCENTRY 參數描述子  ' @77f8
    Dim CntlWnd As Integer  ' @7824
    Ctl.Method_38() ' 方法碼推測  ' @7834
    CtlHWnd = GetFocus()  ' @7844
    I = SendMessage(CtlHWnd, wMsg, wParam, LParam)  ' @7858
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @787e
End Function

Sub FixArchive()  ' desc=1960
    ' PROCENTRY 參數描述子  ' @7893
    On Error GoTo @7abd ' 推測  ' @789f
    x = DoEvents()  ' @78a5
    FileNum = FreeFile  ' @78b5
    If ((Right$(selected.list((count - 1)), 3) = "zip") Or (Right$(selected.list((count - 1)), 3) = "arj")) Then  ' @78bd
        If (Right$(selected.list((count - 1)), 3) = "zip") Then  ' @7915
            If (PkzipFile = FALSE) Then  ' @7943
                file = "PKZIP.EXE"  ' @7953
                NoFile()  ' @796b
                GoTo @79a9  ' @7973
        Else
            a = ((PkzipFixLocation & " ") & selected.list((count - 1)))  ' @7979
            ' End If/Else 標記（kind35）  ' @79a5
    ElseIf (Right$(selected.list((count - 1)), 3) = "arj") Then  ' @79ab
        If (Arjfile = FALSE) Then  ' @79dd
            file = "ARJ.EXE"  ' @79ed
            NoFile()  ' @7a03
            GoTo @7a55  ' @7a0b
    Else
        a = (((ArjLocation & " t ") & selected.list((count - 1))) & " -jr -q")  ' @7a11
        ' End If/Else 標記（kind35）  ' @7a51
        ' End If/Else 標記（kind35）  ' @7a55
    FileNum = FreeFile  ' @7a59
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @7a61
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @7a7b
    DoEvents  ' @7a8f
    x = DoEvents()  ' @7a99
    ' End If/Else 標記（kind35）  ' @7aa9
    On Error GoTo 0 ' 推測  ' @7aad
    Exit Sub  ' @7ab3
    Action = FileErrors(Err)  ' @7ac3
    Select Case Action  ' @7ad7
        Case 0  ' @7ae1
            Err = 0 ' 4a95 錯誤清理（推測）  ' @7af1
        Case 1  ' @7af5
            Resume Next ' 4a8f（推測）  ' @7b05
        Case 2  ' @7b09
            Exit Sub  ' @7b19
        Case Else  ' @7b1f
            Err  ' @7b27
    End Select  ' @7b2d
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @7b35
End Sub

Sub ShellInfo()  ' desc=2006
    ' PROCENTRY 參數描述子  ' @7b4a
    On Error GoTo @7cde ' 推測  ' @7b56
    CheckName = Dir$("programs.mwd")  ' @7b5c
    If (Len(CheckName) <> 0) Then  ' @7b78
        FileNum = FreeFile  ' @7b8c
        Open "programs.mwd" For mode1 As #FileNum ' Open（推測）  ' @7b94
        Print #1, NumberPrograms ' Print#（推測）  ' @7bb2
        If (NumberPrograms > 0#) Then  ' @7bc4
            For x = 1 To 2  ' @7bd2
                Print #1, ShellLocation(x) ' Print#（推測）  ' @7be4
                Print #1, ShellName(x) ' Print#（推測）  ' @7bfc
                Print #1, ShellParam(x) ' Print#（推測）  ' @7c14
                y = InStr(ShellName(x), ".")  ' @7c2c
                If (y > 0) Then  ' @7c4a
                    ShellCaption(x) = Left$(ShellName(x), (y - 1))  ' @7c58
                    GoTo @7c9a  ' @7c7c
            Else
                ShellCaption(x) = ""  ' @7c82
                ' End If/Else 標記（kind35）  ' @7c96
                If (x = NumberPrograms) Then Exit For  ' @7c9a
        Next ' 本體跳回 @7be2  ' @7cb0
            ' End If/Else 標記（kind35）  ' @7cbc
        DoEvents  ' @7cc0
        ' End If/Else 標記（kind35）  ' @7cca
    On Error GoTo 0 ' 推測  ' @7cce
    Exit Sub  ' @7cd4
    Action = FileErrors(Err)  ' @7ce4
    Select Case Action  ' @7cf8
        Case 0  ' @7d02
            Err = 0 ' 4a95 錯誤清理（推測）  ' @7d12
        Case 1  ' @7d16
            Resume Next ' 4a8f（推測）  ' @7d26
        Case 2  ' @7d2a
            Exit Sub  ' @7d3a
        Case Else  ' @7d40
            Err  ' @7d48
    End Select  ' @7d4e
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @7d56
End Sub

Sub FileSelectError()  ' desc=2052
    ' PROCENTRY 參數描述子  ' @7d6b
    Msg = "There is a system problem with the file"  ' @7d77
    Msg = ((Msg & file) & "  Because of this, ARCHIVER is unable ")  ' @7dad
    Msg = (Msg & "to select or unselect this file.")  ' @7ded
    Msg = (Msg & "This file will be ignored in any processing.")  ' @7e21
    MsgBox(Msg, 32, "File selection Error")  ' @7e61
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @7e93
End Sub

Sub Command3D4_Click()  ' desc=2098
    ' PROCENTRY 參數描述子  ' @7ea8
    If (ShellName(2) > "") Then  ' @7eb4
        x = RuntimeFn_9(((ShellLocation(2) & " ") & ShellParam(2)), 1)  ' @7ecc
        ' End If/Else 標記（kind35）  ' @7efc
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @7f00
End Sub

Sub Command4_Click()  ' desc=2144
    ' PROCENTRY 參數描述子  ' @7f15
    On Error GoTo @8145 ' 推測  ' @7f21
    For x = 0 To (File1.listcount - 1)  ' @7f27
        FileNum = FreeFile  ' @7f45
        If (Right$(Dir1.Path, 1) <> "\") Then  ' @7f4d
            Open ((Dir1.Path & "\") & File1.list(x)) For mode1 As #FileNum ' Open（推測）  ' @7f6f
            FileLength  ' @7fa3
            DoEvents  ' @7fb1
            selected.Method_4(((Dir1.Path & "\") & File1.list(x))) ' 方法碼推測  ' @7fbd
            BytesSelected = (BytesSelected + FileLength)  ' @7ff7
            GoTo @8095  ' @800b
    Else
        Open (Dir1.Path + File1.list(x)) For mode1 As #FileNum ' Open（推測）  ' @8011
        FileLength  ' @8037
        DoEvents  ' @8045
        selected.Method_4((Dir1.Path + File1.list(x))) ' 方法碼推測  ' @8051
        BytesSelected = (BytesSelected + FileLength)  ' @807d
        Label_8091:
        ' End If/Else 標記（kind35）  ' @8091
    Next ' 本體跳回 @7f45  ' @809b
    label8.caption = selected.listcount  ' @80a7
    label9.caption = BytesSelected  ' @80d1
    If (selected.listcount > 0) Then  ' @80f7
        GoCommand.Enabled = TRUE  ' @810b
        GoTo @8135  ' @811b
    Else
    GoCommand.Enabled = FALSE  ' @8121
    ' End If/Else 標記（kind35）  ' @8131
    On Error GoTo 0 ' 推測  ' @8135
    Exit Sub  ' @813b
    file = ((Dir1.Path & "\") & File1.list(x))  ' @814b
    FileSelectError()  ' @8179
    GoTo @8095  ' @8181
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @8187
End Sub

Sub GoCommand_Click()  ' desc=2190
    ' PROCENTRY 參數描述子  ' @819c
    On Error GoTo @9120 ' 推測  ' @81a8
    Screen.MousePointer = HOURGLASS  ' @81b2
    CancelFlag = FALSE  ' @81c2
    Do While (CancelFlag = FALSE)  ' @81ce
        CheckExtension()  ' @81de
        If (CancelFlag = TRUE) Then  ' @81e6
            ErrorData()  ' @81f6
            Exit Do  ' @81fe
            ' End If/Else 標記（kind35）  ' @8204
        Check_Files()  ' @8208
        If (procedure(0).value = (-1)) Then  ' @8214
            CreateBatchFile()  ' @822e
            FileName.Show(1)  ' @8236
            If (CancelFlag = FALSE) Then  ' @824a
                FixTarget()  ' @825a
                Archive()  ' @8262
                If (CancelFlag = FALSE) Then  ' @826a
                    AutoPauseRoutine()  ' @827a
                    ShellRoutine("arch.bat")  ' @8282
                    ' End If/Else 標記（kind35）  ' @82a4
                GoTo @82b8  ' @82a8
        Else
            Exit Do  ' @82ae
            ' End If/Else 標記（kind35）  ' @82b4
    ElseIf (procedure(1).value = (-1)) Then  ' @82ba
            CreateBatchFile()  ' @82d8
            For count = 1 To selected.listcount  ' @82e0
                If ((Right$(selected.list((count - 1)), 3) = "zip") Or (Right$(selected.list((count - 1)), 3) = "arj")) Then  ' @82f8
                    CheckDecryption()  ' @8350
                    Exit For  ' @8358
                    ' End If/Else 標記（kind35）  ' @835e
        Next ' 本體跳回 @82f8  ' @8362
            If (CancelFlag = FALSE) Then  ' @836e
                For count = 1 To selected.listcount  ' @837e
                    FixTarget()  ' @8396
                    Unarchive()  ' @839e
            Next ' 本體跳回 @8396  ' @83a6
                VirusCheck()  ' @83b2
                GoTo @83ca  ' @83ba
        Else
            Exit Do  ' @83c0
            ' End If/Else 標記（kind35）  ' @83c6
            If (CancelFlag = FALSE) Then  ' @83ca
                AutoPauseRoutine()  ' @83dc
                ShellRoutine("arch.bat")  ' @83e4
                If (ZooFileNotice = TRUE) Then ZooFileMsg()  ' @8406
                GoTo @842c  ' @841c
        Else
            Exit Do  ' @8422
            ' End If/Else 標記（kind35）  ' @8428
    ElseIf (procedure(7).value = (-1)) Then  ' @842e
            noselected = selected.listcount  ' @844c
            CreateBatchFile()  ' @845c
            For count = 1 To selected.listcount  ' @8464
                If ((Right$(selected.list((count - 1)), 3) = "zip") Or (Right$(selected.list((count - 1)), 3) = "arj")) Then  ' @847c
                    CheckDecryption()  ' @84d4
                    Exit For  ' @84dc
                    ' End If/Else 標記（kind35）  ' @84e2
        Next ' 本體跳回 @847c  ' @84e6
            If (CancelFlag = FALSE) Then  ' @84f2
                For count = 1 To selected.listcount  ' @8502
                    FixTarget()  ' @851a
                    UnarchSelect()  ' @8522
            Next ' 本體跳回 @851a  ' @852a
                VirusCheck()  ' @8536
                GoTo @854e  ' @853e
        Else
            Exit Do  ' @8544
            ' End If/Else 標記（kind35）  ' @854a
            If (CancelFlag = FALSE) Then  ' @854e
                AutoPauseRoutine()  ' @8560
                ShellRoutine("arch.bat")  ' @8568
                If (ZooFileNotice = TRUE) Then ZooFileMsg()  ' @858a
                GoTo @85b0  ' @85a0
        Else
            Exit Do  ' @85a6
            ' End If/Else 標記（kind35）  ' @85ac
    ElseIf (procedure(2).value = (-1)) Then  ' @85b2
            noselected = selected.listcount  ' @85d0
            FileNum = FreeFile  ' @85e2
            Open "selected.dat" For mode2 As #FileNum ' Open（推測）  ' @85ea
            For count = 1 To selected.listcount  ' @8608
                If (((Right$(selected.list((count - 1)), 3) = "zip") Or (Right$(selected.list((count - 1)), 3) = "lzh")) Or (Right$(selected.list((count - 1)), 3) = "arj")) Then  ' @8620
                    selected.list((count - 1))  ' @86a2
                    GoTo @86dc  ' @86c4
            Else
                noselected = (noselected - 1)  ' @86ca
                ' End If/Else 標記（kind35）  ' @86d8
        Next ' 本體跳回 @8620  ' @86dc
            DoEvents  ' @86e8
            x = DoEvents()  ' @86f2
            If ((noselected > 0) And (CancelFlag = FALSE)) Then  ' @8702
                ArchInfo()  ' @871c
                GoTo @8734  ' @8724
        Else
            Exit Do  ' @872a
            ' End If/Else 標記（kind35）  ' @8730
    ElseIf (procedure(3).value = (-1)) Then  ' @8736
            noselected = selected.listcount  ' @8756
            x = DoEvents()  ' @8766
            If ((noselected > 0) And (CancelFlag = FALSE)) Then  ' @8776
                For count = 1 To selected.listcount  ' @8790
                    On Error Resume Next ' 推測  ' @87a8
                    (CurDir$ & "\work\*.*")  ' @87ae
                    (CurDir$ & "\work")  ' @87c8
                    On Error GoTo @9120 ' 推測  ' @87de
                    x = DoEvents()  ' @87e4
                    CreateBatchFile()  ' @87f6
                    If ((Right$(selected.list((count - 1)), 3) = "zip") Or (Right$(selected.list((count - 1)), 3) = "arj")) Then  ' @87fe
                        CheckDecryption()  ' @8856
                        ' End If/Else 標記（kind35）  ' @885e
                    If (CancelFlag = FALSE) Then  ' @8862
                        Target = (CurDir$ & "\work\")  ' @8872
                        UnarchSelect()  ' @888a
                        If (CancelFlag = FALSE) Then  ' @8892
                            VirusCheck()  ' @88a2
                            AutoPauseRoutine()  ' @88aa
                            ShellRoutine("arch.bat")  ' @88b2
                            FiletoView = ((CurDir$ & "\work\") & ArchiveSelectFileName)  ' @88d4
                            ViewerShell(FiletoView)  ' @88f2
                            ' End If/Else 標記（kind35）  ' @8908
                            ' End If/Else 標記（kind35）  ' @890c
                    On Error Resume Next ' 推測  ' @8910
                    (CurDir$ & "\work\*.*")  ' @8916
                    (CurDir$ & "\work")  ' @8930
                    On Error GoTo @9120 ' 推測  ' @8946
                    x = DoEvents()  ' @894c
            Next ' 本體跳回 @87a8  ' @895c
                ' End If/Else 標記（kind35）  ' @8968
    ElseIf (procedure(4).value = (-1)) Then  ' @896e
            On Error Resume Next ' 推測  ' @898c
            (CurDir$ & "\work\*.*")  ' @8992
            (CurDir$ & "\work")  ' @89ac
            On Error GoTo @9120 ' 推測  ' @89c2
            x = DoEvents()  ' @89c8
            For count = 1 To selected.listcount  ' @89d8
                On Error Resume Next ' 推測  ' @89f0
                (CurDir$ & "\work\*.*")  ' @89f6
                On Error GoTo @9120 ' 推測  ' @8a10
                x = DoEvents()  ' @8a16
                CreateBatchFile()  ' @8a28
                FixTarget()  ' @8a30
                If (CancelFlag = FALSE) Then  ' @8a38
                    Convert()  ' @8a48
                    GoTo @8a60  ' @8a50
            Else
                Exit For  ' @8a56
                ' End If/Else 標記（kind35）  ' @8a5c
        Next ' 本體跳回 @89f0  ' @8a60
            On Error Resume Next ' 推測  ' @8a6c
            (CurDir$ & "\work\*.*")  ' @8a72
            (CurDir$ & "\work")  ' @8a8c
            On Error GoTo @9120 ' 推測  ' @8aa2
    ElseIf (procedure(5).value = (-1)) Then  ' @8aaa
            CreateBatchFile()  ' @8ac8
            FileName.Show(1)  ' @8ad0
            If (CancelFlag = FALSE) Then  ' @8ae2
                FixTarget()  ' @8af2
                SelfExtract()  ' @8afa
                GoTo @8b12  ' @8b02
        Else
            Exit Do  ' @8b08
            ' End If/Else 標記（kind35）  ' @8b0e
    ElseIf (procedure(6).value = (-1)) Then  ' @8b14
            noselected = selected.listcount  ' @8b32
            For count = 1 To selected.listcount  ' @8b42
                If ((Right$(selected.list((count - 1)), 3) = "zip") Or (Right$(selected.list((count - 1)), 3) = "arj")) Then  ' @8b5a
                    If (Right$(selected.list((count - 1)), 3) = "zip") Then  ' @8bb2
                        If (PkzipFile = FALSE) Then  ' @8be0
                            file = "PKZIP.EXE"  ' @8bf0
                            NoFile()  ' @8c08
                            Exit For  ' @8c10
                            GoTo @8c30  ' @8c16
                    Else
                        CheckDecryption()  ' @8c1c
                        FileComments()  ' @8c24
                        ' End If/Else 標記（kind35）  ' @8c2c
                ElseIf (Right$(selected.list((count - 1)), 3) = "arj") Then  ' @8c30
                    If (Arjfile = FALSE) Then  ' @8c62
                        file = "ARJ.EXE"  ' @8c72
                        NoFile()  ' @8c88
                        Exit For  ' @8c90
                        GoTo @8ca8  ' @8c96
                Else
                    FileComments()  ' @8c9c
                    ' End If/Else 標記（kind35）  ' @8ca4
                    ' End If/Else 標記（kind35）  ' @8ca8
                GoTo @8cc4  ' @8cac
            Else
                noselected = (noselected - 1)  ' @8cb2
                ' End If/Else 標記（kind35）  ' @8cc0
        Next ' 本體跳回 @8b5a  ' @8cc4
            If (noselected > 0) Then  ' @8cd0
                x = DoEvents()  ' @8cde
                AutoPauseRoutine()  ' @8cf0
                ShellRoutine("arch.bat")  ' @8cf8
                ' End If/Else 標記（kind35）  ' @8d1a
    ElseIf (procedure(8).value = (-1)) Then  ' @8d1e
            noselected = selected.listcount  ' @8d3c
            For count = 1 To selected.listcount  ' @8d4c
                If ((Right$(selected.list((count - 1)), 3) = "zip") Or (Right$(selected.list((count - 1)), 3) = "arj")) Then  ' @8d64
                    CheckDecryption()  ' @8dbc
                    Exit For  ' @8dc4
                    ' End If/Else 標記（kind35）  ' @8dca
        Next ' 本體跳回 @8d64  ' @8dce
            If (CancelFlag = FALSE) Then  ' @8dda
                For count = 1 To selected.listcount  ' @8dea
                    DeleteFile()  ' @8e02
            Next ' 本體跳回 @8e02  ' @8e0a
                x = DoEvents()  ' @8e16
                GoTo @8e36  ' @8e26
        Else
            Exit Do  ' @8e2c
            ' End If/Else 標記（kind35）  ' @8e32
            If (CancelFlag = FALSE) Then  ' @8e36
                AutoPauseRoutine()  ' @8e48
                ShellRoutine("arch.bat")  ' @8e50
                GoTo @8e82  ' @8e72
        Else
            Exit Do  ' @8e78
            ' End If/Else 標記（kind35）  ' @8e7e
    ElseIf (((procedure(9).value = (-1)) Or (procedure(10).value = (-1))) Or (procedure(11).value = (-1))) Then  ' @8e84
            For count = 1 To selected.listcount  ' @8ed0
                If ((Right$(selected.list((count - 1)), 3) = "zip") Or (Right$(selected.list((count - 1)), 3) = "arj")) Then  ' @8ee8
                    CheckDecryption()  ' @8f40
                    ' End If/Else 標記（kind35）  ' @8f48
                If (procedure(9).value = (-1)) Then  ' @8f4c
                    FreshenArchive()  ' @8f66
            ElseIf (procedure(10).value = (-1)) Then  ' @8f6e
                    TestArchive()  ' @8f8c
            ElseIf (procedure(11).value = (-1)) Then  ' @8f94
                    FixArchive()  ' @8fb4
                    ' End If/Else 標記（kind35）  ' @8fbc
        Next ' 本體跳回 @8ee8  ' @8fc0
            VirusCheck()  ' @8fcc
            x = DoEvents()  ' @8fd4
            If (CancelFlag = FALSE) Then  ' @8fe4
                AutoPauseRoutine()  ' @8ff6
                ShellRoutine("arch.bat")  ' @8ffe
                GoTo @9030  ' @9020
        Else
            Exit Do  ' @9026
            ' End If/Else 標記（kind35）  ' @902c
            ' End If/Else 標記（kind35）  ' @9030
        Exit Do  ' @9034
    Loop  ' @903a
    x = DoEvents()  ' @9040
    Do While selected.listcount  ' @9054
        selected.Method_6(0) ' 方法碼推測  ' @9062
    Loop  ' @9074
    TargetFileName = ""  ' @907a
    BytesSelected = 0  ' @9088
    label9.caption = BytesSelected  ' @9092
    label8.caption = "0"  ' @90b8
    GoCommand.Enabled = FALSE  ' @90ce
    CancelFlag = FALSE  ' @90de
    ZooFileNotice = FALSE  ' @90e8
    TooLong = FALSE  ' @90f2
    Screen.MousePointer = DEFAULT  ' @90fc
    On Error GoTo 0 ' 推測  ' @9110
    Exit Sub  ' @9118
    Action = FileErrors(Err)  ' @9126
    Select Case Action  ' @913a
        Case 0  ' @9144
            Err = 0 ' 4a95 錯誤清理（推測）  ' @9154
        Case 1  ' @9158
            Resume Next ' 4a8f（推測）  ' @9168
        Case 2  ' @916c
            Resume Next ' 4a8f（推測）  ' @917c
        Case Else  ' @9180
            Err  ' @9188
    End Select  ' @9194
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @919c
End Sub

Sub Command5_Click()  ' desc=2236
    ' PROCENTRY 參數描述子  ' @91b1
    I = SendMessageToControl(selected, LB_RESETCONTENT, 0, 0)  ' @91bd
    label8.caption = 0  ' @91e7
    label9.caption = 0  ' @920b
    BytesSelected = 0  ' @922f
    GoCommand.Enabled = FALSE  ' @9239
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @9249
End Sub

Sub Command6_Click()  ' desc=2282
    ' PROCENTRY 參數描述子  ' @925e
    LaunchPad.Show(0)  ' @926a
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @927c
End Sub

Sub Command3D3_Click()  ' desc=2328
    ' PROCENTRY 參數描述子  ' @9291
    If (ShellName(1) > "") Then  ' @929d
        x = RuntimeFn_9(((ShellLocation(1) & " ") & ShellParam(1)), 1)  ' @92b5
        ' End If/Else 標記（kind35）  ' @92e5
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @92e9
End Sub

