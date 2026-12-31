VERSION 5.00
Begin VB.Form add
   BackColor       =   &H00C0C0C0&
   Caption         =   "Bond Tracker"
   ControlBox      =   0   'False
   BeginProperty Font
      Name            =   "Helv"
      Size            =   9.6
      Charset         =   0   ' [generated]
      Weight          =   700   ' [inferred from flag]
      Underline       =   0
      Italic          =   0
      Strikethrough   =   0
   EndProperty
   ForeColor       =   &H00000000&
   Height          =   5088
   Icon            =   "add.frx":0000
   Left            =   1632
   LinkTopic       =   "Form3"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   2148
   Width           =   7644
   Begin VB.Label Label6
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Face Value"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00000000&
      Height          =   264
      Left            =   336
      TabIndex        =   11
      Top             =   84
      Width           =   1164
   End
   Begin VB.Label Label2
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Month"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00000000&
      Height          =   264
      Left            =   2352
      TabIndex        =   10
      Top             =   84
      Width           =   1164
   End
   Begin VB.Label Label4
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Year"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00000000&
      Height          =   264
      Left            =   4368
      TabIndex        =   9
      Top             =   84
      Width           =   1164
   End
   Begin SSList List6
      Height          =   30316
      Left            =   2616   ' [inferred: geometry from scan, prop slot absent]
      Top             =   1039
      Width           =   25928
   End
   Begin SSList SSList1
   End
   Begin SSList List1
      Height          =   53
      Left            =   8192   ' [inferred: geometry from scan, prop slot absent]
      Top             =   10496
      Width           =   12287
   End
   Begin SSList List3
   End
   Begin VB.CommandButton Command1
      Caption         =   "Save Entry"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   540
      Left            =   5628
      TabIndex        =   1
      Top             =   672
      Width           =   1812
   End
   Begin VB.CommandButton Command3
      Caption         =   "Add Another"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   540
      Left            =   5628
      TabIndex        =   16
      Top             =   1344
      Width           =   1812
   End
   Begin VB.CommandButton Command2
      Caption         =   "Cancel"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   540
      Left            =   5628
      TabIndex        =   2
      Top             =   2016
      Width           =   1836
   End
   Begin VB.Label Label3
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "$"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00404040&
      Height          =   252
      Left            =   84
      TabIndex        =   12
      Top             =   3276
      Width           =   216
   End
   Begin VB.TextBox Text7
      BeginProperty Font
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   408
      Left            =   336
      TabIndex        =   6
      Top             =   3276
      Width           =   1188
   End
   Begin VB.TextBox Text2
      BeginProperty Font
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   408
      Left            =   2100
      TabIndex        =   7
      Top             =   3276
      Width           =   1704
   End
   Begin VB.TextBox Text4
      BeginProperty Font
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   408
      Left            =   4452
      TabIndex        =   8
      Top             =   3276
      Width           =   1020
   End
   Begin VB.Label Label1
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Serial Number"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00000000&
      Height          =   336
      Left            =   1932
      TabIndex        =   9
      Top             =   3780
      Width           =   2184
   End
   Begin VB.Label Label11
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Bond Number"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00000000&
      Height          =   336
      Left            =   5376
      TabIndex        =   11
      Top             =   3780
      Width           =   1668
   End
   Begin VB.TextBox Text1
      BeginProperty Font
         Name            =   "Helv"
         Size            =   18
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   552
      Left            =   672
      TabIndex        =   0
      Top             =   4284
      Width           =   4548
   End
   Begin SSPanel Label3d1
      Alignment       =   7   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   2   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   1   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   "16"   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
         Size            =   13.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   516
      Left            =   5712
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   13   ' [inferred VBX prop name]
      Top             =   4284
      Width           =   1188
   End
   Begin VB.TextBox Text3
      BackColor       =   &H00C0C0C0&
      Height          =   348
      Left            =   168
      TabIndex        =   20
      Top             =   4368
      Width           =   348
   End
End
Attribute VB_Name = "add"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [add] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [add] [structural] prop_44 = 7 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [add] [structural] prop_45 = 7 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [add] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [List6] [VBX class SSList: requires the original .VBX; class name inferred from stream]
' [List6] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSList1] [VBX class SSList: requires the original .VBX; class name inferred from stream]
' [SSList1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [List1] [VBX class SSList: requires the original .VBX; class name inferred from stream]
' [List1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [List3] [VBX class SSList: requires the original .VBX; class name inferred from stream]
' [List3] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Label3d1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [Label3d1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（add） ===
    ' ENDPROC  ' @11bc

