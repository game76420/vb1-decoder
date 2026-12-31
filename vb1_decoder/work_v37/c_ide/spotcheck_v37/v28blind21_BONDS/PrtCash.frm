VERSION 5.00
Begin VB.Form PrtCash
   BackColor       =   &H00C0C0C0&
   Caption         =   "Bond Tracker"
   ControlBox      =   0   'False
   ForeColor       =   &H00400000&
   Height          =   4908
   Icon            =   "PrtCash.frx":0000
   Left            =   2016
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   2544
   Width           =   7560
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
      Left            =   7800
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
Attribute VB_Name = "PrtCash"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [PrtCash] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [PrtCash] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [PrtCash] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [PrtCash] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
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
' === 家舱﹍てPrtCash ===
    ' Declare 癘魁ǎ Declare 睲虫  ' @0ddf
    ' Declare 癘魁ǎ Declare 睲虫  ' @0e27
    ' ENDPROC  ' @0e57

Sub Command1_Click()  ' desc=3962
    ' PROCENTRY 把计磞瓃  ' @0e6a
    If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @0e76
    PrtForm.Method_32() ' よ猭絏崩代  ' @0eb2
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0ec2
End Sub

Sub Command2_Click()  ' desc=4008
    ' PROCENTRY 把计磞瓃  ' @0ed7
    Printdata(1)  ' @0ee3
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0ef3
End Sub

Sub Command3_Click()  ' desc=4054
    ' PROCENTRY 把计磞瓃  ' @0f08
    Printdata(0)  ' @0f14
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0f24
End Sub

