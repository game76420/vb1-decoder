VERSION 5.00
Begin VB.Form OpenFile
   BackColor       =   &H00C0C0C0&
   Caption         =   "Bond Tracker"
   ControlBox      =   0   'False
   Height          =   3360
   Icon            =   "OpenFile.frx":0000
   Left            =   2100
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2892
   Width           =   6564
   Begin SSPanel SSPanel4
      Alignment       =   1   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   2   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   1   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   "Selected"   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   612
      Left            =   120
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   6   ' [inferred VBX prop name]
      Top             =   120
      Width           =   4212
      Begin VB.TextBox Text1
         Height          =   372
         Left            =   960
         TabIndex        =   7
         Text            =   "*.BND"
         Top             =   120
         Width           =   3132
      End
   End
   Begin VB.CommandButton Command2
      Caption         =   "Cancel"
      Height          =   612
      Left            =   4440
      TabIndex        =   9
      Top             =   120
      Width           =   972
   End
   Begin VB.CommandButton Command1
      Caption         =   "Open"
      Height          =   612
      Left            =   5400
      TabIndex        =   8
      Top             =   120
      Width           =   1092
   End
   Begin SSPanel SSPanel1
      Alignment       =   7   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   2   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   1   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   "Drive"   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   372
      Left            =   120
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   3   ' [inferred VBX prop name]
      Top             =   840
      Width           =   2052
   End
   Begin SSPanel SSPanel2
      Alignment       =   7   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   2   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   1   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   "Directory"   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   372
      Left            =   2280
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   4   ' [inferred VBX prop name]
      Top             =   840
      Width           =   2052
   End
   Begin SSPanel SSPanel3
      Alignment       =   7   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   2   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   1   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   "File"   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   372
      Left            =   4440
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   5   ' [inferred VBX prop name]
      Top             =   840
      Width           =   2052
   End
   Begin SSDrive Drive1
      Case            =   2   ' [inferred VBX prop name]
      DividerStyle    =   3   ' [inferred VBX prop name]
      DriveFixed      =   -1   'True   ' [inferred VBX prop name]
      DriveRam        =   -1   'True   ' [inferred VBX prop name]
      DriveRemote     =   -1   'True   ' [inferred VBX prop name]
      DriveRemovable  =   -1   'True   ' [inferred VBX prop name]
      FixedHeight     =   20   ' [inferred VBX prop name]
      Font3D          =   0   ' [inferred VBX prop name]
      Height          =   312
      Left            =   120
      ListStyle       =   1   ' [inferred VBX prop name]
      MaxDropDnItems  =   8   ' [inferred VBX prop name]
      ScrollVertical  =   -1   'True   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   0   ' [inferred VBX prop name]
      Top             =   1320
      Width           =   1980
      WndStyle        =   1084228435   ' [inferred VBX prop name]
   End
   Begin SSDir Dir1
      BorderStyle     =   1   ' [inferred VBX prop name]
      DividerStyle    =   0   ' [inferred VBX prop name]
      FixedHeight     =   20   ' [inferred VBX prop name]
      FlagSubDirs     =   -1   'True   ' [inferred VBX prop name]
      Font3D          =   0   ' [inferred VBX prop name]
      Height          =   1944
      IntegralSize    =   -1   'True   ' [inferred VBX prop name]
      Left            =   2280
      ListStyle       =   1   ' [inferred VBX prop name]
      ScrollHorizontal=   0   ' [inferred VBX prop name]
      ScrollVertical  =   -1   'True   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   1   ' [inferred VBX prop name]
      Top             =   1320
      Width           =   1980
      WndStyle        =   1151336787   ' [inferred VBX prop name]
   End
   Begin SSFile File1
      BorderStyle     =   1   ' [inferred VBX prop name]
      DividerStyle    =   0   ' [inferred VBX prop name]
      FixedHeight     =   20   ' [inferred VBX prop name]
      Font3D          =   0   ' [inferred VBX prop name]
      Height          =   1944
      IntegralSize    =   -1   'True   ' [inferred VBX prop name]
      Left            =   4440
      ListStyle       =   1   ' [inferred VBX prop name]
      MultiColumn     =   0   ' [inferred VBX prop name]
      ScrollHorizontal=   0   ' [inferred VBX prop name]
      ScrollVertical  =   -1   'True   ' [inferred VBX prop name]
      SelectionType   =   0   ' [inferred VBX prop name]
      Top             =   1320
      Width           =   2052
      WndStyle        =   1151336787   ' [inferred VBX prop name]
   End
