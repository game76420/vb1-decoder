VERSION 5.00
Begin VB.Form PrtForm
   BackColor       =   &H00C0C0C0&
   Caption         =   "Bond Tracker"
   ControlBox      =   0   'False
   ForeColor       =   &H00400000&
   Height          =   4908
   Icon            =   "PrtForm.frx":0000
   Left            =   2532
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   2244
   Width           =   7572
   Begin SSList SSList1
   End
   Begin SSMenu SSMenu1
      BevelDropdown   =   0   ' [inferred VBX prop name]
      BevelSelection  =   1   ' [inferred VBX prop name]
      BevelTopMenu    =   1   ' [inferred VBX prop name]
      DividerStyle    =   3   ' [inferred VBX prop name]
      DropDownStyle   =   1   ' [inferred VBX prop name]
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   252
      Left            =   7680
      SelectionStyle  =   0   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      Top             =   120
      TopMenuStyle    =   2   ' [inferred VBX prop name]
      TopPicAlignment =   0   ' [inferred VBX prop name]
      Width           =   612
   End
   Begin VB.Menu PrintMenu
      Caption         =   "&Print"
      Begin VB.Menu Setup
         Caption         =   "Printer &Setup"
      End
      Begin VB.Menu PrintFile
         Caption         =   "&Print"
      End
   End
   Begin VB.Menu EndForm
      Caption         =   "&Exit"
   End
   Begin VB.Menu HelpMenu
      Caption         =   "&Help"
   End
