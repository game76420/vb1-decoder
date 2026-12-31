VERSION 5.00
Begin VB.Form SetRate
   BackColor       =   &H00C0C0C0&
   Caption         =   "Bond Tracker"
   ControlBox      =   0   'False
   Height          =   5052
   Icon            =   "SetRate.frx":0000
   Left            =   1824
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2136
   Width           =   7560
   Begin SSFrame SSFrame2
      Alignment       =   2   ' [inferred VBX prop name]
      Caption         =   "Interest Rate"   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
         Size            =   9.6
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   972
      Left            =   96
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   5   ' [inferred VBX prop name]
      Top             =   96
      Width           =   2604
      Begin VB.TextBox Text1
         BeginProperty Font
            Name            =   "Helv"
            Size            =   13.8
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   0
            Strikethrough   =   0
         EndProperty
         Height          =   468
         Left            =   384
         TabIndex        =   6
         Top             =   384
         Width           =   1620
      End
   End
   Begin SSFrame SSFrame4
      Alignment       =   2   ' [inferred VBX prop name]
      Caption         =   "Font Preference"   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
         Size            =   9.6
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   2124
      Left            =   2880
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   12   ' [inferred VBX prop name]
      Top             =   96
      Width           =   2892
      Begin SSCombo SSCombo1
      End
      Begin SSList SSList1
      End
      Begin VB.Label Label1
         BackColor       =   &H00C0C0C0&
         Caption         =   "Font Size"
         BeginProperty Font
            Name            =   "Helv"
            Size            =   10.8
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   0
            Strikethrough   =   0
         EndProperty
         Height          =   492
         Left            =   1248
         TabIndex        =   19
         Top             =   1344
         Width           =   1452
      End
   End
   Begin VB.CommandButton Command2
      Caption         =   "Save"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   12
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   828
      Left            =   5952
      TabIndex        =   0
      Top             =   192
      Width           =   1392
   End
   Begin SSFrame SSFrame1
      Alignment       =   2   ' [inferred VBX prop name]
      Caption         =   "Zooming Window Effect"   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
         Size            =   9.6
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   972
      Left            =   96
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   2   ' [inferred VBX prop name]
      Top             =   1248
      Width           =   2604
      Begin SSOption SSOption1
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "ON"   ' [inferred VBX prop name]
         BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
            Name            =   "Helv"
            Size            =   10.8
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   0
            Strikethrough   =   0
         EndProperty
         Font3D          =   0   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   396
         Left            =   384
         TabIndex        =   4   ' [inferred VBX prop name]
         Top             =   384
         Value           =   255   ' [inferred VBX prop name]
         Width           =   876
      End
      Begin SSOption SSOption2
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "OFF"   ' [inferred VBX prop name]
         BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
            Name            =   "Helv"
            Size            =   10.8
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   0
            Strikethrough   =   0
         EndProperty
         Font3D          =   0   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   396
         Left            =   1344
         TabIndex        =   3   ' [inferred VBX prop name]
         Top             =   384
         Value           =   0   ' [inferred VBX prop name]
         Width           =   780
      End
   End
   Begin VB.CommandButton Command1
      Caption         =   "Cancel"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   12
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   852
      Left            =   5952
      TabIndex        =   1
      Top             =   1344
      Width           =   1404
   End
   Begin SSFrame SSFrame3
      Alignment       =   2   ' [inferred VBX prop name]
      Caption         =   "Registration"   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
         Size            =   9.6
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   2316
      Left            =   96
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   7   ' [inferred VBX prop name]
      Top             =   2400
      Width           =   4236
      Begin SSPanel SSPanel1
         Alignment       =   7   ' [inferred VBX prop name]
         AutoSize        =   -1   'True   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   2   ' [inferred VBX prop name]
         BevelOuter      =   1   ' [inferred VBX prop name]
         BevelWidth      =   1   ' [inferred VBX prop name]
         BorderWidth     =   3   ' [inferred VBX prop name]
         Caption         =   "  Number  "   ' [inferred VBX prop name]
         FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
         FloodShowPct    =   255   ' [inferred VBX prop name]
         FloodType       =   0   ' [inferred VBX prop name]
         Font3D          =   0   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   372
         Index           =   2   ' [inferred VBX prop name]
         Left            =   96
         Outline         =   0   'False   ' [inferred VBX prop name]
         RoundedCorners  =   255   ' [inferred VBX prop name]
         ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
         TabIndex        =   8   ' [inferred VBX prop name]
         Top             =   288
         Width           =   972
      End
      Begin VB.TextBox Text2
         BeginProperty Font
            Name            =   "Helv"
            Size            =   12
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   0
            Strikethrough   =   0
         EndProperty
         Height          =   420
         Left            =   96
         TabIndex        =   9
         Top             =   768
         Width           =   3948
      End
      Begin SSPanel SSPanel1
         Alignment       =   7   ' [inferred VBX prop name]
         AutoSize        =   -1   'True   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   2   ' [inferred VBX prop name]
         BevelOuter      =   1   ' [inferred VBX prop name]
         BevelWidth      =   1   ' [inferred VBX prop name]
         BorderWidth     =   3   ' [inferred VBX prop name]
         Caption         =   "  Your First and Last Name:  "   ' [inferred VBX prop name]
         FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
         FloodShowPct    =   255   ' [inferred VBX prop name]
         FloodType       =   0   ' [inferred VBX prop name]
         Font3D          =   0   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   372
         Index           =   3   ' [inferred VBX prop name]
         Left            =   96
         Outline         =   0   'False   ' [inferred VBX prop name]
         RoundedCorners  =   255   ' [inferred VBX prop name]
         ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
         TabIndex        =   10   ' [inferred VBX prop name]
         Top             =   1248
         Width           =   2460
      End
      Begin VB.TextBox Text3
         BeginProperty Font
            Name            =   "Helv"
            Size            =   12
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   0
            Strikethrough   =   0
         EndProperty
         Height          =   420
         Left            =   96
         TabIndex        =   11
         Top             =   1728
         Width           =   3948
      End
   End
   Begin SSFrame SSFrame5
      Alignment       =   2   ' [inferred VBX prop name]
      Caption         =   "List Box and Form Sizes"   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
         Size            =   9.6
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   1068
      Left            =   4512
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   14   ' [inferred VBX prop name]
      Top             =   2400
      Width           =   2796
      Begin SSCheck SSCheck1
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Save Sizes"   ' [inferred VBX prop name]
         BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
            Name            =   "Helv"
            Size            =   10.8
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   0
            Strikethrough   =   0
         EndProperty
         Font3D          =   0   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   396
         Left            =   192
         TabIndex        =   15   ' [inferred VBX prop name]
         Top             =   384
         Value           =   255   ' [inferred VBX prop name]
         Width           =   1452
      End
      Begin SSCommand SSCommand1
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BevelWidth      =   2   ' [inferred VBX prop name]
         Caption         =   "Reset"   ' [inferred VBX prop name]
         Font3D          =   0   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   396
         Left            =   1920
         Outline         =   255   ' [inferred VBX prop name]
         RoundedCorners  =   255   ' [inferred VBX prop name]
         TabIndex        =   16   ' [inferred VBX prop name]
         Top             =   384
         Width           =   684
      End
   End
   Begin SSPanel SSPanel2
      Alignment       =   7   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   2   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   3   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   "Thank You for Registering Bond Tracker!!"   ' [inferred VBX prop name]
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
      Font3D          =   0   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   1164
      Left            =   288
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   17   ' [inferred VBX prop name]
      Top             =   3072
      Visible         =   0   'False   ' [inferred VBX prop name]
      Width           =   4020
   End
