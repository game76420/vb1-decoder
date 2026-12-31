VERSION 5.00
Begin VB.Form Graph
   BackColor       =   &H00C0C0C0&
   Caption         =   "Bond Tracker"
   BeginProperty Font
      Name            =   "Times New Roman"
      Size            =   8.4
      Charset         =   0   ' [generated]
      Weight          =   700   ' [inferred from flag]
      Underline       =   0
      Italic          =   0
      Strikethrough   =   0
   EndProperty
   ForeColor       =   &H00800000&
   Height          =   4752
   Icon            =   "Graph.frx":0000
   Left            =   1704
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   1920
   Width           =   7716
   Begin VB.Label YmaxLabel
      Alignment       =   1
      BackColor       =   &H00C0C0C0&
      Caption         =   "10000"
      ForeColor       =   &H00000000&
      Height          =   228
      Left            =   0
      TabIndex        =   2
      Top             =   84
      Width           =   924
   End
   Begin VB.PictureBox PlotPic
      BackColor       =   &H00FFFFFF&
      ForeColor       =   &H00800000&
      Height          =   3804
      Left            =   1008
      ScaleMode       =   1
      TabIndex        =   1
      TabStop         =   0   'False
      Top             =   168
      Width           =   6420
   End
   Begin SSMenu SSMenu1
      BevelDropdown   =   0   ' [inferred VBX prop name]
      BevelSelection  =   1   ' [inferred VBX prop name]
      BevelTopMenu    =   1   ' [inferred VBX prop name]
      DividerStyle    =   3   ' [inferred VBX prop name]
      DropDownStyle   =   1   ' [inferred VBX prop name]
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   264
      Left            =   252
      SelectionStyle  =   0   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      Top             =   420
      TopMenuStyle    =   2   ' [inferred VBX prop name]
      TopPicAlignment =   0   ' [inferred VBX prop name]
      Width           =   432
   End
   Begin SSPanel Ylabel
      Alignment       =   7   ' [inferred VBX prop name]
      AutoSize        =   -1   'True   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   2   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   1   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   " Values "   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   432
      Left            =   84
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   6   ' [inferred VBX prop name]
      Top             =   1932
      Width           =   804
   End
   Begin VB.Label YminLabel
      Alignment       =   1
      BackColor       =   &H00C0C0C0&
      Caption         =   "0"
      ForeColor       =   &H00000000&
      Height          =   276
      Left            =   420
      TabIndex        =   3
      Top             =   3780
      Width           =   444
   End
   Begin VB.Label XminLabel
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "0"
      ForeColor       =   &H00000000&
      Height          =   252
      Left            =   840
      TabIndex        =   4
      Top             =   4032
      Width           =   468
   End
   Begin VB.Label XmaxLabel
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "1000"
      ForeColor       =   &H00000000&
      Height          =   252
      Left            =   7056
      TabIndex        =   5
      Top             =   4032
      Width           =   564
   End
   Begin SSPanel Xlabel
      Alignment       =   7   ' [inferred VBX prop name]
      AutoSize        =   -1   'True   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   2   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   1   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   "SSPanel2"   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   432
      Left            =   3780
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   0   ' [inferred VBX prop name]
      Top             =   4116
      Width           =   948
   End
   Begin VB.CommandButton Command3
      Caption         =   "Exit"
      Height          =   360
      Left            =   5544
      TabIndex        =   0
      Top             =   4116
      Width           =   1008
   End
   Begin SSPanel SSPanel1
      Alignment       =   7   ' [inferred VBX prop name]
      AutoSize        =   -1   'True   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   2   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   1   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   " Standard "   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
         Size            =   12
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   432
      Left            =   84
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   8   ' [inferred VBX prop name]
      Top             =   4284
      Width           =   1332
   End
   Begin VB.Menu OptionsMenu
      Caption         =   "&Options"
      Begin VB.Menu Graphtypemenu
         Caption         =   "&Graph Type"
         Begin VB.Menu StandardMenu
            Caption         =   "Standard"
         End
         Begin VB.Menu AccumMenu
            Caption         =   "Accumulative Totals"
         End
      End
      Begin VB.Menu ExplanationMenu
         Caption         =   "Explanation"
         Begin VB.Menu ExpStandard
            Caption         =   "Standard"
         End
         Begin VB.Menu ExpAccum
            Caption         =   "Accumulative Totals"
         End
         Begin VB.Menu LegendMenu
            Caption         =   "Legend"
         End
      End
      Begin VB.Menu PrintGraph
         Caption         =   "&Print Graph"
      End
      Begin VB.Menu ExitMenu
         Caption         =   "&Exit"
      End
   End
