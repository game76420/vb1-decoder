VERSION 5.00
Begin VB.Form DateForm
   BackColor       =   &H00C0C0C0&
   Caption         =   "Bond Tracker"
   Height          =   2016
   Icon            =   "DateForm.frx":0000
   Left            =   2220
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2916
   Width           =   5880
   Begin SSPanel SSPanel1
      Alignment       =   6   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   2   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   2   ' [inferred VBX prop name]
      BorderWidth     =   0   ' [inferred VBX prop name]
      Caption         =   "Specify the date range for your report."   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
         Size            =   9.6
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   1812
      Left            =   120
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   2   ' [inferred VBX prop name]
      Top             =   120
      Width           =   5652
      Begin SSPanel SSPanel2
         Alignment       =   1   ' [inferred VBX prop name]
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   2   ' [inferred VBX prop name]
         BevelOuter      =   2   ' [inferred VBX prop name]
         BevelWidth      =   2   ' [inferred VBX prop name]
         BorderWidth     =   0   ' [inferred VBX prop name]
         Caption         =   "  Start"   ' [inferred VBX prop name]
         FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
         FloodShowPct    =   255   ' [inferred VBX prop name]
         FloodType       =   0   ' [inferred VBX prop name]
         Font3D          =   2   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   612
         Left            =   240
         Outline         =   0   'False   ' [inferred VBX prop name]
         RoundedCorners  =   255   ' [inferred VBX prop name]
         ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
         TabIndex        =   3   ' [inferred VBX prop name]
         Top             =   360
         Width           =   3132
         Begin VB.TextBox Text1
            BeginProperty Font
               Name            =   "Helv"
               Size            =   9.6
               Charset         =   0   ' [generated]
               Weight          =   700   ' [inferred from flag]
               Underline       =   0
               Italic          =   0
               Strikethrough   =   0
            EndProperty
            Height          =   372
            Left            =   960
            TabIndex        =   0
            Top             =   120
            Width           =   2052
         End
      End
      Begin SSCommand SSCommand1
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BevelWidth      =   2   ' [inferred VBX prop name]
         Caption         =   "Continue"   ' [inferred VBX prop name]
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
         Height          =   612
         Left            =   3720
         Outline         =   255   ' [inferred VBX prop name]
         RoundedCorners  =   255   ' [inferred VBX prop name]
         TabIndex        =   5   ' [inferred VBX prop name]
         Top             =   720
         Width           =   1572
      End
      Begin SSPanel SSPanel4
         Alignment       =   1   ' [inferred VBX prop name]
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   2   ' [inferred VBX prop name]
         BevelOuter      =   2   ' [inferred VBX prop name]
         BevelWidth      =   2   ' [inferred VBX prop name]
         BorderWidth     =   0   ' [inferred VBX prop name]
         Caption         =   "  Through"   ' [inferred VBX prop name]
         FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
         FloodShowPct    =   255   ' [inferred VBX prop name]
         FloodType       =   0   ' [inferred VBX prop name]
         Font3D          =   2   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   612
         Left            =   240
         Outline         =   0   'False   ' [inferred VBX prop name]
         RoundedCorners  =   255   ' [inferred VBX prop name]
         ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
         TabIndex        =   4   ' [inferred VBX prop name]
         Top             =   1080
         Width           =   3132
         Begin VB.TextBox Text3
            BeginProperty Font
               Name            =   "Helv"
               Size            =   9.6
               Charset         =   0   ' [generated]
               Weight          =   700   ' [inferred from flag]
               Underline       =   0
               Italic          =   0
               Strikethrough   =   0
            EndProperty
            Height          =   372
            Left            =   960
            TabIndex        =   1
            Top             =   120
            Width           =   2052
         End
      End
   End
End
Attribute VB_Name = "DateForm"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [DateForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [DateForm] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [DateForm] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [DateForm] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [SSPanel1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel2] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCommand1] [VBX class SSCommand: requires the original .VBX; class name inferred from stream]
' [SSCommand1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCommand1] [no-picture] Picture sentinel len=0 (not set at design time)
' [SSPanel4] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel4] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てDateForm ===
    ' ENDPROC  ' @093e