Sub List1_Click()  ' desc=3026
    ' PROCENTRY 參數描述子  ' @11cf
    SSList1.ListIndex = List1.ListIndex  ' @11db
    Text2.Text = List1.Text  ' @11ed
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1203
End Sub

Sub Command2_Click()  ' desc=3072
    ' PROCENTRY 參數描述子  ' @1218
    If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @1226
    Add.Method_32() ' 方法碼推測  ' @1262
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1276
End Sub

Sub Command1_Click()  ' desc=3118
    ' PROCENTRY 參數描述子  ' @128b
    SavedPointer = Screen.MousePointer  ' @1297
    Screen.MousePointer = 11  ' @12a7
    Form2.Caption = "Saving Bond.....Please Wait..."  ' @12b7
    ExplodeForm(Form2, (-1))  ' @12e9
    If (EditFlag = 1) Then TMP = TR  ' @12ff
    TR = Label3d1.Caption  ' @1319
    Serial(TR) = Text1.Text  ' @132d
    MM(TR) = Text2.Text  ' @1343
    YY(TR) = Text4.Text  ' @1359
    Value(TR) = (Text7.Text / 2#)  ' @1373
    If ((MM(TR) <> "") And (YY(TR) > 1)) Then  ' @1397
        List.Text1.Text = List.Text1.Text  ' @13c5
        List.Text2.Text = List.Text2.Text  ' @140b
        If (EditFlag = 1) Then  ' @1459
            TR = TMP  ' @1467
            List.Text3.Text = TR  ' @1473
            GoTo @14b3  ' @1493
    Else
        List.Text3.Text = Label3d1.Caption  ' @1499
        ' End If/Else 標記（kind35）  ' @14af
        EditFlag = 0  ' @14b3
        For I = 1# To List.List1.ListCount  ' @14bd
            List.List1.Method_6(0) ' 方法碼推測  ' @14d9
    Next ' 本體跳回 @14d9  ' @14f3
        Flag = 1#  ' @1503
        While (Flag <> 0#)  ' @150b
            Flag = 0#  ' @1519
            For I = 1# To (TR - 1)  ' @1521
                String1 = (((MM(I) & "1") & ",") & YY(I))  ' @153b
                String2 = (((MM((I + 1#)) & "1") & ",") & YY((I + 1#)))  ' @1579
                If (String1 > String2) Then  ' @15bf
                    TmpSerial = Serial(I)  ' @15d3
                    Serial(I) = Serial((I + 1#))  ' @15e5
                    Serial((I + 1#)) = TmpSerial  ' @1603
                    TmpMM = MM(I)  ' @1619
                    MM(I) = MM((I + 1#))  ' @162b
                    MM((I + 1#)) = TmpMM  ' @1649
                    TmpYY = YY(I)  ' @165f
                    YY(I) = YY((I + 1#))  ' @1673
                    YY((I + 1#)) = TmpYY  ' @1691
                    TmpValue = Value(I)  ' @16a9
                    Value(I) = Value((I + 1#))  ' @16bd
                    Value((I + 1#)) = TmpValue  ' @16db
                    Flag = 1#  ' @16f3
                    ' End If/Else 標記（kind35）  ' @16fb
        Next ' 本體跳回 @153b  ' @16ff
        Wend  ' @170b
        Open DataFile For mode2 As #1 ' Open（推測）  ' @1715
        For L = 1# To 800  ' @1723
            If (MM(L) = "") Then Exit For  ' @1737
            Value(L)  ' @1757
    Next ' 本體跳回 @1737  ' @179f
        DoEvents  ' @17ab
        For I = 1# To TR  ' @17b7
            List.List1.Method_4(((((Serial(I) & ",") & MM(I)) & ",") & YY(I))) ' 方法碼推測  ' @17cb
    Next ' 本體跳回 @17cb  ' @182b
        Form2.Method_32() ' 方法碼推測  ' @1837
        If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @1847
        Add.Method_32() ' 方法碼推測  ' @1883
        GoTo @18c3  ' @1895
    Else
    Form2.Method_32() ' 方法碼推測  ' @189b
    EmptyWarn.Show(Modal)  ' @18ab
    ' End If/Else 標記（kind35）  ' @18bf
    ComputeRate = ((Interest * 0.01) / 4#)  ' @18c5
    For I = 1# To TR  ' @18df
        For k = 1# To 12  ' @18f3
            If (MM(I) = Months(k)) Then Exit For  ' @1907
    Next ' 本體跳回 @1907  ' @192b
    MonthNum = k  ' @1937
    StartDay = 1  ' @1941
    90  ' @195d
    N = (N + 1#)  ' @1975
    Next ' 本體跳回 @1975  ' @1983
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @198f
    TotalValue = (TotalValue + CurrValue)  ' @19b9
    CurrValue = 0#  ' @19c9
    N = 0#  ' @19d1
    Next ' 本體跳回 @18f3  ' @19d9
    List.Text4.Text = TotalValue  ' @19e5
    List.Text5.Text = (Interest * 0.01)  ' @1a0d
    For I = 1# To TR  ' @1a3f
        Purchase = Value(I)  ' @1a53
    Next ' 本體跳回 @1a53  ' @1a6f
    List.Text1.Text = Purchase  ' @1a7b
    List.Text2.Text = (Purchase * 2#)  ' @1aa5
    List.Text3.Text = TR  ' @1ad3
    List.List1.ListIndex = (List.List1.ListCount - 1)  ' @1af3
    Screen.MousePointer = SavedPointer  ' @1b13
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1b27
End Sub

Sub List6_Click()  ' desc=3164
    ' PROCENTRY 參數描述子  ' @1b3c
    Text7.Text = List6.Text  ' @1b48
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1b5e
End Sub

Sub Check1_Click()  ' desc=3210
    ' PROCENTRY 參數描述子  ' @1b73
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1b83
End Sub

Sub Check2_Click()  ' desc=3256
    ' PROCENTRY 參數描述子  ' @1b98
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1ba8
End Sub

Sub Option1_Click()  ' desc=3302
    ' PROCENTRY 參數描述子  ' @1bbd
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1bd3
End Sub

Sub Form_Load()  ' desc=3348
    ' PROCENTRY 參數描述子  ' @1be8
    Months(1) = "January "  ' @1bf6
    Months(2) = "February "  ' @1c10
    Months(3) = "March "  ' @1c2c
    Months(4) = "April "  ' @1c44
    Months(5) = "May "  ' @1c5c
    Months(6) = "June "  ' @1c72
    Months(7) = "July "  ' @1c8a
    Months(8) = "August "  ' @1ca2
    Months(9) = "September "  ' @1cbc
    Months(10) = "October "  ' @1cd8
    Months(11) = "November "  ' @1cf2
    Months(12) = "December "  ' @1d10
    For I = 1# To 12  ' @1d38
        Add.List1.Method_4(Months(I)) ' 方法碼推測  ' @1d4c
        Add.SSList1.Method_4(I) ' 方法碼推測  ' @1d72
    Next ' 本體跳回 @1d4c  ' @1d92
    Add.List6.Method_4("25") ' 方法碼推測  ' @1da2
    Add.List6.Method_4("50") ' 方法碼推測  ' @1dc6
    Add.List6.Method_4("75") ' 方法碼推測  ' @1dea
    Add.List6.Method_4("100") ' 方法碼推測  ' @1e0e
    Add.List6.Method_4("200") ' 方法碼推測  ' @1e34
    Add.List6.Method_4("250") ' 方法碼推測  ' @1e5a
    Add.List6.Method_4("500") ' 方法碼推測  ' @1e80
    Add.List6.Method_4("1000") ' 方法碼推測  ' @1ea6
    Add.List6.Method_4("2000") ' 方法碼推測  ' @1ecc
    Add.List6.Method_4("5000") ' 方法碼推測  ' @1ef2
    Add.List6.Method_4("10000") ' 方法碼推測  ' @1f18
    years(1) = 0  ' @1f44
    For I = 0# To 100  ' @1f50
        years(I) = (1990 + I)  ' @1f64
        Add.List3.Method_4(years(I)) ' 方法碼推測  ' @1f80
    Next ' 本體跳回 @1f64  ' @1fa8
    If (WindowState = 0) Then  ' @1fb8
        Me.Move(((Screen.Width - Add.Width) / 2#), ((Screen.Height - Add.Height) / 2#))  ' @1fc8
        ' End If/Else 標記（kind35）  ' @2018
    BackColor = BKGNDGRAY  ' @201e
    FrameWidth = DEFAULTWIDTH  ' @2034
    PaintFrames(CTLRECESSED)  ' @203e
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2052
End Sub

Sub List3_Click()  ' desc=3394
    ' PROCENTRY 參數描述子  ' @2067
    Text4.Text = List3.Text  ' @2073
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @208d
End Sub

Sub PaintFrames(InOut)  ' desc=3440
    ' PROCENTRY 參數描述子  ' @20a2
    Me.Refresh ' 圖形更新（推測）  ' @20b8
    InOut = CTLRECESSED  ' @20c0
    InitCtl(List1, 1, 2)  ' @20ca
    InitCtl(Text2, 1, 2)  ' @20e2
    InitCtl(SSList1, 1, 2)  ' @20fa
    InitCtl(List3, 1, 2)  ' @2112
    InitCtl(Text4, 1, 2)  ' @212a
    InitCtl(List6, 1, 2)  ' @2142
    InitCtl(Text7, 1, 2)  ' @215a
    InitCtl(Text1, 1, 2)  ' @2174
    InitCtl(Label2, (-1), 2)  ' @218c
    InitCtl(Label4, (-1), 2)  ' @21a8
    InitCtl(Label6, (-1), 2)  ' @21c2
    InitCtl(Label1, (-1), 2)  ' @21dc
    InitCtl(Label11, (-1), 2)  ' @21f6
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2214
End Sub

Sub InitCtl(C, InOut, D)  ' desc=3486
    ' PROCENTRY 參數描述子  ' @2229
    HighLight(C, InOut, D)  ' @224f
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2267
End Sub

Sub Form_Paint()  ' desc=3532
    ' PROCENTRY 參數描述子  ' @227c
    PaintFrames(CTLRAISED)  ' @2288
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2298
End Sub

Sub Text1_KeyPress(KeyAscii)  ' desc=3578
    ' PROCENTRY 參數描述子  ' @22ad
    SavedPointer = Screen.MousePointer  ' @22c1
    Screen.MousePointer = 11  ' @22d1
    C = Chr$(KeyAscii)  ' @22e1
    KeyAscii = Asc(C)  ' @22ed
    CharCt = (Len(Text1.Text) + 1)  ' @22fb
    If (C = Chr$(8)) Then CharCt = (CharCt - 2)  ' @2315
    Text3.Text = CharCt  ' @2331
    If (C = Chr$(13)) Then  ' @2345
        Command1_Click()  ' @2357
        KeyAscii = 0  ' @235f
        ' End If/Else 標記（kind35）  ' @2367
    Screen.MousePointer = SavedPointer  ' @236b
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @237f
End Sub

Sub Command3_Click()  ' desc=3624
    ' PROCENTRY 參數描述子  ' @2394
    SavedPointer = Screen.MousePointer  ' @23a0
    Screen.MousePointer = 11  ' @23b0
    If (EditFlag = 1) Then TMP = TR  ' @23c2
    TR = Label3d1.Caption  ' @23dc
    Serial(TR) = Text1.Text  ' @23f0
    MM(TR) = Text2.Text  ' @2406
    YY(TR) = Text4.Text  ' @241c
    Value(TR) = (Text7.Text / 2#)  ' @2436
    If ((MM(TR) <> "") And (YY(TR) > 1)) Then  ' @245a
        Form2.Caption = "Saving Bond.....Please Wait..."  ' @2486
        ExplodeForm(Form2, (-1))  ' @24b8
        List.Text1.Text = List.Text1.Text  ' @24d2
        List.Text2.Text = List.Text2.Text  ' @2518
        If (EditFlag = 1) Then  ' @2566
            TR = TMP  ' @2574
            List.Text3.Text = TR  ' @2580
            GoTo @25c0  ' @25a0
    Else
        List.Text3.Text = Label3d1.Caption  ' @25a6
        ' End If/Else 標記（kind35）  ' @25bc
        EditFlag = 0  ' @25c0
        For I = 1# To List.List1.ListCount  ' @25ca
            List.List1.Method_6(0) ' 方法碼推測  ' @25e6
    Next ' 本體跳回 @25e6  ' @2600
        Flag = 1#  ' @2610
        While (Flag <> 0#)  ' @2618
            Flag = 0#  ' @2626
            For I = 1# To (TR - 1)  ' @262e
                String1 = (((MM(I) & "1") & ",") & YY(I))  ' @2648
                String2 = (((MM((I + 1#)) & "1") & ",") & YY((I + 1#)))  ' @2686
                If (String1 > String2) Then  ' @26cc
                    TmpSerial = Serial(I)  ' @26e0
                    Serial(I) = Serial((I + 1#))  ' @26f2
                    Serial((I + 1#)) = TmpSerial  ' @2710
                    TmpMM = MM(I)  ' @2726
                    MM(I) = MM((I + 1#))  ' @2738
                    MM((I + 1#)) = TmpMM  ' @2756
                    TmpYY = YY(I)  ' @276c
                    YY(I) = YY((I + 1#))  ' @2780
                    YY((I + 1#)) = TmpYY  ' @279e
                    TmpValue = Value(I)  ' @27b6
                    Value(I) = Value((I + 1#))  ' @27ca
                    Value((I + 1#)) = TmpValue  ' @27e8
                    Flag = 1#  ' @2800
                    ' End If/Else 標記（kind35）  ' @2808
        Next ' 本體跳回 @2648  ' @280c
        Wend  ' @2818
        Open DataFile For mode2 As #1 ' Open（推測）  ' @2822
        For L = 1# To 800  ' @2830
            If (MM(L) = "") Then Exit For  ' @2844
            Value(L)  ' @2864
    Next ' 本體跳回 @2844  ' @28ac
        DoEvents  ' @28b8
        For I = 1# To TR  ' @28c4
            List.List1.Method_4(((((Serial(I) & ",") & MM(I)) & ",") & YY(I))) ' 方法碼推測  ' @28d8
    Next ' 本體跳回 @28d8  ' @2938
        Form2.Method_32() ' 方法碼推測  ' @2946
        Text1.Method_38() ' 方法碼推測  ' @2958
        Label3d1.Caption = (TR + 1)  ' @296a
        For I = 1# To TR  ' @2980
            Purchase = Value(I)  ' @2994
    Next ' 本體跳回 @2994  ' @29b0
        List.Text1.Text = Purchase  ' @29bc
        List.Text2.Text = (Purchase * 2#)  ' @29e6
        List.Text3.Text = TR  ' @2a14
        List.List1.ListIndex = (-1)  ' @2a34
        ComputeRate = ((Interest * 0.01) / 4#)  ' @2a4c
        For I = 1# To TR  ' @2a66
            For k = 1# To 12  ' @2a7a
                If (MM(I) = Months(k)) Then Exit For  ' @2a8e
        Next ' 本體跳回 @2a8e  ' @2ab2
        MonthNum = k  ' @2abe
        StartDay = 1  ' @2ac8
        90  ' @2ae4
        N = (N + 1#)  ' @2afc
    Next ' 本體跳回 @2afc  ' @2b0a
        CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @2b16
        TotalValue = (TotalValue + CurrValue)  ' @2b40
        CurrValue = 0#  ' @2b50
        N = 0#  ' @2b58
        Next ' 本體跳回 @2a7a  ' @2b60
        List.Text4.Text = TotalValue  ' @2b6c
        List.Text5.Text = (Interest * 0.01)  ' @2b94
        Screen.MousePointer = SavedPointer  ' @2bc6
        GoTo @2c16  ' @2bd6
    Else
    Form2.Method_32() ' 方法碼推測  ' @2bdc
    Screen.MousePointer = SavedPointer  ' @2bec
    EmptyWarn.Show(Modal)  ' @2bfc
    ' End If/Else 標記（kind35）  ' @2c12
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2c22
End Sub

Sub SSList1_Click()  ' desc=3670
    ' PROCENTRY 參數描述子  ' @2c37
    List1.ListIndex = (Add.SSList1.Text - 1#)  ' @2c43
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2c63
End Sub