End
Attribute VB_Name = "OpenFile"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [OpenFile] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [OpenFile] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [OpenFile] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [OpenFile] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [SSPanel4] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel4] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel2] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel3] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel3] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Drive1] [VBX class SSDrive: requires the original .VBX; class name inferred from stream]
' [Drive1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Dir1] [VBX class SSDir: requires the original .VBX; class name inferred from stream]
' [Dir1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [File1] [VBX class SSFile: requires the original .VBX; class name inferred from stream]
' [File1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [File1] [unresolved] prop_56 (FileTypePictures) = 3 (picture-like name, integer value preserved)

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（OpenFile） ===
    ' ENDPROC  ' @1017

Sub File1_DblClick()  ' desc=6564
    ' PROCENTRY 參數描述子  ' @102a
    Dim N As Integer  ' @1036
    FileSpec = File1.FileName  ' @1046
    N = InStr(FileSpec, ".")  ' @1058
    If (N = 0) Then Exit Sub  ' @1070
    Ext = Left$?(FileSpec, (N + 1))  ' @1082
    Text1.Text = ((Dir1.Path & "\") & File1.FileName)  ' @1098
    Select Case Ext  ' @10c8
        Case "BND"  ' @10d2
            Command1_Click()  ' @10ec
            ' Select dispatch 清理/Case 入口（Branch @1188，非 End Select 本體）  ' @10f4
            NL = (Chr$(13) & Chr$(10))  ' @10fc
            Msg = ("File extension not recognized" & NL)  ' @110e
            Msg = (Msg & "Only *.BND files accepted.")  ' @1140
            MsgBox(Msg)  ' @116e
    End Select  ' @1180
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @118a
End Sub

Sub Dir1_Change()  ' desc=6610
    ' PROCENTRY 參數描述子  ' @119f
    File1.Path = Dir1.Path  ' @11ab
    Directory = ""  ' @11bd
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @11cd
End Sub

Sub Drive1_Change()  ' desc=6656
    ' PROCENTRY 參數描述子  ' @11e2
    On Error GoTo @120c ' 推測  ' @11ee
    Dir1.Path = Drive1.Drive  ' @11f4
    Exit Sub  ' @1206
    MsgBox("Cannot Access Drive..Try Another")  ' @1212
    Resume Next ' 4a8f（推測）  ' @1248
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @124e
End Sub

Sub Form_Load()  ' desc=6702
    ' PROCENTRY 參數描述子  ' @1263
    If (WindowState = 0) Then  ' @126f
        Me.Move(((Screen.Width - OpenFile.Width) / 2#), ((Screen.Height - OpenFile.Height) / 2#))  ' @127f
        ' End If/Else 標記（kind35）  ' @12cf
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @12d5
End Sub

Sub Command2_Click()  ' desc=6748
    ' PROCENTRY 參數描述子  ' @12ea
    OpenFile.Method_32() ' 方法碼推測  ' @12f6
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1306
End Sub

Sub Command1_Click()  ' desc=6794
    ' PROCENTRY 參數描述子  ' @131b
    UserData.Text1.Text = ""  ' @1327
    UserData.Text1.Text = ""  ' @133f
    NL = Chr$(13)  ' @135b
    AppName = "Settings"  ' @1367
    FileName = "Bonds.INI"  ' @137d
    KeyName = "Filename"  ' @1395
    If (Text1.Text <> "*.BND") Then  ' @13af
        If (Command1.Caption = "Open") Then  ' @13cf
            For I = 1# To TR  ' @13ed
                MM(I) = ""  ' @1401
        Next ' 本體跳回 @1401  ' @1417
            Datafile = Text1.Text  ' @1423
            List.List1.EmptyList = (-1)  ' @1433
            TR = 0  ' @1447
            On Error GoTo @1f2f ' 推測  ' @144f
            Open Datafile For mode1 As #1 ' Open（推測）  ' @1455
            If (EOF(1) = (-1)) Then  ' @1463
                TR = (TR + 1)  ' @1473
                Print #1, value(TR) ' Print#（推測）  ' @1481
                List.List1.Method_4(((((Serial(TR) & ",") & MM(TR)) & ",") & YY(TR))) ' 方法碼推測  ' @14bb
                recordnum = (recordnum + 1)  ' @1515
                Purchase = value(TR)  ' @1523
                Loop  ' @153d
            DoEvents  ' @1543
            NewVal = Datafile  ' @154d
            ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @1557
            If (ResultCode = 0) Then  ' @1591
                MsgBox("Error updating INI file!", 16, "ERROR!")  ' @159f
            ' End If/Else 標記（kind35）  ' @15df
            On Error GoTo @2363 ' 推測  ' @15e9
            UserFile = (Right$?(1, (Len(Datafile) - 3)) & "USR")  ' @15ef
            Open UserFile For mode1 As #1 ' Open（推測）  ' @161b
            Print #1, UserName ' Print#（推測）  ' @1629
            Print #1, UserAddress ' Print#（推測）  ' @1639
            Print #1, UserCity ' Print#（推測）  ' @1649
            Print #1, UserState ' Print#（推測）  ' @1659
            Print #1, UserZip ' Print#（推測）  ' @1669
            Print #1, UserSSN ' Print#（推測）  ' @1679
            DoEvents  ' @1689
            List.List1.Caption = ("Bonds issued to: " & UserName)  ' @1693
            OpenFile.Show/SetFocus ' 方法 kind24（推測）  ' @16c5
            ' End If/Else 標記（kind35）  ' @16cd
        If (Command1.Caption = "Save") Then  ' @16d5
            Datafile = Text1.Text  ' @16f3
            On Error GoTo @21d7 ' 推測  ' @1703
            Open Datafile For mode1 As #1 ' Open（推測）  ' @1709
            DoEvents  ' @1717
            Tmp = MsgBox("Overwrite existing file? ", 19)  ' @1721
            If (Tmp = 6) Then  ' @1757
                Open Datafile For mode2 As #1 ' Open（推測）  ' @1765
                For L = 1# To 800  ' @1773
                    If (MM(L) = "") Then Exit For  ' @1787
                    value(L)  ' @17a7
            Next ' 本體跳回 @1787  ' @17ef
                DoEvents  ' @17fb
                NewVal = Datafile  ' @1805
                ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @180f
                If (ResultCode = 0) Then  ' @1849
                    MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1857
                    ' End If/Else 標記（kind35）  ' @1897
                CashFile = (Right$?(1, (Len(Datafile) - 3)) & "CSH")  ' @189b
                Open CashFile For mode2 As #2 ' Open（推測）  ' @18c7
                DoEvents  ' @18d5
                UserFile = (Right$?(1, (Len(Datafile) - 3)) & "USR")  ' @18df
                Open UserFile For mode2 As #3 ' Open（推測）  ' @190b
                DoEvents  ' @1919
                OpenFile.Show/SetFocus ' 方法 kind24（推測）  ' @1923
                MsgBox((((((("Files Saved as: " & NL) & Datafile) & NL) & UserFile) & NL) & CashFile))  ' @192b
                If (Zoom = "On") Then ExplodeForm(UserData, (-1)) Else UserData.Show()  ' @1975
                ' End If/Else 標記（kind35）  ' @19b1
            If (Tmp = 2) Then OpenFile.Show/SetFocus ' 方法 kind24（推測）  ' @19b5
            ' End If/Else 標記（kind35）  ' @19c9
        If (Command1.Caption = "Create File") Then  ' @19cf
            For I = 1# To 800  ' @19f5
                MM(I) = ""  ' @1a09
        Next ' 本體跳回 @1a09  ' @1a1f
            TR = 0  ' @1a2b
            Datafile = Text1.Text  ' @1a33
            Tmp = 6  ' @1a43
            On Error GoTo @1fd7 ' 推測  ' @1a4b
            Open Datafile For mode1 As #1 ' Open（推測）  ' @1a51
            DoEvents  ' @1a5f
            Tmp = MsgBox("Overwrite Existing File? ", 19)  ' @1a69
            Label_1a9f:
            If (Tmp = 6) Then  ' @1a9f
                List.List1.EmptyList = (-1)  ' @1ab3
                CashFile = (Right$?(1, (Len(Datafile) - 3)) & "CSH")  ' @1ac7
                Open CashFile For mode2 As #2 ' Open（推測）  ' @1af3
                DoEvents  ' @1b01
                UserFile = (Right$?(1, (Len(Datafile) - 3)) & "USR")  ' @1b0b
                Open UserFile For mode2 As #3 ' Open（推測）  ' @1b37
                DoEvents  ' @1b45
                Open Datafile For mode2 As #4 ' Open（推測）  ' @1b51
                DoEvents  ' @1b5f
                NewVal = Datafile  ' @1b69
                ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @1b73
                If (ResultCode = 0) Then  ' @1bad
                    MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1bbb
                    ' End If/Else 標記（kind35）  ' @1bfb
                List.List1.Caption = Datafile  ' @1bff
                OpenFile.Show/SetFocus ' 方法 kind24（推測）  ' @1c13
                MsgBox((((((("New files created: " & NL) & Datafile) & NL) & UserFile) & NL) & CashFile))  ' @1c1b
                If (Zoom = "On") Then ExplodeForm(UserData, (-1)) Else UserData.Show()  ' @1c69
                ' End If/Else 標記（kind35）  ' @1ca5
            If (Tmp = 2) Then OpenFile.Show/SetFocus ' 方法 kind24（推測）  ' @1ca9
            ' End If/Else 標記（kind35）  ' @1cbd
        GoTo @1cf9  ' @1cc3
    Else
    MsgBox("Please specify a file.")  ' @1cc9
    ' End If/Else 標記（kind35）  ' @1cf5
    ComputeRate = ((Interest * 0.01) / 4#)  ' @1cfd
    For I = 1# To TR  ' @1d17
        For k = 1# To 12  ' @1d2b
            If (MM(I) = Months(k)) Then Exit For  ' @1d3f
    Next ' 本體跳回 @1d3f  ' @1d63
    MonthNum = k  ' @1d6f
    StartDay = 1  ' @1d79
    90  ' @1d95
    N = (N + 1#)  ' @1dad
    Next ' 本體跳回 @1dad  ' @1dbb
    CurrValue = ((value(I) * (1# + (N * ComputeRate))) * 1#)  ' @1dc7
    TotalValue = (TotalValue + CurrValue)  ' @1df1
    CurrValue = 0#  ' @1e01
    N = 0#  ' @1e09
    Next ' 本體跳回 @1d2b  ' @1e11
    List.Text4.Text = TotalValue  ' @1e1d
    Purchase = 0#  ' @1e47
    For I = 1# To TR  ' @1e4f
        Purchase = value(I)  ' @1e63
    Next ' 本體跳回 @1e63  ' @1e7f
    List.Text1.Text = Purchase  ' @1e8b
    List.Text2.Text = (Purchase * 2#)  ' @1eb5
    List.Text3.Text = TR  ' @1ee3
    List.List1.Listindex = (-1)  ' @1f03
    List.Refresh()  ' @1f17
    Exit Sub  ' @1f27
    Msg = (("There was a problem opening " & Datafile) & Chr$(13))  ' @1f35
    Tmp = MsgBox((Msg & "Create New Data File? "), 19)  ' @1f6f
    If (Tmp = 6) Then GoTo @1aad  ' @1fa7
    If (Tmp = 2) Then OpenFile.Show/SetFocus ' 方法 kind24（推測）  ' @1fb9
    Exit Sub  ' @1fcd
    List.List1.EmptyList = (-1)  ' @1fdd
    CashFile = (Right$?(1, (Len(Datafile) - 3)) & "CSH")  ' @1ff1
    Open CashFile For mode2 As #1 ' Open（推測）  ' @201d
    DoEvents  ' @202b
    UserFile = (Right$?(1, (Len(Datafile) - 3)) & "USR")  ' @2035
    Open UserFile For mode2 As #1 ' Open（推測）  ' @2061
    DoEvents  ' @206f
    Open Datafile For mode2 As #1 ' Open（推測）  ' @207b
    DoEvents  ' @2089
    NewVal = Datafile  ' @2093
    ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @209d
    If (ResultCode = 0) Then  ' @20d7
        MsgBox("Error updating INI file!", 16, "ERROR!")  ' @20e5
        ' End If/Else 標記（kind35）  ' @2125
    List.List1.Caption = Datafile  ' @2129
    OpenFile.Show/SetFocus ' 方法 kind24（推測）  ' @213d
    MsgBox((((((("New files created: " & NL) & Datafile) & NL) & UserFile) & NL) & CashFile))  ' @2145
    If (Zoom = "On") Then ExplodeForm(UserData, (-1)) Else UserData.Show()  ' @2193
    Exit Sub  ' @21cf
    Open Datafile For mode2 As #1 ' Open（推測）  ' @21df
    For L = 1# To 800  ' @21ed
        If (MM(L) = "") Then Exit For  ' @2201
        value(L)  ' @2221
    Next ' 本體跳回 @2201  ' @2269
    DoEvents  ' @2275
    NewVal = Datafile  ' @227f
    ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @2289
    If (ResultCode = 0) Then  ' @22c3
        MsgBox("Error updating INI file!", 16, "ERROR!")  ' @22d1
        ' End If/Else 標記（kind35）  ' @2311
    List.List1.Caption = Datafile  ' @2315
    OpenFile.Show/SetFocus ' 方法 kind24（推測）  ' @2329
    MsgBox(("File saved as " & Datafile))  ' @2331
    Exit Sub  ' @235b
    UserData.Text1.Text = ""  ' @2369
    UserData.Text2.Text = ""  ' @2381
    UserData.Text3.Text = ""  ' @2399
    UserData.Text4.Text = ""  ' @23b1
    UserData.Text5.Text = ""  ' @23c9
    UserData.Text6.Text = ""  ' @23e1
    If (Zoom = "On") Then ExplodeForm(UserData, (-1)) Else UserData.Show()  ' @23f9
    UserData.Text1.Method_38() ' 方法碼推測  ' @2435
    OpenFile.Method_32() ' 方法碼推測  ' @244d
    Exit Sub  ' @245d
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2465
End Sub

Sub File1_Click()  ' desc=6840
    ' PROCENTRY 參數描述子  ' @247a
    Dim N As Integer  ' @2486
    FileSpec = File1.FileName  ' @2496
    N = InStr(FileSpec, ".")  ' @24a8
    If (N = 0) Then Exit Sub  ' @24c0
    Ext = Left$?(FileSpec, (N + 1))  ' @24d2
    Text1.Text = ((Dir1.Path & "\") & File1.FileName)  ' @24e8
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @251a
End Sub

Sub Text1_KeyPress(Keyascii)  ' desc=6886
    ' PROCENTRY 參數描述子  ' @252f
    SavedPointer = Screen.MousePointer  ' @2543
    Screen.MousePointer = 11  ' @2553
    C = Chr$(Keyascii)  ' @2563
    Keyascii = Asc(C)  ' @256f
    If (C = Chr$(13)) Then  ' @257f
        Command1_Click()  ' @2591
        Keyascii = 0  ' @2599
        ' End If/Else 標記（kind35）  ' @25a1
    Screen.MousePointer = SavedPointer  ' @25a5
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @25b9
End Sub