End
Attribute VB_Name = "Graph"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Graph] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Graph] [structural] prop_44 = 7 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Graph] [structural] prop_45 = 7 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Graph] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [PlotPic] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [SSMenu1] [VBX class SSMenu: requires the original .VBX; class name inferred from stream]
' [SSMenu1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Ylabel] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [Ylabel] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Xlabel] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [Xlabel] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [OptionsMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [Graphtypemenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [ExplanationMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [ExitMenu] [event-tail] ff3 052645786974 (raw, not a design property)

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（Graph） ===
    ' ENDPROC  ' @101f

Sub Command3_Click()  ' desc=5628
    ' PROCENTRY 參數描述子  ' @1032
    If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @103e
    Graph.Method_32() ' 方法碼推測  ' @107a
    XMinLabel.Caption = ""  ' @108a
    XmaxLabel.Caption = ""  ' @109e
    YMinLabel.Caption = ""  ' @10b2
    YmaxLabel.Caption = ""  ' @10c6
    YLabel.Caption = ""  ' @10da
    XLabel.Caption = ""  ' @10ee
    PlotPic.Refresh ' 圖形更新（推測）  ' @1102
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @110e
End Sub

Sub DrawAxes()  ' desc=5674
    ' PROCENTRY 參數描述子  ' @1123
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @112f
End Sub

Sub Command5_Click()  ' desc=5720
    ' PROCENTRY 參數描述子  ' @1144
    SavedPointer = Screen.MousePointer  ' @1150
    Screen.MousePointer = 11  ' @1160
    Command3.visible = 0  ' @1170
    Graph.Method_0() ' 方法碼推測  ' @117e
    Printer.Method_34() ' 方法碼推測  ' @118e
    Command3.visible = (-1)  ' @119e
    Screen.MousePointer = SavedPointer  ' @11b0
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @11c0
End Sub

Sub InitCtl(C, Inout, D)  ' desc=5766
    ' PROCENTRY 參數描述子  ' @11d5
    HighLight(C, Inout, D)  ' @11fb
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1211
End Sub