End
Attribute VB_Name = "SetRate"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [SetRate] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [SetRate] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [SSFrame2] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [SSFrame2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSFrame4] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [SSFrame4] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCombo1] [VBX class SSCombo: requires the original .VBX; class name inferred from stream]
' [SSCombo1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSList1] [VBX class SSList: requires the original .VBX; class name inferred from stream]
' [SSList1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSFrame1] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [SSFrame1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSOption1] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [SSOption1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSOption2] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [SSOption2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSOption2] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [SSFrame3] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [SSFrame3] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSFrame5] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [SSFrame5] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCheck1] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [SSCheck1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCommand1] [VBX class SSCommand: requires the original .VBX; class name inferred from stream]
' [SSCommand1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCommand1] [no-picture] Picture sentinel len=0 (not set at design time)
' [SSPanel2] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（SetRate） ===
    ' ENDPROC  ' @0fc0

Sub Command1_Click()  ' desc=4822
    ' PROCENTRY 參數描述子  ' @0fd3
    Interest = InterestTmp  ' @0fdf
    If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @0fe9
    SetRate.Method_32() ' 方法碼推測  ' @1025
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1035
End Sub

Sub Command2_Click()  ' desc=4868
    ' PROCENTRY 參數描述子  ' @104a
    List.Scalemode = 1  ' @1056
    AppName = "Settings"  ' @1066
    FileName = "Bonds.INI"  ' @107c
    KeyName = "Interest"  ' @1094
    NewVal = Text1.Text  ' @10aa
    ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @10ba
    If (ResultCode = 0) Then  ' @10f4
        MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1102
        ' End If/Else 標記（kind35）  ' @1142
    Interest = Text1.Text  ' @1146
    AppName = "Settings"  ' @115a
    FileName = "Bonds.INI"  ' @1170
    KeyName = "Zoom"  ' @1188
    If (SSOption1.Value = (-1)) Then  ' @119a
        NewVal = "On"  ' @11b0
        Zoom = "On"  ' @11c0
        GoTo @11fe  ' @11d0
    Else
    NewVal = "Off"  ' @11d6
    Zoom = "Off"  ' @11e8
    ' End If/Else 標記（kind35）  ' @11fa
    ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @11fe
    If (ResultCode = 0) Then  ' @1238
        MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1246
        ' End If/Else 標記（kind35）  ' @1286
    AppName = "Settings"  ' @128c
    FileName = "Bonds.INI"  ' @12a2
    KeyName = "Font"  ' @12ba
    NewVal = SSCombo1.Text  ' @12cc
    ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @12dc
    If (ResultCode = 0) Then  ' @1316
        MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1324
        ' End If/Else 標記（kind35）  ' @1364
    AppName = "Settings"  ' @136a
    FileName = "Bonds.INI"  ' @1380
    KeyName = "Fontsize"  ' @1398
    If (SSList1.ListIndex <> (-1)) Then  ' @13ae
        NewVal = SSList1.List(SSList1.ListIndex)  ' @13c4
        GoTo @13fe  ' @13e0
    Else
    NewVal = List.List1.FontSize  ' @13e6
    ' End If/Else 標記（kind35）  ' @13fa
    ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @13fe
    If (ResultCode = 0) Then  ' @1438
        MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1446
        ' End If/Else 標記（kind35）  ' @1486
    FontSize = NewVal  ' @148a
    List.List1.FontSize = NewVal  ' @1498
    PrtForm.SSList1.FontSize = NewVal  ' @14ae
    PrtCash.SSList1.FontSize = NewVal  ' @14c4
    If (SSCheck1.Value = (-1)) Then  ' @14dc
        AppName = "Settings"  ' @14f4
        FileName = "Bonds.INI"  ' @150a
        KeyName = "ListTop"  ' @1522
        NewVal = List.List1.Top  ' @1538
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @154c
        If (ResultCode = 0) Then  ' @1586
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1594
            ' End If/Else 標記（kind35）  ' @15d4
        AppName = "Settings"  ' @15da
        FileName = "Bonds.INI"  ' @15f0
        KeyName = "ListLeft"  ' @1608
        NewVal = List.List1.Left  ' @161e
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @1632
        If (ResultCode = 0) Then  ' @166c
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @167a
            ' End If/Else 標記（kind35）  ' @16ba
        AppName = "Settings"  ' @16c0
        FileName = "Bonds.INI"  ' @16d6
        KeyName = "ListWidth"  ' @16ee
        NewVal = List.List1.Width  ' @1706
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @171a
        If (ResultCode = 0) Then  ' @1754
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1762
            ' End If/Else 標記（kind35）  ' @17a2
        AppName = "Settings"  ' @17a8
        FileName = "Bonds.INI"  ' @17be
        KeyName = "ListHeight"  ' @17d6
        NewVal = List.List1.Height  ' @17ee
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @1802
        If (ResultCode = 0) Then  ' @183c
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @184a
            ' End If/Else 標記（kind35）  ' @188a
        AppName = "Settings"  ' @1892
        FileName = "Bonds.INI"  ' @18a8
        KeyName = "MainTop"  ' @18c0
        NewVal = List.Top  ' @18d6
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @18e6
        If (ResultCode = 0) Then  ' @1920
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @192e
            ' End If/Else 標記（kind35）  ' @196e
        AppName = "Settings"  ' @1974
        FileName = "Bonds.INI"  ' @198a
        KeyName = "MainLeft"  ' @19a2
        NewVal = List.Left  ' @19b8
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @19c8
        If (ResultCode = 0) Then  ' @1a02
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1a10
            ' End If/Else 標記（kind35）  ' @1a50
        AppName = "Settings"  ' @1a56
        FileName = "Bonds.INI"  ' @1a6c
        KeyName = "MainWidth"  ' @1a84
        NewVal = List.Width  ' @1a9c
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @1aac
        If (ResultCode = 0) Then  ' @1ae6
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1af4
            ' End If/Else 標記（kind35）  ' @1b34
        AppName = "Settings"  ' @1b3a
        FileName = "Bonds.INI"  ' @1b50
        KeyName = "MainHeight"  ' @1b68
        NewVal = List.Height  ' @1b80
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @1b90
        If (ResultCode = 0) Then  ' @1bca
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1bd8
        ' End If/Else 標記（kind35）  ' @1c18
        AppName = "Settings"  ' @1c22
        FileName = "Bonds.INI"  ' @1c38
        KeyName = "ViewTop"  ' @1c50
        NewVal = PrtForm.Top  ' @1c66
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @1c76
        If (ResultCode = 0) Then  ' @1cb0
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1cbe
            ' End If/Else 標記（kind35）  ' @1cfe
        AppName = "Settings"  ' @1d04
        FileName = "Bonds.INI"  ' @1d1a
        KeyName = "ViewLeft"  ' @1d32
        NewVal = PrtForm.Left  ' @1d48
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @1d58
        If (ResultCode = 0) Then  ' @1d92
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1da0
            ' End If/Else 標記（kind35）  ' @1de0
        AppName = "Settings"  ' @1de6
        FileName = "Bonds.INI"  ' @1dfc
        KeyName = "ViewWidth"  ' @1e14
        NewVal = PrtForm.Width  ' @1e2c
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @1e3c
        If (ResultCode = 0) Then  ' @1e76
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1e84
            ' End If/Else 標記（kind35）  ' @1ec4
        AppName = "Settings"  ' @1eca
        FileName = "Bonds.INI"  ' @1ee0
        KeyName = "ViewHeight"  ' @1ef8
        NewVal = PrtForm.Height  ' @1f10
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @1f20
        If (ResultCode = 0) Then  ' @1f5a
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @1f68
            ' End If/Else 標記（kind35）  ' @1fa8
    ' End If/Else 標記（kind35）  ' @1fae
    Text2.Text  ' @1fb8
    0  ' @1fcc
    NameString = Text3.Text  ' @1fd6
    For I = 1# To Len(NameString)  ' @1fe6
        (Asc(Right$?(I, (I + 1#))) * 3.3)  ' @2000
    Next ' 本體跳回 @2000  ' @2038
    If ? Then  ' @2044
        SetRate.SSFrame3.Visible = 0  ' @2054
        SetRate.SSPanel2.Visible = (-1)  ' @2066
        AppName = "Settings"  ' @207a
        FileName = "Bonds.INI"  ' @2090
        KeyName = "Registration Number"  ' @20a8
        NewVal = Text2.Text  ' @20ca
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @20da
        If (ResultCode = 0) Then  ' @2114
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @2122
            ' End If/Else 標記（kind35）  ' @2162
        AppName = "Settings"  ' @2168
        FileName = "Bonds.INI"  ' @217e
        KeyName = "UserName"  ' @2196
        NewVal = Text3.Text  ' @21ac
        ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @21bc
        If (ResultCode = 0) Then  ' @21f6
            MsgBox("Error updating INI file!", 16, "ERROR!")  ' @2204
            ' End If/Else 標記（kind35）  ' @2244
        List.SSPanel2.Caption = ("Registered to: " & Text3.Text)  ' @2248
        SSFrame3.Visible = 0  ' @227c
        ' End If/Else 標記（kind35）  ' @228a
    ComputeRate = ((Interest * 0.01) / 4#)  ' @2292
    For I = 1# To TR  ' @22ac
        For k = 1# To 12  ' @22c0
            If (MM(I) = Months(k)) Then Exit For  ' @22d4
    Next ' 本體跳回 @22d4  ' @22f8
    MonthNum = k  ' @2304
    StartDay = 1  ' @230e
    90  ' @232a
    N = (N + 1#)  ' @2342
    Next ' 本體跳回 @2342  ' @2350
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @235c
    TotalValue = (TotalValue + CurrValue)  ' @2386
    CurrValue = 0#  ' @2396
    N = 0#  ' @239e
    Next ' 本體跳回 @22c0  ' @23a6
    List.Text4.Text = TotalValue  ' @23b4
    List.Text5.Text = (Interest * 0.01)  ' @23dc
    If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @2410
    SetRate.Method_32() ' 方法碼推測  ' @244c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @245c
End Sub

Sub Text1_KeyPress(KeyAscii)  ' desc=4914
    ' PROCENTRY 參數描述子  ' @2471
    C = Chr$(KeyAscii)  ' @2485
    KeyAscii = Asc(C)  ' @2491
    If (C = Chr$(13)) Then  ' @24a1
        KeyAscii = 0  ' @24b3
        Command2_Click()  ' @24bb
    ' End If/Else 標記（kind35）  ' @24c3
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @24cd
End Sub

Sub Text2_KeyPress(KeyAscii)  ' desc=4960
    ' PROCENTRY 參數描述子  ' @24e2
    C = Chr$(KeyAscii)  ' @24f6
    KeyAscii = Asc(C)  ' @2502
    If (C = Chr$(13)) Then  ' @2510
        KeyAscii = 0  ' @2522
        Text3.Method_38() ' 方法碼推測  ' @252a
        ' End If/Else 標記（kind35）  ' @253a
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2540
End Sub

Sub Text3_KeyPress(KeyAscii)  ' desc=5006
    ' PROCENTRY 參數描述子  ' @2555
    C = Chr$(KeyAscii)  ' @2569
    KeyAscii = Asc(C)  ' @2575
    If (C = Chr$(13)) Then  ' @2583
        KeyAscii = 0  ' @2595
        Command2_Click()  ' @259d
        ' End If/Else 標記（kind35）  ' @25a5
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @25ad
End Sub

Sub Form_Load()  ' desc=5052
    ' PROCENTRY 參數描述子  ' @25c2
    For I = 0# To (Screen.FontCount - 1)  ' @25ce
        SetRate.SSCombo1.Method_4(Screen.Fonts(I)) ' 方法碼推測  ' @25ec
    Next ' 本體跳回 @25ec  ' @2618
    1#  ' @2624
    SSList1.Method_4(I) ' 方法碼推測  ' @263a
    Next ' 本體跳回 @263a  ' @2652
    If (WindowState = 0) Then  ' @265e
        Me.Move(((Screen.Width - SetRate.Width) / 2#), ((Screen.Height - SetRate.Height) / 2#))  ' @266e
        ' End If/Else 標記（kind35）  ' @26be
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @26c4
End Sub

Sub SSCombo1_Click()  ' desc=5098
    ' PROCENTRY 參數描述子  ' @26d9
    SetRate.SSCombo1.Fontname = SSCombo1.Text  ' @26e5
    List.List1.Fontname = SSCombo1.Text  ' @26fb
    PrtForm.SSList1.Fontname = SSCombo1.Text  ' @2711
    Command2.Method_38() ' 方法碼推測  ' @2727
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2737
End Sub

Sub SSCommand1_Click()  ' desc=5144
    ' PROCENTRY 參數描述子  ' @274c
    List.Scalemode = 1  ' @2758
    List.List1.Refresh()  ' @2766
    List.List1.Top = 960  ' @277e
    List.List1.Left = 0  ' @2792
    List.List1.Height = 3792  ' @27a4
    List.List1.Width = 4452  ' @27b8
    PrtForm.Height = 5544  ' @27cc
    PrtForm.Width = 7740  ' @27dc
    List.Height = 5544  ' @27ec
    List.Width = 7740  ' @27fc
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2810
End Sub