Sub SSCommand1_Click()  ' desc=7830
    ' PROCENTRY 把计磞瓃  ' @0951
    SavedPointer = Screen.MousePointer  ' @0961
    Screen.MousePointer = 11  ' @0971
    PrtCash.SSList1.EmptyList = (-1)  ' @0981
    CashFile = (Right$?(1, (Len(Datafile) - 3)) & "CSH")  ' @0997
    CR = 0  ' @09c3
    Open CashFile For mode1 As #1 ' Open崩代  ' @09cd
    If (EOF(1) = (-1)) Then  ' @09db
        CR = (CR + 1)  ' @09eb
        Print #1, CashDate(CR) ' Print#崩代  ' @09f9
        Loop  ' @0a4b
    DoEvents  ' @0a51
    PrtCash.SSList1.Method_4(((((((((((((("No." & ",") & "Serial Number") & ",") & " Issue Date ") & ",") & ",") & "Purch.") & ",") & "Cashed") & ",") & " Face") & ",") & "   Date")) ' よ猭絏崩代  ' @0a5d
    PrtCash.SSList1.Method_4((((((((((((("," & ",") & "Month") & ",") & "Year") & ",") & " Price") & ",") & " Value") & ",") & "Value") & ",") & "  Cashed")) ' よ猭絏崩代  ' @0b47
    PrtCash.SSList1.Method_4("  ") ' よ猭絏崩代  ' @0c13
    For I = 1# To CR  ' @0c39
        If ((CashDate(I) >= Text1.Text) And (CashDate(I) <= Text3.Text)) Then  ' @0c4d
            TTLPurch = CashCost(I)  ' @0c8d
            TTLValue = CashValue(I)  ' @0ca9
            TTLFace = 2  ' @0cc5
            If (MM(I) <> "") Then  ' @0ce9
                PrtCash.SSList1.Method_4((((((((I & ",") & CashSerial(I)) & ",") & CashMM(I)) & ",") & CashYY(I)) & ","), ((CashCost(I) & "#.00") & ",")) ' よ猭絏崩代  ' @0d05
                ' End If/Else 夹癘kind35  ' @0e0d
                ' End If/Else 夹癘kind35  ' @0e11
        CurrValue = 0#  ' @0e15
        N = 0#  ' @0e1d
    Next ' セ砰铬 @0c4d  ' @0e25
    PrtCash.SSList1.Method_4(" ") ' よ猭絏崩代  ' @0e31
    PrtCash.SSList1.Method_4((((((((" " & ",") & " ") & ",") & " ") & "Totals") & ",") & ","), ((TTLPurch & "$#.00") & ",")) ' よ猭絏崩代  ' @0e55
    If (Zoom = "On") Then ExplodeForm(PrtCash, (-1)) Else PrtCash.Show()  ' @0f2d
    Screen.MousePointer = SavedPointer  ' @0f69
    DateForm.Method_32() ' よ猭絏崩代  ' @0f79
    Exit Sub  ' @0f89
    Tmp = MsgBox(("There was a problem opening " & CashFile), 1)  ' @0f97
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0fd5
End Sub

Sub Form_Load()  ' desc=7876
    ' PROCENTRY 把计磞瓃  ' @0fea
    If (WindowState = 0) Then  ' @0ff6
        Me.Move(((Screen.Width - DateForm.Width) / 2#), ((Screen.Height - DateForm.Height) / 2#))  ' @1006
        ' End If/Else 夹癘kind35  ' @1056
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @105e
End Sub

Sub Text1_KeyPress(KeyAscii)  ' desc=7922
    ' PROCENTRY 把计磞瓃  ' @1073
    SavedPointer = Screen.MousePointer  ' @1087
    Screen.MousePointer = 11  ' @1097
    C = Chr$(KeyAscii)  ' @10a7
    KeyAscii = Asc(C)  ' @10b3
    If (C = Chr$(13)) Then  ' @10c1
        Text3.Method_38() ' よ猭絏崩代  ' @10d3
        KeyAscii = 0  ' @10e3
        ' End If/Else 夹癘kind35  ' @10eb
    Screen.MousePointer = SavedPointer  ' @10ef
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1103
End Sub

Sub Text2_KeyPress(KeyAscii)  ' desc=7968
    ' PROCENTRY 把计磞瓃  ' @1118
    SavedPointer = Screen.MousePointer  ' @112c
    Screen.MousePointer = 11  ' @113c
    C = Chr$(KeyAscii)  ' @114c
    KeyAscii = Asc(C)  ' @1158
    If (C = Chr$(13)) Then  ' @1166
        SSCommand1_Click()  ' @1178
        KeyAscii = 0  ' @1180
        ' End If/Else 夹癘kind35  ' @1188
    Screen.MousePointer = SavedPointer  ' @118c
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @11a0
End Sub

Sub Text3_KeyPress(KeyAscii)  ' desc=8014
    ' PROCENTRY 把计磞瓃  ' @11b5
    SavedPointer = Screen.MousePointer  ' @11c9
    Screen.MousePointer = 11  ' @11d9
    C = Chr$(KeyAscii)  ' @11e9
    KeyAscii = Asc(C)  ' @11f5
    If (C = Chr$(13)) Then  ' @1203
        SSCommand1_Click()  ' @1215
        KeyAscii = 0  ' @121d
        ' End If/Else 夹癘kind35  ' @1225
    Screen.MousePointer = SavedPointer  ' @1229
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @123b
End Sub