End
Attribute VB_Name = "PrtForm"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [PrtForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [PrtForm] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [PrtForm] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [PrtForm] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [SSList1] [VBX class SSList: requires the original .VBX; class name inferred from stream]
' [SSList1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSMenu1] [VBX class SSMenu: requires the original .VBX; class name inferred from stream]
' [SSMenu1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [PrintMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [EndForm] [event-tail] ff3 052645786974 (raw, not a design property)
' [HelpMenu] [event-tail] ff3 052648656c70 (raw, not a design property)

' [declare unresolved] Declare Function GetProfileString Lib "KERNEL" (ByVal ? As String, ByVal D As String, ByVal ? As String, ByVal ReleaseDC As String, ByVal ? As Integer) As Integer
' [declare unresolved] Declare Function DoPrinterSetup Lib "PSETUP.DLL" (ByVal ? As Integer, ByVal ? As String, ByVal X1 As String) As Integer

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てPrtForm ===
    ' Declare 癘魁ǎ Declare 睲虫  ' @0d7f
    ' Declare 癘魁ǎ Declare 睲虫  ' @0dc7
    ' ENDPROC  ' @0df7

Sub Command1_Click()  ' desc=6986
    ' PROCENTRY 把计磞瓃  ' @0e0a
    If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @0e16
    PrtForm.Method_32() ' よ猭絏崩代  ' @0e52
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0e62
End Sub

Sub Command2_Click()  ' desc=7032
    ' PROCENTRY 把计磞瓃  ' @0e77
    Printdata(1)  ' @0e83
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0e93
End Sub

Sub Command3_Click()  ' desc=7078
    ' PROCENTRY 把计磞瓃  ' @0ea8
    Printdata(0)  ' @0eb4
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0ec4
End Sub

Sub Command4_Click()  ' desc=7124
    ' PROCENTRY 把计磞瓃  ' @0ed9
    SavedPointer = Screen.MousePointer  ' @0ee5
    Screen.MousePointer = 11  ' @0ef5
    Printer.Fontsize = 12  ' @0f07
    CT = TR  ' @0f17
    Printer.Print "  "; ' Print崩代  ' @0f23
    Printer.Print " Number   Serial Number     Issue Date", 39, "Purchase  Current       Face         Date of"; ' Print崩代  ' @0f39
    Printer.Print 40, "Price        Value        Value         Maturity"; ' Print崩代  ' @0fb1
    Printer.Print " _____________________________________________________________________________"; ' Print崩代  ' @0ffd
    Screenlimit = CT  ' @1061
    If (CT < Screenlimit) Then Screenlimit = CT  ' @106d
    Currentct = Screenlimit  ' @1085
    For I = 1# To Screenlimit  ' @1093
        ComputeRate = ((Interest * 0.01) / 4#)  ' @10a5
        For k = 1# To 12  ' @10bf
            If (MM(I) = Months(k)) Then Exit For  ' @10d3
    Next ' セ砰铬 @10d3  ' @10f7
    MonthNum = k  ' @1103
    StartDay = 1  ' @110d
    90  ' @1129
    N = (N + 1#)  ' @1141
    Next ' セ砰铬 @1141  ' @114f
    MatureDate = 0#  ' @115b
    MatureYrs = (72 / ComputeRate)  ' @1163
    MatureDate = (1 + MatureYrs)  ' @1175
    MMString = "mmm"  ' @1199
    YYString = " yyyy"  ' @11b1
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @11cb
    CurrVal = "$###,##0.00"  ' @11f5
    Value2 = "$####"  ' @1215
    Valu = "$####"  ' @123f
    If (MM(I) <> "") Then Printer.Print 1, I, 6, Serial(I), 23, MM(I), 35, YY(I), 41, Valu, 48, CurrVal, 58, Value2, 66, MMString, 71, YYString; ' Print崩代  ' @1261
    CurrValue = 0#  ' @131d
    N = 0#  ' @1325
    Next ' セ砰铬 @10a5  ' @132d
    Printer.Method_34() ' よ猭絏崩代  ' @133d
    Screen.MousePointer = SavedPointer  ' @134d
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @135d
End Sub

Sub Form_Load()  ' desc=7170
    ' PROCENTRY 把计磞瓃  ' @1372
    If (WindowState = 0) Then  ' @137e
        Me.Move(((Screen.Width - PrtForm.Width) / 2#), ((Screen.Height - PrtForm.Height) / 2#))  ' @138e
        ' End If/Else 夹癘kind35  ' @13de
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @13e4
End Sub

Sub Printdata(NextPrev)  ' desc=7216
    ' PROCENTRY 把计磞瓃  ' @13f9
    SavedPointer = Screen.MousePointer  ' @140d
    Screen.MousePointer = 11  ' @141d
    CT = TR  ' @142d
    PrtForm.Refresh ' 瓜穝崩代  ' @143d
    PrtForm.Print "  "; ' Print崩代  ' @1449
    PrtForm.Print " Number   Serial Number     Issue Date", 39, "Purchase  Current       Face         Date of"; ' Print崩代  ' @145f
    PrtForm.Print 40, "Price        Value        Value         Maturity"; ' Print崩代  ' @14d7
    PrtForm.Print " _____________________________________________________________________________"; ' Print崩代  ' @1523
    Screenlimit = 19  ' @1585
    If (NextPrev = 1) Then  ' @1593
        If (CT < Screenlimit) Then Screenlimit = CT  ' @15a1
        Begin = (LastPrinted + 1#)  ' @15b9
        If (Begin > TR) Then Begin = 1#  ' @15c7
        ScreenFill = ((Begin + Screenlimit) - 1#)  ' @15df
        ' End If/Else 夹癘kind35  ' @15f3
    If (NextPrev = 0) Then  ' @15f9
        Begin = ((LastPrinted - (Screenlimit * 2#)) + 1#)  ' @1607
        If (Begin < 1#) Then Begin = 1#  ' @161f
        ScreenFill = ((Begin + Screenlimit) - 1#)  ' @1633
        ' End If/Else 夹癘kind35  ' @1647
    For I = Begin To ScreenFill  ' @164d
        ComputeRate = ((Interest * 0.01) / 4#)  ' @1661
        For k = 1# To 12  ' @167b
            If (MM(I) = Months(k)) Then Exit For  ' @168f
    Next ' セ砰铬 @168f  ' @16b3
    MonthNum = k  ' @16bf
    StartDay = 1  ' @16c9
    90  ' @16e5
    N = (N + 1#)  ' @16fd
    Next ' セ砰铬 @16fd  ' @170b
    MatureDate = 0#  ' @1717
    MatureYrs = (72 / ComputeRate)  ' @171f
    MatureDate = (1 + MatureYrs)  ' @1731
    MMString = "mmm"  ' @1755
    YYString = " yyyy"  ' @176d
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @1787
    CurrVal = "$###,##0.00"  ' @17b1
    Value2 = "$####"  ' @17d1
    Valu = "$####"  ' @17fb
    If (MM(I) <> "") Then PrtForm.Print 1, I, 6, Serial(I), 23, MM(I), 35, YY(I), 41, Valu, 48, CurrVal, 58, Value2, 66, MMString, 71, YYString; ' Print崩代  ' @181d
    CurrValue = 0#  ' @18d9
    N = 0#  ' @18e1
    LastPrinted = I  ' @18e9
    Next ' セ砰铬 @1661  ' @18f3
    Screen.MousePointer = SavedPointer  ' @18ff
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1911
End Sub

Sub HelpMenu_Click()  ' desc=7262
    ' PROCENTRY 把计磞瓃  ' @1926
    On Error GoTo @19b2 ' 崩代  ' @1932
    Tmp = RuntimeFn_9("WinHelp.Exe", 1)  ' @1938
    RuntimeFn_0("Windows Help")  ' @195e
    SendKeys("%FOBonds.Hlp{Enter}")  ' @1980
    Exit Sub  ' @19aa
    Tmp = MsgBox("There was a problem opening Bond Tracker Help")  ' @19b8
    Exit Sub  ' @19fe
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1a06
End Sub

Sub EndForm_Click()  ' desc=7308
    ' PROCENTRY 把计磞瓃  ' @1a1b
    If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @1a27
    PrtForm.Method_32() ' よ猭絏崩代  ' @1a63
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1a73
End Sub

Sub PrintFile_Click()  ' desc=7354
    ' PROCENTRY 把计磞瓃  ' @1a88
    SavedPointer = Screen.MousePointer  ' @1a94
    Screen.MousePointer = 11  ' @1aa4
    Printer.Fontname = Font  ' @1ab4
    Printer.Fontsize = List.List1.Fontsize  ' @1ac4
    UserFile = (Right$?(1, (Len(Datafile) - 3)) & "USR")  ' @1adc
    Open UserFile For mode1 As #1 ' Open崩代  ' @1b08
    Print #1, UserName ' Print#崩代  ' @1b16
    Print #1, UserAddress ' Print#崩代  ' @1b26
    Print #1, UserCity ' Print#崩代  ' @1b36
    Print #1, UserState ' Print#崩代  ' @1b46
    Print #1, UserZip ' Print#崩代  ' @1b56
    Print #1, UserSSN ' Print#崩代  ' @1b66
    DoEvents  ' @1b76
    Printer.Print "Bonds Issued to: ", 20, UserName; ' Print崩代  ' @1b82
    Printer.Print 20, UserAddress; ' Print崩代  ' @1bb6
    Printer.Print 20, ((((UserCity & ", ") & UserState) & " ") & UserZip); ' Print崩代  ' @1bce
    Printer.Print 20, UserSSN; ' Print崩代  ' @1c0a
    Printer.Print " "; ' Print崩代  ' @1c22
    Printer.Print "No.", 6, "Serial Number", 27, "Issue Date", 46, "Purch.", 54, "Current", 65, "Face", 74, "Date of "; ' Print崩代  ' @1c3a
    Printer.Print 24, "Month", 38, "Year", 46, " Price", 55, " Value", 65, "Value", 73, "  Maturity"; ' Print崩代  ' @1cee
    Printer.Print "------------------------------------------------------------------------------------------------------------"; ' Print崩代  ' @1d8a
    For I = 1# To TR  ' @1e0a
        ComputeRate = ((Interest * 0.01) / 4#)  ' @1e1e
        For k = 1# To 12  ' @1e38
            If (MM(I) = Months(k)) Then Exit For  ' @1e4c
    Next ' セ砰铬 @1e4c  ' @1e70
    MonthNum = k  ' @1e7c
    StartDay = 1  ' @1e86
    90  ' @1ea2
    N = (N + 1#)  ' @1eba
    Next ' セ砰铬 @1eba  ' @1ec8
    MatureDate = 0#  ' @1ed4
    MatureYrs = (72 / ComputeRate)  ' @1edc
    MatureDate = (1 + MatureYrs)  ' @1eee
    MMString = "mmm"  ' @1f12
    YYString = " yyyy"  ' @1f2a
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @1f44
    CurrVal = "$#####0.00"  ' @1f6e
    Value2 = "$####"  ' @1f8c
    Valu = "$####"  ' @1fb6
    TTLPurch = Value(I)  ' @1fd8
    TTLValue = (TTLValue + CurrValue)  ' @1ff4
    TTLFace = 2  ' @2004
    If (MM(I) <> "") Then Printer.Print I, 6, Serial(I), 24, MM(I), 38, YY(I), 46, Valu, 54, CurrVal, 65, Value2, 74, MMString, 80, YYString; ' Print崩代  ' @2028
    CurrValue = 0#  ' @20dc
    N = 0#  ' @20e4
    Next ' セ砰铬 @1e1e  ' @20ec
    Printer.Print " "; ' Print崩代  ' @20f8
    Printer.Print 38, "Totals", 45, TTLPurch, "$#.00", 53, TTLValue, "$#.00", 64, TTLFace, "$#.00"; ' Print崩代  ' @210e
    Printer.Method_34() ' よ猭絏崩代  ' @218a
    Screen.MousePointer = SavedPointer  ' @219a
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @21b2
End Sub

Sub Setup_Click()  ' desc=7400
    ' PROCENTRY 把计磞瓃  ' @21c7
    RetStr = 0  ' @21d5
    RetStrSize = Len(RetStr)  ' @21e5
    X = GetProfileString("windows", "device", "", RetStr, RetStrSize)  ' @21f9
    I = InStr(RetStr, ",")  ' @2265
    If (I > 0) Then  ' @227d
        a = Left$(RetStr, (I - 1))  ' @228b
        b = Right$(RetStr, (Len(RetStr) - I))  ' @22a1
        J = InStr(b, ",")  ' @22bd
        If (J > 0) Then  ' @22d5
            DriverName = Left$(b, (J - 1))  ' @22e3
            PortName = Right$(b, (Len(b) - J))  ' @22f9
            ' End If/Else 夹癘kind35  ' @2315
    ' End If/Else 夹癘kind35  ' @2319
    r = DoPrinterSetup(PrtForm.hwnd, DriverName, PortName)  ' @2323
    If (Not r) Then MsgBox(((("Can't run Printer Setup" & Chr$(13)) & Chr$(10)) & "Please check your installation"), 64, "Printer Setup")  ' @2353
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @23df
End Sub

Sub Form_Resize()  ' desc=7446
    ' PROCENTRY 把计磞瓃  ' @23f4
    SSList1.Width = (ScaleWidth - SSList1.Left)  ' @2400
    SSList1.Height = (ScaleHeight - SSList1.Top)  ' @2418
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @243a
End Sub

