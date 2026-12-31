VERSION 5.00
Begin VB.Form UserData
   BackColor       =   &H00C0C0C0&
   Caption         =   "Bond Tracker"
   ControlBox      =   0   'False
   Height          =   5028
   Icon            =   "UserData.frx":0000
   Left            =   1836
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   2076
   Width           =   7608
   Begin SSPanel SSPanel1
      Alignment       =   6   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   2   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   2   ' [inferred VBX prop name]
      BorderWidth     =   0   ' [inferred VBX prop name]
      Caption         =   "Enter the information below as shown on your bonds."   ' [inferred VBX prop name]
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
      Height          =   3372
      Left            =   600
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   7   ' [inferred VBX prop name]
      Top             =   240
      Width           =   6132
      Begin SSPanel SSPanel2
         Alignment       =   1   ' [inferred VBX prop name]
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   2   ' [inferred VBX prop name]
         BevelOuter      =   2   ' [inferred VBX prop name]
         BevelWidth      =   2   ' [inferred VBX prop name]
         BorderWidth     =   0   ' [inferred VBX prop name]
         Caption         =   "  Name"   ' [inferred VBX prop name]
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
         TabIndex        =   8   ' [inferred VBX prop name]
         Top             =   360
         Width           =   5772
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
            Width           =   4692
         End
      End
      Begin SSPanel SSPanel4
         Alignment       =   1   ' [inferred VBX prop name]
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   2   ' [inferred VBX prop name]
         BevelOuter      =   2   ' [inferred VBX prop name]
         BevelWidth      =   2   ' [inferred VBX prop name]
         BorderWidth     =   0   ' [inferred VBX prop name]
         Caption         =   "  Address"   ' [inferred VBX prop name]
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
         TabIndex        =   10   ' [inferred VBX prop name]
         Top             =   1080
         Width           =   5772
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
            Width           =   4692
         End
      End
      Begin SSPanel SSPanel5
         Alignment       =   1   ' [inferred VBX prop name]
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   2   ' [inferred VBX prop name]
         BevelOuter      =   2   ' [inferred VBX prop name]
         BevelWidth      =   2   ' [inferred VBX prop name]
         BorderWidth     =   0   ' [inferred VBX prop name]
         Caption         =   "  City State ZIp"   ' [inferred VBX prop name]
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
         TabIndex        =   11   ' [inferred VBX prop name]
         Top             =   1800
         Width           =   5772
         Begin VB.TextBox Text4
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
            Left            =   1320
            TabIndex        =   2
            Top             =   120
            Width           =   2052
         End
         Begin VB.TextBox Text5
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
            Left            =   3480
            TabIndex        =   3
            Top             =   120
            Width           =   732
         End
         Begin VB.TextBox Text6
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
            Left            =   4320
            TabIndex        =   4
            Top             =   120
            Width           =   1332
         End
      End
      Begin SSPanel SSPanel3
         Alignment       =   1   ' [inferred VBX prop name]
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   2   ' [inferred VBX prop name]
         BevelOuter      =   2   ' [inferred VBX prop name]
         BevelWidth      =   2   ' [inferred VBX prop name]
         BorderWidth     =   0   ' [inferred VBX prop name]
         Caption         =   "  Social Security Number"   ' [inferred VBX prop name]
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
         TabIndex        =   9   ' [inferred VBX prop name]
         Top             =   2520
         Width           =   5772
         Begin VB.TextBox Text2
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
            Left            =   2280
            TabIndex        =   5
            Top             =   120
            Width           =   3372
         End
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
      Left            =   5520
      Outline         =   255   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      TabIndex        =   6   ' [inferred VBX prop name]
      Top             =   3960
      Width           =   1572
   End
End
Attribute VB_Name = "UserData"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [UserData] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [UserData] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [UserData] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [UserData] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [SSPanel1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel2] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel4] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel4] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel5] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel5] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel3] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel3] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCommand1] [VBX class SSCommand: requires the original .VBX; class name inferred from stream]
' [SSCommand1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCommand1] [no-picture] Picture sentinel len=0 (not set at design time)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てUserData ===
    ' ENDPROC  ' @0b01

Sub SSCommand1_Click()  ' desc=8114
    ' PROCENTRY 把计磞瓃  ' @0b14
    UserName = Text1.Text  ' @0b20
    UserSSN = Text2.Text  ' @0b30
    UserAddress = Text3.Text  ' @0b40
    UserCity = Text4.Text  ' @0b50
    UserState = Text5.Text  ' @0b60
    UserZip = Text6.Text  ' @0b70
    UserFile = (Right$?(1, (Len(Datafile) - 3)) & "USR")  ' @0b82
    Open UserFile For mode2 As #5 ' Open崩代  ' @0bae
    Close/Input# 琿 ['5', 'UserName'] ' 郎痹瓃崩代  ' @0bbc
    Close/Input# 琿 ['5', 'UserAddress'] ' 郎痹瓃崩代  ' @0bd0
    Close/Input# 琿 ['5', 'UserCity'] ' 郎痹瓃崩代  ' @0be4
    Close/Input# 琿 ['5', 'UserState'] ' 郎痹瓃崩代  ' @0bf8
    Close/Input# 琿 ['5', 'UserZip'] ' 郎痹瓃崩代  ' @0c0c
    Close/Input# 琿 ['5', 'UserSSN'] ' 郎痹瓃崩代  ' @0c20
    DoEvents  ' @0c34
    List.List1.Caption = ("Bonds Issued to: " & UserName)  ' @0c3e
    If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @0c6e
    UserData.Method_32() ' よ猭絏崩代  ' @0caa
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0cba
End Sub