Sub Command4_Click()  ' desc=4100
    ' PROCENTRY 把计磞瓃  ' @0f39
    SavedPointer = Screen.MousePointer  ' @0f45
    Screen.MousePointer = 11  ' @0f55
    Printer.Fontsize = 12  ' @0f67
    CT = TR  ' @0f77
    Printer.Print "  "; ' Print崩代  ' @0f83
    Printer.Print " Number   Serial Number     Issue Date", 39, "Purchase  Current       Face         Date of"; ' Print崩代  ' @0f99
    Printer.Print 40, "Price        Value        Value         Maturity"; ' Print崩代  ' @1011
    Printer.Print " _____________________________________________________________________________"; ' Print崩代  ' @105d
    Screenlimit = CT  ' @10c1
    If (CT < Screenlimit) Then Screenlimit = CT  ' @10cd
    Currentct = Screenlimit  ' @10e5
    For I = 1# To Screenlimit  ' @10f3
        ComputeRate = ((Interest * 0.01) / 4#)  ' @1105
        For k = 1# To 12  ' @111f
            If (MM(I) = Months(k)) Then Exit For  ' @1133
    Next ' セ砰铬 @1133  ' @1157
    MonthNum = k  ' @1163
    StartDay = 1  ' @116d
    90  ' @1189
    N = (N + 1#)  ' @11a1
    Next ' セ砰铬 @11a1  ' @11af
    MatureDate = 0#  ' @11bb
    MatureYrs = (72 / ComputeRate)  ' @11c3
    MatureDate = (1 + MatureYrs)  ' @11d5
    MMString = "mmm"  ' @11f9
    YYString = " yyyy"  ' @1211
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @122b
    CurrVal = "$###,##0.00"  ' @1255
    Value2 = "$####"  ' @1275
    Valu = "$####"  ' @129f
    If (MM(I) <> "") Then Printer.Print 1, I, 6, Serial(I), 23, MM(I), 35, YY(I), 41, Valu, 48, CurrVal, 58, Value2, 66, MMString, 71, YYString; ' Print崩代  ' @12c1
    CurrValue = 0#  ' @137d
    N = 0#  ' @1385
    Next ' セ砰铬 @1105  ' @138d
    Printer.Method_34() ' よ猭絏崩代  ' @139d
    Screen.MousePointer = SavedPointer  ' @13ad
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @13bd
End Sub

Sub Form_Load()  ' desc=4146
    ' PROCENTRY 把计磞瓃  ' @13d2
    If (WindowState = 0) Then  ' @13de
        Me.Move(((Screen.Width - PrtCash.Width) / 2#), ((Screen.Height - PrtCash.Height) / 2#))  ' @13ee
        ' End If/Else 夹癘kind35  ' @143e
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1444
End Sub

Sub Printdata(NextPrev)  ' desc=4192
    ' PROCENTRY 把计磞瓃  ' @1459
    SavedPointer = Screen.MousePointer  ' @146d
    Screen.MousePointer = 11  ' @147d
    CT = TR  ' @148d
    PrtForm.Refresh ' 瓜穝崩代  ' @149d
    PrtForm.Print "  "; ' Print崩代  ' @14a9
    PrtForm.Print " Number   Serial Number     Issue Date", 39, "Purchase  Current       Face         Date of"; ' Print崩代  ' @14bf
    PrtForm.Print 40, "Price        Value        Value         Maturity"; ' Print崩代  ' @1537
    PrtForm.Print " _____________________________________________________________________________"; ' Print崩代  ' @1583
    Screenlimit = 19  ' @15e5
    If (NextPrev = 1) Then  ' @15f3
        If (CT < Screenlimit) Then Screenlimit = CT  ' @1601
        Begin = (LastPrinted + 1#)  ' @1619
        If (Begin > TR) Then Begin = 1#  ' @1627
        ScreenFill = ((Begin + Screenlimit) - 1#)  ' @163f
        ' End If/Else 夹癘kind35  ' @1653
    If (NextPrev = 0) Then  ' @1659
        Begin = ((LastPrinted - (Screenlimit * 2#)) + 1#)  ' @1667
        If (Begin < 1#) Then Begin = 1#  ' @167f
        ScreenFill = ((Begin + Screenlimit) - 1#)  ' @1693
        ' End If/Else 夹癘kind35  ' @16a7
    For I = Begin To ScreenFill  ' @16ad
        ComputeRate = ((Interest * 0.01) / 4#)  ' @16c1
        For k = 1# To 12  ' @16db
            If (MM(I) = Months(k)) Then Exit For  ' @16ef
    Next ' セ砰铬 @16ef  ' @1713
    MonthNum = k  ' @171f
    StartDay = 1  ' @1729
    90  ' @1745
    N = (N + 1#)  ' @175d
    Next ' セ砰铬 @175d  ' @176b
    MatureDate = 0#  ' @1777
    MatureYrs = (72 / ComputeRate)  ' @177f
    MatureDate = (1 + MatureYrs)  ' @1791
    MMString = "mmm"  ' @17b5
    YYString = " yyyy"  ' @17cd
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @17e7
    CurrVal = "$###,##0.00"  ' @1811
    Value2 = "$####"  ' @1831
    Valu = "$####"  ' @185b
    If (MM(I) <> "") Then PrtForm.Print 1, I, 6, Serial(I), 23, MM(I), 35, YY(I), 41, Valu, 48, CurrVal, 58, Value2, 66, MMString, 71, YYString; ' Print崩代  ' @187d
    CurrValue = 0#  ' @1939
    N = 0#  ' @1941
    LastPrinted = I  ' @1949
    Next ' セ砰铬 @16c1  ' @1953
    Screen.MousePointer = SavedPointer  ' @195f
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1971
End Sub

Sub HelpMenu_Click()  ' desc=4238
    ' PROCENTRY 把计磞瓃  ' @1986
    On Error GoTo @1a12 ' 崩代  ' @1992
    Tmp = RuntimeFn_9("WinHelp.Exe", 1)  ' @1998
    RuntimeFn_0("Windows Help")  ' @19be
    SendKeys("%FOBonds.Hlp{Enter}")  ' @19e0
    Exit Sub  ' @1a0a
    Tmp = MsgBox("There was a problem opening Bond Tracker Help")  ' @1a18
    Exit Sub  ' @1a5e
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1a68
End Sub

Sub EndForm_Click()  ' desc=4284
    ' PROCENTRY 把计磞瓃  ' @1a7d
    If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @1a89
    PrtCash.Method_32() ' よ猭絏崩代  ' @1ac5
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1ad5
End Sub

Sub PrintFile_Click()  ' desc=4330
    ' PROCENTRY 把计磞瓃  ' @1aea
    SavedPointer = Screen.MousePointer  ' @1af6
    Screen.MousePointer = 11  ' @1b06
    Printer.Fontname = Font  ' @1b16
    Printer.Fontsize = List.List1.Fontsize  ' @1b26
    UserFile = (Right$?(1, (Len(Datafile) - 3)) & "USR")  ' @1b3e
    Open UserFile For mode1 As #6 ' Open崩代  ' @1b6a
    Print #1, UserName ' Print#崩代  ' @1b78
    Print #1, UserAddress ' Print#崩代  ' @1b88
    Print #1, UserCity ' Print#崩代  ' @1b98
    Print #1, UserState ' Print#崩代  ' @1ba8
    Print #1, UserZip ' Print#崩代  ' @1bb8
    Print #1, UserSSN ' Print#崩代  ' @1bc8
    DoEvents  ' @1bd8
    Printer.Print "Bonds Cashed In By: ", 25, UserName; ' Print崩代  ' @1be6
    Printer.Print 25, UserAddress; ' Print崩代  ' @1c1c
    Printer.Print 25, ((((UserCity & ", ") & UserState) & " ") & UserZip); ' Print崩代  ' @1c34
    Printer.Print 25, UserSSN; ' Print崩代  ' @1c70
    Printer.Print " "; ' Print崩代  ' @1c88
    CashFile = (Right$?(1, (Len(Datafile) - 3)) & "CSH")  ' @1ca0
    CR = 0  ' @1ccc
    Open CashFile For mode1 As #1 ' Open崩代  ' @1cd4
    If (EOF(1) = (-1)) Then  ' @1ce2
        CR = (CR + 1)  ' @1cf2
        Print #1, CashDate(CR) ' Print#崩代  ' @1d00
        Loop  ' @1d52
    DoEvents  ' @1d58
    Printer.Print "No.", 6, "Serial Number", 27, " Issue Date ", 46, "Purch.", 54, "Cashed", 65, " Face", 74, "   Date"; ' Print崩代  ' @1d64
    Printer.Print 24, "Month", 38, "Year", 45, " Price", 54, " Value", 65, "Value", 74, "  Cashed"; ' Print崩代  ' @1e1a
    Printer.Print "  "; ' Print崩代  ' @1eb4
    For I = 1# To CR  ' @1ecc
        TTLPurch = CashCost(I)  ' @1ee0
        TTLValue = CashValue(I)  ' @1efc
        TTLFace = 2  ' @1f18
        If (MM(I) <> "") Then Printer.Print I, 6, CashSerial(I), 24, CashMM(I), 38, CashYY(I), 46, CashCost(I), 54, CashValue(I), 65, CashCost(I), 2, 74, CashDate(I); ' Print崩代  ' @1f3c
        CurrValue = 0#  ' @200e
        N = 0#  ' @2016
    Next ' セ砰铬 @1ee0  ' @201e
    Printer.Print " "; ' Print崩代  ' @202a
    Printer.Print 36, "Totals", 46, TTLPurch, "$#.00", 54, TTLValue, "$#.00", 65, TTLFace, "$#.00"; ' Print崩代  ' @2040
    Printer.Method_34() ' よ猭絏崩代  ' @20bc
    Screen.MousePointer = SavedPointer  ' @20cc
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @20de
End Sub

Sub Setup_Click()  ' desc=4376
    ' PROCENTRY 把计磞瓃  ' @20f3
    RetStr = 0  ' @2101
    RetStrSize = Len(RetStr)  ' @2111
    X = GetProfileString("windows", "device", "", RetStr, RetStrSize)  ' @2125
    I = InStr(RetStr, ",")  ' @2191
    If (I > 0) Then  ' @21a9
        a = Left$(RetStr, (I - 1))  ' @21b7
        b = Right$(RetStr, (Len(RetStr) - I))  ' @21cd
        J = InStr(b, ",")  ' @21e9
        If (J > 0) Then  ' @2201
            DriverName = Left$(b, (J - 1))  ' @220f
            PortName = Right$(b, (Len(b) - J))  ' @2225
            ' End If/Else 夹癘kind35  ' @2241
    ' End If/Else 夹癘kind35  ' @2245
    r = DoPrinterSetup(PrtForm.hwnd, DriverName, PortName)  ' @224f
    If (Not r) Then MsgBox(((("Can't run Printer Setup" & Chr$(13)) & Chr$(10)) & "Please check your installation"), 64, "Printer Setup")  ' @227f
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @230b
End Sub

Sub Form_Resize()  ' desc=4422
    ' PROCENTRY 把计磞瓃  ' @2320
    SSList1.Width = (ScaleWidth - SSList1.Left)  ' @232c
    SSList1.Height = (ScaleHeight - SSList1.Top)  ' @2344
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @2366
End Sub

