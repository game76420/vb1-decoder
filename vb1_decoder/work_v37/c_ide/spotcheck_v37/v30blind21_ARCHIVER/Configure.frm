VERSION 5.00
Begin VB.Form Configure
   BackColor       =   &H00C0C0C0&
   Caption         =   "Configuration"
   Height          =   4665
   Left            =   870
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1530
   Width           =   8145
   Begin SSFrame Frame3D3
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "ZIP File Locations"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H000000FF&   ' [inferred VBX prop name]
      Height          =   2175
      Left            =   120
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   22   ' [inferred VBX prop name]
      Top             =   120
      Width           =   3855
      Begin VB.TextBox ZipText
         BackColor       =   &H00C0C0C0&
         ForeColor       =   &H00FF0000&
         Height          =   375
         Index           =   0
         Left            =   1080
         TabIndex        =   0
         Top             =   240
         Width           =   2655
      End
      Begin VB.Label Label1
         BackColor       =   &H00C0C0C0&
         Caption         =   "PKZIP"
         ForeColor       =   &H0000FFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   23
         Top             =   360
         Width           =   735
      End
      Begin VB.TextBox ZipText
         BackColor       =   &H00C0C0C0&
         ForeColor       =   &H00FF0000&
         Height          =   375
         Index           =   1
         Left            =   1080
         TabIndex        =   1
         Top             =   720
         Width           =   2655
      End
      Begin VB.Label Label4
         BackColor       =   &H00C0C0C0&
         Caption         =   "PKUNZIP"
         ForeColor       =   &H0000FFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   24
         Top             =   840
         Width           =   855
      End
      Begin VB.TextBox ZipText
         BackColor       =   &H00C0C0C0&
         ForeColor       =   &H00FF0000&
         Height          =   375
         Index           =   2
         Left            =   1080
         TabIndex        =   2
         Top             =   1200
         Width           =   2655
      End
      Begin VB.Label Label5
         BackColor       =   &H00C0C0C0&
         Caption         =   "ZIP2EXE"
         ForeColor       =   &H0000FFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   26
         Top             =   1320
         Width           =   855
      End
      Begin VB.TextBox ZipText
         BackColor       =   &H00C0C0C0&
         ForeColor       =   &H00FF0000&
         Height          =   375
         Index           =   3
         Left            =   1080
         TabIndex        =   3
         Top             =   1680
         Width           =   2655
      End
      Begin VB.Label Label6
         BackColor       =   &H00C0C0C0&
         Caption         =   "PKZIPFIX"
         ForeColor       =   &H0000FFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   25
         Top             =   1800
         Width           =   855
      End
   End
   Begin SSFrame Frame3D2
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "ARJ File Location"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H000000FF&   ' [inferred VBX prop name]
      Height          =   735
      Left            =   4200
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   20   ' [inferred VBX prop name]
      Top             =   120
      Width           =   3855
      Begin VB.TextBox ArjText
         BackColor       =   &H00C0C0C0&
         ForeColor       =   &H00FF0000&
         Height          =   375
         Left            =   1080
         TabIndex        =   6
         Top             =   240
         Width           =   2655
      End
      Begin VB.Label Label3
         BackColor       =   &H00C0C0C0&
         Caption         =   "ARJ"
         ForeColor       =   &H0000FFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   21
         Top             =   360
         Width           =   495
      End
   End
   Begin SSFrame Frame3D4
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "Support Program Locations"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H000000FF&   ' [inferred VBX prop name]
      Height          =   2655
      Left            =   4200
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   27   ' [inferred VBX prop name]
      Top             =   960
      Width           =   3855
      Begin VB.TextBox SupportText
         BackColor       =   &H00C0C0C0&
         ForeColor       =   &H00FF0000&
         Height          =   375
         Index           =   0
         Left            =   1080
         TabIndex        =   7
         Top             =   240
         Width           =   2655
      End
      Begin VB.Label Label7
         BackColor       =   &H00C0C0C0&
         Caption         =   "SCAN"
         ForeColor       =   &H0000FFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   28
         Top             =   360
         Width           =   735
      End
      Begin VB.TextBox SupportText
         BackColor       =   &H00C0C0C0&
         ForeColor       =   &H00FF0000&
         Height          =   375
         Index           =   1
         Left            =   1080
         TabIndex        =   8
         Top             =   720
         Width           =   2655
      End
      Begin VB.Label Label8
         BackColor       =   &H00C0C0C0&
         Caption         =   "VIRX"
         ForeColor       =   &H0000FFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   29
         Top             =   840
         Width           =   855
      End
      Begin VB.TextBox SupportText
         BackColor       =   &H00C0C0C0&
         ForeColor       =   &H00FF0000&
         Height          =   375
         Index           =   2
         Left            =   1080
         TabIndex        =   9
         Top             =   1200
         Width           =   2655
      End
      Begin VB.Label Label9
         BackColor       =   &H00C0C0C0&
         Caption         =   "ARC-E"
         ForeColor       =   &H0000FFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   30
         Top             =   1320
         Width           =   855
      End
      Begin VB.TextBox SupportText
         BackColor       =   &H00C0C0C0&
         ForeColor       =   &H00FF0000&
         Height          =   375
         Index           =   3
         Left            =   1080
         TabIndex        =   10
         Top             =   1680
         Width           =   2655
      End
      Begin VB.Label Label10
         BackColor       =   &H00C0C0C0&
         Caption         =   "ZOO"
         ForeColor       =   &H0000FFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   31
         Top             =   1800
         Width           =   855
      End
      Begin VB.TextBox SupportText
         BackColor       =   &H00C0C0C0&
         ForeColor       =   &H00FF0000&
         Height          =   375
         Index           =   4
         Left            =   1080
         TabIndex        =   11
         Top             =   2160
         Width           =   2655
      End
      Begin VB.Label Label11
         BackColor       =   &H00C0C0C0&
         Caption         =   "VIEWER"
         ForeColor       =   &H0000FFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   32
         Top             =   2280
         Width           =   855
      End
   End
   Begin SSFrame Frame3D1
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "LHA File Location"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H000000FF&   ' [inferred VBX prop name]
      Height          =   735
      Left            =   120
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   18   ' [inferred VBX prop name]
      Top             =   2400
      Width           =   3855
      Begin VB.TextBox LhaText
         BackColor       =   &H00C0C0C0&
         ForeColor       =   &H00FF0000&
         Height          =   375
         Left            =   1080
         TabIndex        =   4
         Top             =   240
         Width           =   2655
      End
      Begin VB.Label Label2
         BackColor       =   &H00C0C0C0&
         Caption         =   "LHA"
         ForeColor       =   &H0000FFFF&
         Height          =   255
         Left            =   120
         TabIndex        =   19
         Top             =   360
         Width           =   495
      End
   End
   Begin SSFrame Frame3D5
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "Viewer to Use"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H000000FF&   ' [inferred VBX prop name]
      Height          =   615
      Left            =   120
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   5   ' [inferred VBX prop name]
      Top             =   3240
      Width           =   3855
      Begin SSOption ViewerButton
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Windows NotePad"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   0   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   16   ' [inferred VBX prop name]
         Top             =   240
         Value           =   255   ' [inferred VBX prop name]
         Width           =   1935
      End
      Begin SSOption ViewerButton
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Other"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   1   ' [inferred VBX prop name]
         Left            =   2400
         TabIndex        =   17   ' [inferred VBX prop name]
         Top             =   240
         Value           =   0   ' [inferred VBX prop name]
         Width           =   975
      End
   End
   Begin SSCheck Check1
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "Enable Auto-Pause Feature"   ' [inferred VBX prop name]
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   255
      Left            =   4800
      TabIndex        =   12   ' [inferred VBX prop name]
      Top             =   3840
      Value           =   0   ' [inferred VBX prop name]
      Width           =   2775
   End
   Begin VB.CommandButton Command1
      BackColor       =   &H00FF0000&
      Caption         =   "C&ontrol Panel Colors"
      Height          =   375
      Left            =   480
      TabIndex        =   13
      Top             =   4200
      Width           =   3135
   End
   Begin VB.CommandButton Command3
      Caption         =   "&Save"
      Height          =   375
      Left            =   4680
      TabIndex        =   14
      Top             =   4200
      Width           =   1215
   End
   Begin VB.CommandButton Command2
      Cancel          =   -1   'True
      Caption         =   "&Cancel"
      Height          =   375
      Left            =   6360
      TabIndex        =   15
      Top             =   4200
      Width           =   1215
   End