Sub Form_Load()  ' desc=8160
    ' PROCENTRY 把计磞瓃  ' @0ccf
    If (WindowState = 0) Then  ' @0cdb
        Me.Move(((Screen.Width - UserData.Width) / 2#), ((Screen.Height - UserData.Height) / 2#))  ' @0ceb
        ' End If/Else 夹癘kind35  ' @0d3b
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0d43
End Sub

Sub Text1_KeyPress(KeyAscii)  ' desc=8206
    ' PROCENTRY 把计磞瓃  ' @0d58
    SavedPointer = Screen.MousePointer  ' @0d6c
    Screen.MousePointer = 11  ' @0d7c
    C = Chr$(KeyAscii)  ' @0d8c
    KeyAscii = Asc(C)  ' @0d98
    If (C = Chr$(13)) Then  ' @0da6
        Text3.Method_38() ' よ猭絏崩代  ' @0db8
        KeyAscii = 0  ' @0dc8
        ' End If/Else 夹癘kind35  ' @0dd0
    Screen.MousePointer = SavedPointer  ' @0dd4
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0de8
End Sub

Sub Text2_KeyPress(KeyAscii)  ' desc=8252
    ' PROCENTRY 把计磞瓃  ' @0dfd
    SavedPointer = Screen.MousePointer  ' @0e11
    Screen.MousePointer = 11  ' @0e21
    C = Chr$(KeyAscii)  ' @0e31
    KeyAscii = Asc(C)  ' @0e3d
    If (C = Chr$(13)) Then  ' @0e4b
        SSCommand1_Click()  ' @0e5d
        KeyAscii = 0  ' @0e65
        ' End If/Else 夹癘kind35  ' @0e6d
    Screen.MousePointer = SavedPointer  ' @0e71
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0e85
End Sub

Sub Text3_KeyPress(KeyAscii)  ' desc=8298
    ' PROCENTRY 把计磞瓃  ' @0e9a
    SavedPointer = Screen.MousePointer  ' @0eae
    Screen.MousePointer = 11  ' @0ebe
    C = Chr$(KeyAscii)  ' @0ece
    KeyAscii = Asc(C)  ' @0eda
    If (C = Chr$(13)) Then  ' @0ee8
        Text4.Method_38() ' よ猭絏崩代  ' @0efa
        KeyAscii = 0  ' @0f0a
        ' End If/Else 夹癘kind35  ' @0f12
    Screen.MousePointer = SavedPointer  ' @0f16
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0f28
End Sub

Sub Text4_KeyPress(KeyAscii)  ' desc=8344
    ' PROCENTRY 把计磞瓃  ' @0f3d
    SavedPointer = Screen.MousePointer  ' @0f51
    Screen.MousePointer = 11  ' @0f61
    C = Chr$(KeyAscii)  ' @0f71
    KeyAscii = Asc(C)  ' @0f7d
    If (C = Chr$(13)) Then  ' @0f8b
        Text5.Method_38() ' よ猭絏崩代  ' @0f9d
        KeyAscii = 0  ' @0fad
        ' End If/Else 夹癘kind35  ' @0fb5
    Screen.MousePointer = SavedPointer  ' @0fb9
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0fcb
End Sub

Sub Text5_KeyPress(KeyAscii)  ' desc=8390
    ' PROCENTRY 把计磞瓃  ' @0fe0
    SavedPointer = Screen.MousePointer  ' @0ff4
    Screen.MousePointer = 11  ' @1004
    C = Chr$(KeyAscii)  ' @1014
    KeyAscii = Asc(C)  ' @1020
    If (C = Chr$(13)) Then  ' @102e
        Text6.Method_38() ' よ猭絏崩代  ' @1040
        KeyAscii = 0  ' @1050
        ' End If/Else 夹癘kind35  ' @1058
    Screen.MousePointer = SavedPointer  ' @105c
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @106e
End Sub

Sub proc_8436(KeyAscii)  ' desc=8436
    ' PROCENTRY 把计磞瓃  ' @1083
    SavedPointer = Screen.MousePointer  ' @1097
    Screen.MousePointer = 11  ' @10a7
    C = Chr$(KeyAscii)  ' @10b7
    KeyAscii = Asc(C)  ' @10c3
    If (C = Chr$(13)) Then  ' @10d1
        Text2.Method_38() ' よ猭絏崩代  ' @10e3
        KeyAscii = 0  ' @10f3
        ' End If/Else 夹癘kind35  ' @10fb
    Screen.MousePointer = SavedPointer  ' @10ff
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1111
End Sub