Sub Form_Load()  ' desc=5812
    ' PROCENTRY 參數描述子  ' @1226
    If (WindowState = 0) Then  ' @1232
        Me.Move(((Screen.Width - Graph.Width) / 2#), ((Screen.Height - Graph.Height) / 2#))  ' @1242
        ' End If/Else 標記（kind35）  ' @1292
    BackColor = BKGNDGRAY  ' @1298
    FrameWidth = DEFAULTWIDTH  ' @12ae
    PaintFrames(CTLRECESSED)  ' @12b8
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @12c8
End Sub

Sub PaintFrames(Inout)  ' desc=5858
    ' PROCENTRY 參數描述子  ' @12dd
    Me.Refresh ' 圖形更新（推測）  ' @12f3
    Inout = CTLRECESSED  ' @12fb
    InitCtl(PlotPic, Inout, 3)  ' @1305
    InitCtl(YLabel, (-1), 1)  ' @131b
    PlotPic.Refresh()  ' @1335
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1347
End Sub

Sub Form_Paint()  ' desc=5904
    ' PROCENTRY 參數描述子  ' @135c
    PaintFrames(CTLRAISED)  ' @1368
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1378
End Sub

Sub Command1_Click()  ' desc=5950
    ' PROCENTRY 參數描述子  ' @138d
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1399
End Sub

Sub SSCommand1_Click()  ' desc=5996
    ' PROCENTRY 參數描述子  ' @13ae
    Graph.PlotPic.Autoredraw = (-1)  ' @13ba
    Graph.PlotPic.Refresh ' 圖形更新（推測）  ' @13ce
    Me.Refresh ' 圖形更新（推測）  ' @13de
    Xmin = 1#  ' @13e6
    count = TR  ' @13ee
    Ymax = 0#  ' @13fa
    For I = 1# To count  ' @1402
        TTLFace = 2  ' @1414
    Next ' 本體跳回 @1414  ' @1438
    Ymax = TTLFace  ' @1444
    Xmax = count  ' @144e
    Graph.PlotPic.Forecolor = 16711680  ' @1458
    Graph.XMinLabel.Caption = Xmin  ' @146e
    Graph.XmaxLabel.Caption = Xmax  ' @1484
    Graph.YMinLabel.Caption = 0  ' @149a
    Graph.YmaxLabel.Caption = Ymax  ' @14ae
    Graph.YLabel.Caption = " Accum. Value "  ' @14d6
    Graph.XLabel.Caption = " Bond Number "  ' @14fc
    Dim Vtic As Single: Dim Htic As Single  ' @1528
    Dim Shapefac As Single  ' @1542
    Graph.PlotPic.Forecolor = 12632256  ' @1552
    Graph.PlotPic.Scalemode = 1  ' @1568
    Shapefac = (Graph.PlotPic.Width / Graph.PlotPic.Height)  ' @157a
    Vtic = (0.02 * (Ymax - Ymin))  ' @159e
    Htic = (0.02 * (Xmax - Xmin))  ' @15bc
    (Ymin - Vtic)  ' @15da
    If (Ymax < 50) Then Z = 1#  ' @1612
    If (Ymax > 50) Then Z = 10#  ' @162a
    If (Ymax > 200) Then Z = 25  ' @1642
    If (Ymax > 499) Then Z = 50  ' @165e
    If (Ymax > 1000) Then Z = 100  ' @167a
    Z  ' @1696
    Graph.PlotPic.Line ((Xmin - Htic), (Ymin + I))-((Xmax + Htic), (Ymin + I))  ' @16ac
    Next ' 本體跳回 @16ac  ' @16ea
    For I = 0# To Xmax  ' @16f6
        Graph.PlotPic.Line ((Xmin + I), (Ymin - Vtic))-((Xmin + I), (Ymax + Vtic))  ' @1708
    Next ' 本體跳回 @1708  ' @1746
    Graph.PlotPic.Line (Xmax, (Ymin - Vtic))-(Xmax, (Ymin + Vtic))  ' @1752
    For I = 1# To count  ' @1784
        Graph.PlotPic.Line ((Xmin + I), (Ymin - Vtic))-((Xmin + I), (Ymin + Vtic))  ' @1796
    Next ' 本體跳回 @1796  ' @17d4
    Graph.PlotPic.Line ((Xmin - Htic), Ymax)-((Xmin + Htic), Ymax)  ' @17e0
    I.Line (1#, Ymax)-(Z.PlotPic, (Xmin - Htic)), (Ymin + I)  ' @1812
    Next ' 本體跳回 @1828  ' @1866
    Graph.PlotPic.CurrentX = 1  ' @1874
    Graph.PlotPic.CurrentY = Value(1)  ' @1888
    Graph.PlotPic.Forecolor = 16711680  ' @18a6
    TTLFace = 0#  ' @18bc
    For I = 1# To count  ' @18c4
        TTLFace = 2  ' @18d6
        Graph.PlotPic.Line (I, TTLFace) ' 座標未全還原  ' @18fa
        Graph.PlotPic.Circle (I, TTLFace, 0.05)  ' @1916
    Next ' 本體跳回 @18d6  ' @193a
    Graph.PlotPic.CurrentX = 1  ' @194a
    Graph.PlotPic.CurrentY = Value(1)  ' @195e
    Graph.PlotPic.Forecolor = 255  ' @1976
    TTLPurch = 0#  ' @198c
    For I = 1# To count  ' @1994
        TTLPurch = Value(I)  ' @19a6
        Graph.PlotPic.Line (I, TTLPurch) ' 座標未全還原  ' @19c2
        Graph.PlotPic.Circle (I, TTLPurch, 0.05)  ' @19de
    Next ' 本體跳回 @19a6  ' @1a02
    Graph.PlotPic.CurrentX = 1  ' @1a12
    ComputeRate = ((Interest * 0.01) / 4#)  ' @1a26
    For k = 1# To 12  ' @1a40
        If (MM(1) = Months(k)) Then Exit For  ' @1a54
    Next ' 本體跳回 @1a54  ' @1a74
    MonthNum = k  ' @1a80
    StartDay = 1  ' @1a8a
    90  ' @1aa2
    N = (N + 1#)  ' @1aba
    Next ' 本體跳回 @1aba  ' @1ac8
    StartY = ((Value(1) * (1# + (N * ComputeRate))) * 1#)  ' @1ad4
    Graph.PlotPic.CurrentY = StartY  ' @1afa
    N = 0#  ' @1b0e
    Graph.PlotPic.Forecolor = 0  ' @1b16
    TTLInterest = 0#  ' @1b2c
    For I = 1# To TR  ' @1b34
        ComputeRate = ((Interest * 0.01) / 4#)  ' @1b48
        For k = 1# To 12  ' @1b62
            If (MM(I) = Months(k)) Then Exit For  ' @1b76
    Next ' 本體跳回 @1b76  ' @1b9a
    MonthNum = k  ' @1ba6
    StartDay = 1  ' @1bb0
    90  ' @1bcc
    N = (N + 1#)  ' @1be4
    Next ' 本體跳回 @1be4  ' @1bf2
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @1bfe
    TTLInterest = (TTLInterest + CurrValue)  ' @1c28
    Graph.PlotPic.Line (I, TTLInterest) ' 座標未全還原  ' @1c38
    Graph.PlotPic.Circle (I, TTLInterest, 0.05)  ' @1c54
    CurrValue = 0#  ' @1c78
    N = 0#  ' @1c80
    Next ' 本體跳回 @1b48  ' @1c88
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1c96
End Sub

Sub AccumMenu_Click()  ' desc=6042
    ' PROCENTRY 參數描述子  ' @1cab
    Graph.PlotPic.Autoredraw = (-1)  ' @1cb7
    Graph.PlotPic.Refresh ' 圖形更新（推測）  ' @1ccb
    Me.Refresh ' 圖形更新（推測）  ' @1cdb
    Xmin = 1#  ' @1ce3
    count = TR  ' @1ceb
    Ymax = 0#  ' @1cf7
    For I = 1# To count  ' @1cff
        TTLFace = 2  ' @1d11
    Next ' 本體跳回 @1d11  ' @1d35
    Ymax = TTLFace  ' @1d41
    Xmax = count  ' @1d4b
    Graph.PlotPic.Forecolor = 16711680  ' @1d55
    Graph.XMinLabel.Caption = Xmin  ' @1d6b
    Graph.XmaxLabel.Caption = Xmax  ' @1d81
    Graph.YMinLabel.Caption = 0  ' @1d97
    Graph.YmaxLabel.Caption = Ymax  ' @1dab
    Graph.YLabel.Caption = " Value "  ' @1dd3
    Graph.XLabel.Caption = " Bond Number "  ' @1df3
    Graph.SSPanel1.Caption = " Accumulative Totals "  ' @1e19
    Dim Vtic As Single: Dim Htic As Single  ' @1e4d
    Dim Shapefac As Single  ' @1e67
    Graph.PlotPic.Forecolor = 12632256  ' @1e77
    Graph.PlotPic.Scalemode = 1  ' @1e8d
    Shapefac = (Graph.PlotPic.Width / Graph.PlotPic.Height)  ' @1e9f
    Vtic = (0.02 * (Ymax - Ymin))  ' @1ec3
    Htic = (0.02 * (Xmax - Xmin))  ' @1ee1
    (Ymin - Vtic)  ' @1eff
    If (Ymax < 50) Then Z = 1#  ' @1f37
    If (Ymax > 50) Then Z = 10#  ' @1f4f
    If (Ymax > 200) Then Z = 25  ' @1f67
    If (Ymax > 499) Then Z = 50  ' @1f83
    If (Ymax > 1000) Then Z = 100  ' @1f9f
    Z  ' @1fbb
    Graph.PlotPic.Line ((Xmin - Htic), (Ymin + I))-((Xmax + Htic), (Ymin + I))  ' @1fd1
    Next ' 本體跳回 @1fd1  ' @200f
    For I = 0# To Xmax  ' @201b
        Graph.PlotPic.Line ((Xmin + I), (Ymin - Vtic))-((Xmin + I), (Ymax + Vtic))  ' @202d
    Next ' 本體跳回 @202d  ' @206b
    Graph.PlotPic.Line (Xmax, (Ymin - Vtic))-(Xmax, (Ymin + Vtic))  ' @2077
    For I = 1# To count  ' @20a9
        Graph.PlotPic.Line ((Xmin + I), (Ymin - Vtic))-((Xmin + I), (Ymin + Vtic))  ' @20bb
    Next ' 本體跳回 @20bb  ' @20f9
    Graph.PlotPic.Line ((Xmin - Htic), Ymax)-((Xmin + Htic), Ymax)  ' @2105
    Z  ' @2137
    Graph.PlotPic.Line ((Xmin - Htic), (Ymin + I))-((Xmin + Htic), (Ymin + I))  ' @214d
    Next ' 本體跳回 @214d  ' @218b
    Graph.PlotPic.CurrentX = 1  ' @2199
    Graph.PlotPic.CurrentY = Value(1)  ' @21ad
    Graph.PlotPic.Forecolor = 16711680  ' @21cb
    TTLFace = 0#  ' @21e1
    For I = 1# To count  ' @21e9
        TTLFace = 2  ' @21fb
        Graph.PlotPic.Line (I, TTLFace) ' 座標未全還原  ' @221f
        Graph.PlotPic.Circle (I, TTLFace, 0.05)  ' @223b
    Next ' 本體跳回 @21fb  ' @225f
    Graph.PlotPic.CurrentX = 1  ' @226f
    Graph.PlotPic.CurrentY = Value(1)  ' @2283
    Graph.PlotPic.Forecolor = 255  ' @229b
    TTLPurch = 0#  ' @22b1
    For I = 1# To count  ' @22b9
        TTLPurch = Value(I)  ' @22cb
        Graph.PlotPic.Line (I, TTLPurch) ' 座標未全還原  ' @22e7
        Graph.PlotPic.Circle (I, TTLPurch, 0.05)  ' @2303
    Next ' 本體跳回 @22cb  ' @2327
    Graph.PlotPic.CurrentX = 1  ' @2337
    ComputeRate = ((Interest * 0.01) / 4#)  ' @234b
    For k = 1# To 12  ' @2365
        If (MM(1) = Months(k)) Then Exit For  ' @2379
    Next ' 本體跳回 @2379  ' @2399
    MonthNum = k  ' @23a5
    StartDay = 1  ' @23af
    N = (Now + 90)  ' @23c7
    Next ' 本體跳回 @23df  ' @23ed
    StartY = ((Value(1) * (1# + (N * ComputeRate))) * 1#)  ' @23f9
    Graph.PlotPic.CurrentY = StartY  ' @241f
    N = 0#  ' @2433
    Graph.PlotPic.Forecolor = 0  ' @243b
    TTLInterest = 0#  ' @2451
    For I = 1# To TR  ' @2459
        ComputeRate = ((Interest * 0.01) / 4#)  ' @246d
        For k = 1# To 12  ' @2487
            If (MM(I) = Months(k)) Then Exit For  ' @249b
    Next ' 本體跳回 @249b  ' @24bf
    MonthNum = k  ' @24cb
    StartDay = 1  ' @24d5
    90  ' @24f1
    N = (N + 1#)  ' @2509
    Next ' 本體跳回 @2509  ' @2517
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @2523
    TTLInterest = (TTLInterest + CurrValue)  ' @254d
    Graph.PlotPic.Line (I, TTLInterest) ' 座標未全還原  ' @255d
    Graph.PlotPic.Circle (I, TTLInterest, 0.05)  ' @2579
    CurrValue = 0#  ' @259d
    N = 0#  ' @25a5
    Next ' 本體跳回 @246d  ' @25ad
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @25bd
End Sub

Sub ExpStandard_Click()  ' desc=6088
    ' PROCENTRY 參數描述子  ' @25d2
    NL = (Chr$(13) & Chr$(10))  ' @25de
    Message = ("STANDARD GRAPH EXPLANANTION" & NL)  ' @25f0
    Message = ((Message & "") & NL)  ' @2620
    Message = (Message & " This graph plots the different values of your bonds in chronological")  ' @263a
    Message = (Message & " order. The oldest bonds are to the left and the newest are to the right.")  ' @2694
    Message = (Message & " Each row of three vertical dots is one bond. The red line shows what the")  ' @26f2
    Message = (Message & " bonds cost you. The blue line plots the face value of the bonds and the")  ' @2750
    Message = (Message & " black line is what each bond is approximately worth today. The older")  ' @27ac
    Message = (Message & " the bond, then the higher it's black dot position will be. If all of")  ' @2806
    Message = (Message & " your bonds are the same face value, then the red and blue lines will")  ' @2860
    Message = (Message & " be flat. The black line will be higher on the left and slope downward")  ' @28ba
    Message = ((Message & " as your bonds become more recently issued.") & NL)  ' @2914
    Tmp = MsgBox(Message)  ' @295c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2970
End Sub

Sub PrintGraph_Click()  ' desc=6134
    ' PROCENTRY 參數描述子  ' @2985
    Wht = 16777215  ' @2991
    OldColor = Graph.BackColor  ' @299d
    SavedPointer = Screen.MousePointer  ' @29ad
    Screen.MousePointer = 11  ' @29bd
    Graph.BackColor = Wht  ' @29cf
    YmaxLabel.BackColor = Wht  ' @29df
    YMinLabel.BackColor = Wht  ' @29ef
    XmaxLabel.BackColor = Wht  ' @2a03
    XMinLabel.BackColor = Wht  ' @2a13
    Command3.visible = 0  ' @2a27
    Graph.Method_0() ' 方法碼推測  ' @2a35
    Printer.Method_34() ' 方法碼推測  ' @2a45
    Graph.BackColor = OldColor  ' @2a57
    YmaxLabel.BackColor = OldColor  ' @2a67
    YMinLabel.BackColor = OldColor  ' @2a77
    XmaxLabel.BackColor = OldColor  ' @2a8b
    XMinLabel.BackColor = OldColor  ' @2a9b
    Command3.visible = (-1)  ' @2aaf
    Screen.MousePointer = SavedPointer  ' @2abf
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2ad1
End Sub

Sub LegendMenu_Click()  ' desc=6180
    ' PROCENTRY 參數描述子  ' @2ae6
    NL = (Chr$(13) & Chr$(10))  ' @2af2
    Message = ("Blue   (Top Line)    = Face Value of Bonds" & NL)  ' @2b04
    Message = ((Message & "Black  (Middle Line) = Current Value of Bonds") & NL)  ' @2b42
    Message = ((Message & "Red    (Bottom Line) = Purchase Price of Bonds") & NL)  ' @2b8a
    Tmp = MsgBox(Message)  ' @2bd4
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2be8
End Sub

Sub StandardMenu_Click()  ' desc=6226
    ' PROCENTRY 參數描述子  ' @2bfd
    Graph.PlotPic.Autoredraw = (-1)  ' @2c09
    Graph.PlotPic.Refresh ' 圖形更新（推測）  ' @2c1d
    Me.Refresh ' 圖形更新（推測）  ' @2c2d
    Xmin = 1#  ' @2c35
    count = TR  ' @2c3d
    Ymax = 0#  ' @2c49
    For I = 1# To count  ' @2c51
        If Ymax Then Ymax = 2  ' @2c63
    Next ' 本體跳回 @2c63  ' @2c9b
    Xmax = count  ' @2ca7
    Graph.PlotPic.Forecolor = 16711680  ' @2cb1
    Graph.XMinLabel.Caption = Xmin  ' @2cc7
    Graph.XmaxLabel.Caption = Xmax  ' @2cdd
    Graph.YMinLabel.Caption = Ymin  ' @2cf3
    Graph.YmaxLabel.Caption = Ymax  ' @2d09
    Graph.YLabel.Caption = " Value "  ' @2d2f
    Graph.XLabel.Caption = " Bond Number "  ' @2d4f
    Graph.SSPanel1.Caption = " Standard Graph "  ' @2d75
    Dim Vtic As Single: Dim Htic As Single  ' @2da1
    Dim Shapefac As Single  ' @2dbb
    Graph.PlotPic.Forecolor = 12632256  ' @2dcb
    Graph.PlotPic.Scalemode = 1  ' @2de1
    Shapefac = (Graph.PlotPic.Width / Graph.PlotPic.Height)  ' @2df3
    Vtic = (0.02 * (Ymax - Ymin))  ' @2e17
    Htic = (0.02 * (Xmax - Xmin))  ' @2e35
    (Ymin - Vtic)  ' @2e53
    If (Ymax < 50) Then Z = 1#  ' @2e8b
    If (Ymax > 50) Then Z = 10#  ' @2ea3
    If (Ymax > 200) Then Z = 25  ' @2ebb
    If (Ymax > 499) Then Z = 50  ' @2ed7
    If (Ymax > 1000) Then Z = 100  ' @2ef3
    Z  ' @2f0f
    Graph.PlotPic.Line ((Xmin - Htic), (Ymin + I))-((Xmax + Htic), (Ymin + I))  ' @2f25
    Next ' 本體跳回 @2f25  ' @2f63
    For I = 0# To Xmax  ' @2f6f
        Graph.PlotPic.Line ((Xmin + I), (Ymin - Vtic))-((Xmin + I), (Ymax + Vtic))  ' @2f81
    Next ' 本體跳回 @2f81  ' @2fbf
    Graph.PlotPic.Line (Xmax, (Ymin - Vtic))-(Xmax, (Ymin + Vtic))  ' @2fcb
    For I = 1# To count  ' @2ffd
        Graph.PlotPic.Line ((Xmin + I), (Ymin - Vtic))-((Xmin + I), (Ymin + Vtic))  ' @300f
    Next ' 本體跳回 @300f  ' @304d
    Graph.PlotPic.Line ((Xmin - Htic), Ymax)-((Xmin + Htic), Ymax)  ' @3059
    Z  ' @308b
    Graph.PlotPic.Line ((Xmin - Htic), (Ymin + I))-((Xmin + Htic), (Ymin + I))  ' @30a1
    Next ' 本體跳回 @30a1  ' @30df
    Graph.PlotPic.CurrentX = 1  ' @30ed
    Graph.PlotPic.CurrentY = Value(1)  ' @3101
    Graph.PlotPic.Forecolor = 16711680  ' @311f
    For I = 1# To count  ' @3135
        Graph.PlotPic.Line (I, Value(I), 2) ' 座標未全還原  ' @3147
        Graph.PlotPic.Circle (I, Value(I), 2, 0.05)  ' @3173
    Next ' 本體跳回 @3147  ' @31a7
    Graph.PlotPic.CurrentX = 1  ' @31b7
    Graph.PlotPic.CurrentY = Value(1)  ' @31cb
    Graph.PlotPic.Forecolor = 255  ' @31e3
    For I = 1# To count  ' @31f9
        Graph.PlotPic.Line (I, Value(I)) ' 座標未全還原  ' @320b
        Graph.PlotPic.Circle (I, Value(I), 0.05)  ' @3231
    Next ' 本體跳回 @320b  ' @325f
    Graph.PlotPic.CurrentX = 1  ' @326f
    ComputeRate = ((Interest * 0.01) / 4#)  ' @3283
    For k = 1# To 12  ' @329d
        If (MM(1) = Months(k)) Then Exit For  ' @32b1
    Next ' 本體跳回 @32b1  ' @32d1
    MonthNum = k  ' @32dd
    StartDay = 1  ' @32e7
    slot_2f28(slot_24e3(90)) = Now  ' @32ff
    Next ' 本體跳回 @3317  ' @3325
    StartY = ((Value(1) * (1# + (N * ComputeRate))) * 1#)  ' @3331
    Graph.PlotPic.CurrentY = StartY  ' @3357
    N = 0#  ' @336b
    Graph.PlotPic.Forecolor = 0  ' @3373
    For I = 1# To TR  ' @3389
        ComputeRate = ((Interest * 0.01) / 4#)  ' @339d
        For k = 1# To 12  ' @33b7
            If (MM(I) = Months(k)) Then Exit For  ' @33cb
    Next ' 本體跳回 @33cb  ' @33ef
    MonthNum = k  ' @33fb
    StartDay = 1  ' @3405
    90  ' @3421
    N = (N + 1#)  ' @3439
    Next ' 本體跳回 @3439  ' @3447
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @3453
    Graph.PlotPic.Line (I, CurrValue) ' 座標未全還原  ' @347d
    Graph.PlotPic.Circle (I, CurrValue, 0.05)  ' @3499
    CurrValue = 0#  ' @34bd
    N = 0#  ' @34c5
    Next ' 本體跳回 @339d  ' @34cd
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @34db
End Sub

Sub ExitMenu_Click()  ' desc=6272
    ' PROCENTRY 參數描述子  ' @34f0
    If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @34fc
    Graph.Method_32() ' 方法碼推測  ' @3538
    XMinLabel.Caption = ""  ' @3548
    XmaxLabel.Caption = ""  ' @355c
    YMinLabel.Caption = ""  ' @3570
    YmaxLabel.Caption = ""  ' @3584
    YLabel.Caption = ""  ' @3598
    XLabel.Caption = ""  ' @35ac
    PlotPic.Refresh ' 圖形更新（推測）  ' @35c0
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @35ce
End Sub

Sub ExpAccum_Click()  ' desc=6318
    ' PROCENTRY 參數描述子  ' @35e3
    NL = (Chr$(13) & Chr$(10))  ' @35ef
    Message = ("ACCUMULATIVE TOTALS GRAPH EXPLANANTION" & NL)  ' @3601
    Message = ((Message & "") & NL)  ' @363b
    Message = (Message & " This graph plots the values of your bonds as you acquire them. It")  ' @3655
    Message = (Message & " shows the accumulated value of all your bonds from the first to the last.")  ' @36ab
    Message = (Message & " Each row of three vertical dots is one bond. The red line shows what the")  ' @3709
    Message = (Message & " total of the bonds cost you. The blue line plots the total face value of")  ' @3767
    Message = (Message & " the bonds and the black line is the current value of all your bonds")  ' @37c5
    Message = (Message & " For example, your purchase you first $100,then you purchase your next")  ' @381d
    Message = (Message & " $100 bond. You now have two bonds totalling $200 Face Value, $100 in")  ' @3877
    Message = ((Message & " purchase price with a current value totaling somewhere in between.") & NL)  ' @38d1
    Tmp = MsgBox(Message)  ' @392f
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @3945
End Sub