End
Attribute VB_Name = "Configure"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Configure] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Configure] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Configure] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Frame3D3] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D3] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Frame3D2] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Frame3D4] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D4] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Frame3D1] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Frame3D5] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D5] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ViewerButton] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [ViewerButton] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ViewerButton] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [ViewerButton] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ViewerButton] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Check1] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [Check1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（Configure） ===
    ' ENDPROC  ' @0e15

Sub Command2_Click()  ' desc=3648
    ' PROCENTRY 參數描述子  ' @0e28
    Configure.Show/SetFocus ' 方法 kind24（推測）  ' @0e34
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0e3c
End Sub

Sub Form_Load()  ' desc=3694
    ' PROCENTRY 參數描述子  ' @0e51
    ZipText(0).text = PkzipLocation  ' @0e5f
    ZipText(1).text = PkunzipLocation  ' @0e73
    ZipText(2).text = Zip2exeLocation  ' @0e87
    ZipText(3).text = PkzipfixLocation  ' @0e9b
    LhaText.text = LhaLocation  ' @0eaf
    ArjText.text = ArjLocation  ' @0ebf
    SupportText(0).text = ScanLocation  ' @0ecf
    SupportText(1).text = VirxLocation  ' @0ee3
    SupportText(2).text = ArceLocation  ' @0ef7
    SupportText(3).text = ZooLocation  ' @0f0b
    SupportText(4).text = ListLocation  ' @0f1f
    ViewerButton(Viewer).Value = True  ' @0f33
    If (AutoPause <> 0) Then  ' @0f4b
        check1.Value = True  ' @0f59
        GoTo @0f83  ' @0f69
    Else
    check1.Value = False  ' @0f6f
    ' End If/Else 標記（kind35）  ' @0f7f
    Screen.MousePointer = DEFAULT  ' @0f83
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0f93
End Sub

Sub Command3_Click()  ' desc=3740
    ' PROCENTRY 參數描述子  ' @0fa8
    On Error GoTo @1482 ' 推測  ' @0fb4
    FileNum = FreeFile  ' @0fba
    Open "config.dat" For mode2 As #FileNum ' Open（推測）  ' @0fc2
    Vers  ' @0fde
    Close/Input# 段 ['FileNum', 'ZipText(0).text'] ' 檔案敘述（推測）  ' @0ff4
    Close/Input# 段 ['FileNum', 'ZipText(1).text'] ' 檔案敘述（推測）  ' @1016
    Close/Input# 段 ['FileNum', 'ZipText(2).text'] ' 檔案敘述（推測）  ' @1038
    Close/Input# 段 ['FileNum', 'ZipText(3).text'] ' 檔案敘述（推測）  ' @105a
    Close/Input# 段 ['FileNum', 'LhaText.text'] ' 檔案敘述（推測）  ' @107c
    Close/Input# 段 ['FileNum', 'ArjText.text'] ' 檔案敘述（推測）  ' @109a
    Close/Input# 段 ['FileNum', 'SupportText(0).text'] ' 檔案敘述（推測）  ' @10b8
    Close/Input# 段 ['FileNum', 'SupportText(1).text'] ' 檔案敘述（推測）  ' @10da
    Close/Input# 段 ['FileNum', 'SupportText(2).text'] ' 檔案敘述（推測）  ' @10fc
    Close/Input# 段 ['FileNum', 'SupportText(3).text'] ' 檔案敘述（推測）  ' @111e
    CheckName = Dir$(SupportText(4).text)  ' @1140
    If (Len(CheckName) <> 0) Then  ' @1156
        Close/Input# 段 ['FileNum', 'SupportText(4).text'] ' 檔案敘述（推測）  ' @116a
        ListLocation = SupportText(4).text  ' @118c
        GoTo @11f4  ' @11a2
    Else
    Close/Input# 段 ['FileNum', '"Windows NotePad"'] ' 檔案敘述（推測）  ' @11a8
    ListLocation = "Windows NotePad"  ' @11d2
    ' End If/Else 標記（kind35）  ' @11f0
    If (ViewerButton(0).Value <> 0) Then  ' @11f8
        Input #1, 0 ' Input#（推測）  ' @1210
        Viewer = 0  ' @1224
        GoTo @12a2  ' @122c
    Else
    CheckName = Dir$(SupportText(4).text)  ' @1232
    If (Len(CheckName) <> 0) Then  ' @1248
        Input #1, 1 ' Input#（推測）  ' @125c
        Viewer = 1  ' @1270
        GoTo @129e  ' @1278
    Else
    Input #1, 0 ' Input#（推測）  ' @127e
    Viewer = 0  ' @1292
    ' End If/Else 標記（kind35）  ' @129a
    ' End If/Else 標記（kind35）  ' @129e
    For X = 0 To 3  ' @12a4
        Input #1, CRed(X) ' Input#（推測）  ' @12b4
        Input #1, CGreen(X) ' Input#（推測）  ' @12d0
        Input #1, CBlue(X) ' Input#（推測）  ' @12ec
    Next ' 本體跳回 @12b4  ' @1308
    If (check1.Value = 0) Then  ' @1314
        Input #1, 1 ' Input#（推測）  ' @1328
        AutoPause = 0  ' @133c
        GoTo @136a  ' @1344
    Else
    Input #1, 1 ' Input#（推測）  ' @134a
    AutoPause = 1  ' @135e
    ' End If/Else 標記（kind35）  ' @1366
    DoEvents  ' @136a
    On Error GoTo 0 ' 推測  ' @1376
    PkzipLocation = ZipText(0).text  ' @137e
    PkunzipLocation = ZipText(1).text  ' @1394
    Zip2exeLocation = ZipText(2).text  ' @13aa
    PkzipfixLocation = ZipText(3).text  ' @13c0
    LhaLocation = LhaText.text  ' @13d6
    ArjLocation = ArjText.text  ' @13e8
    ScanLocation = SupportText(0).text  ' @13fa
    VirxLocation = SupportText(1).text  ' @1410
    ArceLocation = SupportText(2).text  ' @1426
    ZooLocation = SupportText(3).text  ' @143c
    ListLocation = SupportText(4).text  ' @1452
    Configure.Show/SetFocus ' 方法 kind24（推測）  ' @1468
    Check_Files()  ' @1470
    Exit Sub  ' @1478
    Action = FileErrors(Err)  ' @1488
    Select Case Action  ' @149c
        Case 0  ' @14a6
            Err = 0 ' 4a95 錯誤清理（推測）  ' @14b6
        Case 1  ' @14ba
            Resume Next ' 4a8f（推測）  ' @14ca
        Case 2  ' @14ce
            Exit Sub  ' @14de
        Case Else  ' @14e4
            Err  ' @14ec
    End Select  ' @14f2
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @14fa
End Sub

Sub Check_Files()  ' desc=3786
    ' PROCENTRY 參數描述子  ' @150f
    CheckName = Dir$(PkzipLocation)  ' @151b
    If (Len(CheckName) <> 0) Then Pkzipfile = True  ' @1527
    CheckName = Dir$(PkunzipLocation)  ' @1543
    If (Len(CheckName) <> 0) Then Pkunzipfile = True  ' @154f
    CheckName = Dir$(Zip2exeLocation)  ' @156b
    If (Len(CheckName) <> 0) Then Zip2exefile = True  ' @1577
    CheckName = Dir$(PkzipfixLocation)  ' @1593
    If (Len(CheckName) <> 0) Then Pkzipfixfile = True  ' @159f
    CheckName = Dir$(LhaLocation)  ' @15bb
    If (Len(CheckName) <> 0) Then Lhafile = True  ' @15c7
    CheckName = Dir$(ScanLocation)  ' @15e3
    If (Len(CheckName) <> 0) Then Scanfile = True  ' @15ef
    CheckName = Dir$(VirxLocation)  ' @160b
    If (Len(CheckName) <> 0) Then Virxfile = True  ' @1617
    CheckName = Dir$(ArceLocation)  ' @1633
    If (Len(CheckName) <> 0) Then Arcefile = True  ' @163f
    CheckName = Dir$(ZooLocation)  ' @165b
    If (Len(CheckName) <> 0) Then ZooFile = True  ' @1667
    CheckName = Dir$(ListLocation)  ' @1683
    If (Len(CheckName) <> 0) Then ListFile = True  ' @168f
    CheckName = Dir$(ArjLocation)  ' @16ad
    If (Len(CheckName) <> 0) Then ArjFile = True  ' @16b9
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @16d5
End Sub

Sub Command1_Click()  ' desc=3832
    ' PROCENTRY 參數描述子  ' @16ea
    Screen.MousePointer = HOURGLASS  ' @16f6
    Colors.Show(1)  ' @1706
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1718
End Sub

