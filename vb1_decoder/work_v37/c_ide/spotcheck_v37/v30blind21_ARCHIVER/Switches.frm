VERSION 5.00
Begin VB.Form Switches
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   1
   Caption         =   "Switches"
   ForeColor       =   &H00808000&
   Height          =   5805
   Left            =   1200
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   840
   Width           =   7365
   Begin SSFrame Frame3D1
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "PKZIP/PKUNZIP"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H000000FF&   ' [inferred VBX prop name]
      Height          =   3255
      Left            =   120
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   25   ' [inferred VBX prop name]
      Top             =   120
      Width           =   3495
      Begin SSCheck ZipSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Move Files (Delete Original) -m"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   0   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   0   ' [inferred VBX prop name]
         Top             =   360
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3135
      End
      Begin SSCheck ZipSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Set ZIP Time/Date to Oldest -o"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   1   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   1   ' [inferred VBX prop name]
         Top             =   720
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3015
      End
      Begin SSCheck ZipSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Retain Original File Date -k"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   2   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   2   ' [inferred VBX prop name]
         Top             =   1080
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3015
      End
      Begin SSCheck ZipSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Include Hidden/Sys Files -whs"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   3   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   3   ' [inferred VBX prop name]
         Top             =   1440
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3015
      End
      Begin SSCheck ZipSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Password Encrypt -s"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   4   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   4   ' [inferred VBX prop name]
         Top             =   1800
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3015
      End
      Begin SSCheck UnZipSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Create Dirs on Extract  -d"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   0   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   5   ' [inferred VBX prop name]
         Top             =   2160
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3015
      End
      Begin SSCheck UnZipSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Overwrite exist file on extract -o"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   1   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   6   ' [inferred VBX prop name]
         Top             =   2520
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3015
      End
      Begin SSCheck UnZipSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Password Decrypt -s"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   2   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   7   ' [inferred VBX prop name]
         Top             =   2880
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3015
      End
   End
   Begin SSFrame Frame3D3
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "LHA"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H000000FF&   ' [inferred VBX prop name]
      Height          =   3255
      Left            =   3720
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   28   ' [inferred VBX prop name]
      Top             =   120
      Width           =   3495
      Begin SSCheck LhaSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Compress and Update u"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   0   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   8   ' [inferred VBX prop name]
         Top             =   360
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3135
      End
      Begin SSCheck LhaSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Move Files (Delete Original) m"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   1   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   9   ' [inferred VBX prop name]
         Top             =   720
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3135
      End
      Begin SSCheck LhaSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Recurce Paths /r1"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   2   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   10   ' [inferred VBX prop name]
         Top             =   1080
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3135
      End
      Begin SSCheck LhaSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Ignore Time Comparison /c2"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   3   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   11   ' [inferred VBX prop name]
         Top             =   1440
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3135
      End
      Begin SSCheck LhaSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "No Message /m2"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   4   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   12   ' [inferred VBX prop name]
         Top             =   1800
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3135
      End
      Begin SSCheck LhaSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Time Stamp of Newest File /t1"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   5   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   13   ' [inferred VBX prop name]
         Top             =   2160
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3135
      End
      Begin SSCheck LhaSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "No Compression /z1"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   6   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   14   ' [inferred VBX prop name]
         Top             =   2520
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3135
      End
      Begin SSCheck LhaSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Compatible with LH113c /o1"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   7   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   15   ' [inferred VBX prop name]
         Top             =   2880
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3135
      End
   End
   Begin SSFrame Frame3D2
      Alignment       =   0   ' [inferred VBX prop name]
      Caption         =   "ARJ"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H000000FF&   ' [inferred VBX prop name]
      Height          =   1695
      Left            =   120
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   27   ' [inferred VBX prop name]
      Top             =   3480
      Width           =   7095
      Begin SSCheck ArjSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Allow any File Attribute -a"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   0   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   16   ' [inferred VBX prop name]
         Top             =   240
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3135
      End
      Begin SSCheck ArjSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Set Archive Time Stamp -s"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   4   ' [inferred VBX prop name]
         Left            =   3720
         TabIndex        =   20   ' [inferred VBX prop name]
         Top             =   240
         Value           =   0   ' [inferred VBX prop name]
         Width           =   2655
      End
      Begin SSCheck ArjSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Skip Time Stamp Check -c"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   1   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   17   ' [inferred VBX prop name]
         Top             =   600
         Value           =   0   ' [inferred VBX prop name]
         Width           =   2655
      End
      Begin SSCheck ArjSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Update Files -u"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   5   ' [inferred VBX prop name]
         Left            =   3720
         TabIndex        =   21   ' [inferred VBX prop name]
         Top             =   600
         Value           =   0   ' [inferred VBX prop name]
         Width           =   2655
      End
      Begin SSCheck ArjSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Move Files (Delete Original) -d"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   2   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   18   ' [inferred VBX prop name]
         Top             =   960
         Value           =   0   ' [inferred VBX prop name]
         Width           =   2895
      End
      Begin SSCheck ArjSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Exclude Paths from File Names -e"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   6   ' [inferred VBX prop name]
         Left            =   3720
         TabIndex        =   22   ' [inferred VBX prop name]
         Top             =   960
         Value           =   0   ' [inferred VBX prop name]
         Width           =   3255
      End
      Begin SSCheck ArjSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Only New Files -n"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   3   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   19   ' [inferred VBX prop name]
         Top             =   1320
         Value           =   0   ' [inferred VBX prop name]
         Width           =   2655
      End
      Begin SSCheck ArjSwitch
         Alignment       =   0   ' [inferred VBX prop name]
         Caption         =   "Garble with Password -g"   ' [inferred VBX prop name]
         Font3D          =   1   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   7   ' [inferred VBX prop name]
         Left            =   3720
         TabIndex        =   23   ' [inferred VBX prop name]
         Top             =   1320
         Value           =   0   ' [inferred VBX prop name]
         Width           =   2655
      End
   End
   Begin VB.CommandButton Command1
      Caption         =   "&OK"
      Default         =   -1   'True
      Height          =   375
      Left            =   1440
      TabIndex        =   24
      Top             =   5280
      Width           =   1215
   End
   Begin VB.CommandButton Command3
      Caption         =   "Clear &All"
      Height          =   375
      Left            =   4800
      TabIndex        =   26
      Top             =   5280
      Width           =   1215
   End
End
Attribute VB_Name = "Switches"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Switches] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Switches] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Switches] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Frame3D1] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ZipSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ZipSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ZipSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ZipSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ZipSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ZipSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ZipSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ZipSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ZipSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ZipSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [UnZipSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [UnZipSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [UnZipSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [UnZipSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [UnZipSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [UnZipSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Frame3D3] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D3] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [LhaSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [LhaSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [LhaSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [LhaSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [LhaSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [LhaSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [LhaSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [LhaSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [LhaSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [LhaSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [LhaSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [LhaSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [LhaSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [LhaSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [LhaSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [LhaSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Frame3D2] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [Frame3D2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ArjSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ArjSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ArjSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ArjSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ArjSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ArjSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ArjSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ArjSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ArjSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ArjSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ArjSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ArjSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ArjSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ArjSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [ArjSwitch] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [ArjSwitch] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（Switches） ===
    Dim slot_0034(5) As Integer  ' @0cd2
    Dim slot_004c(3) As Integer  ' @0cea
    Dim slot_0064(8) As Integer  ' @0d02
    Dim slot_007c(8) As Integer  ' @0d1a
    ' ENDPROC  ' @0d32

Sub Command1_Click()  ' desc=3932
    ' PROCENTRY 參數描述子  ' @0d45
    ZipPasswordSwitch = False  ' @0d51
    UnZipPasswordSwitch = False  ' @0d5b
    ArjPasswordSwitch = False  ' @0d65
    ZipSwitchOptions = " "  ' @0d6f
    UnzipSwitchOptions = " "  ' @0d7f
    LhaSwitchOptions = " a "  ' @0d8f
    ArjSwitchOptions = " a "  ' @0da1
    For x = 0# To 4#  ' @0db3
        If (slot_00ee(x).prop_0156 <> False) Then  ' @0dc3
            slot_0034(x) = 1  ' @0de1
            If (x = 0#) Then  ' @0df1
                ZipSwitchOptions = (ZipSwitchOptions & "-m ")  ' @0dff
        ElseIf (x = 1#) Then  ' @0e17
            ZipSwitchOptions = (ZipSwitchOptions & "-o ")  ' @0e29
    ElseIf (x = 2#) Then  ' @0e41
            ZipSwitchOptions = (ZipSwitchOptions & "-k ")  ' @0e53
    ElseIf (x = 3#) Then  ' @0e6b
            ZipSwitchOptions = (ZipSwitchOptions & "-whs ")  ' @0e7d
    ElseIf (x = 4#) Then  ' @0e97
            ZipSwitchOptions = (ZipSwitchOptions & "-s ")  ' @0ea9
            ZipPasswordSwitch = True  ' @0ec1
            ' End If/Else 標記（kind35）  ' @0ecb
        GoTo @0ee9  ' @0ecf
    Else
        slot_0034(x) = 0  ' @0ed5
        ' End If/Else 標記（kind35）  ' @0ee5
    Next ' 本體跳回 @0dc3  ' @0ee9
    If (Right$(ZipSwitchOptions, 1) <> " ") Then ZipSwitchOptions = (ZipSwitchOptions & " ")  ' @0ef5
    For x = 0# To 2#  ' @0f27
        If (slot_0106(x).prop_0156 <> False) Then  ' @0f37
            slot_004c(x) = 1  ' @0f55
            If (x = 0#) Then  ' @0f65
                UnzipSwitchOptions = (UnzipSwitchOptions & "-d ")  ' @0f73
        ElseIf (x = 1#) Then  ' @0f8b
            UnzipSwitchOptions = (UnzipSwitchOptions & "-o ")  ' @0f9d
    ElseIf (x = 2#) Then  ' @0fb5
            UnzipSwitchOptions = (UnzipSwitchOptions & "-s ")  ' @0fc7
            UnZipPasswordSwitch = True  ' @0fdf
            ' End If/Else 標記（kind35）  ' @0fe9
        GoTo @1007  ' @0fed
    Else
        slot_004c(x) = 0  ' @0ff3
        ' End If/Else 標記（kind35）  ' @1003
    Next ' 本體跳回 @0f37  ' @1007
    If (Right$(UnzipSwitchOptions, 1) <> " ") Then UnzipSwitchOptions = (UnzipSwitchOptions & " ")  ' @1013
    For x = 0# To 7#  ' @1045
        If (slot_0116(x).prop_0156 <> False) Then  ' @1055
            slot_0064(x) = 1  ' @1073
            If (x = 0#) Then  ' @1083
                LhaSwitchOptions = " u "  ' @1091
        ElseIf (x = 1#) Then  ' @10a3
            LhaSwitchOptions = " m "  ' @10b5
    ElseIf (x = 2#) Then  ' @10c7
            LhaSwitchOptions = (LhaSwitchOptions & "/x1")  ' @10d9
    ElseIf (x = 3#) Then  ' @10f1
            If (Len(LhaSwitchOptions) > 3) Then  ' @1103
                LhaSwitchOptions = (LhaSwitchOptions & "c2")  ' @1117
                GoTo @114f  ' @112d
        Else
            LhaSwitchOptions = (LhaSwitchOptions & "/c2")  ' @1133
            ' End If/Else 標記（kind35）  ' @114b
    ElseIf (x = 4#) Then  ' @114f
            If (Len(LhaSwitchOptions) > 3) Then  ' @1161
                LhaSwitchOptions = (LhaSwitchOptions & "m2")  ' @1175
                GoTo @11ad  ' @118b
        Else
            LhaSwitchOptions = (LhaSwitchOptions & "/m2")  ' @1191
            ' End If/Else 標記（kind35）  ' @11a9
    ElseIf (x = 5#) Then  ' @11ad
            If (Len(LhaSwitchOptions) > 3) Then  ' @11bf
                LhaSwitchOptions = (LhaSwitchOptions & "t1")  ' @11d3
                GoTo @120b  ' @11e9
        Else
            LhaSwitchOptions = (LhaSwitchOptions & "/t1")  ' @11ef
            ' End If/Else 標記（kind35）  ' @1207
    ElseIf (x = 6#) Then  ' @120b
            If (Len(LhaSwitchOptions) > 3) Then  ' @121d
                LhaSwitchOptions = (LhaSwitchOptions & "z1")  ' @1231
                GoTo @1269  ' @1247
        Else
            LhaSwitchOptions = (LhaSwitchOptions & "/z1")  ' @124d
            ' End If/Else 標記（kind35）  ' @1265
    ElseIf (x = 7#) Then  ' @1269
            If (Len(LhaSwitchOptions) > 3) Then  ' @127b
                LhaSwitchOptions = (LhaSwitchOptions & "o1")  ' @128f
                GoTo @12c7  ' @12a5
        Else
            LhaSwitchOptions = (LhaSwitchOptions & "/o1")  ' @12ab
            ' End If/Else 標記（kind35）  ' @12c3
            ' End If/Else 標記（kind35）  ' @12c7
        GoTo @12e5  ' @12cb
    Else
        slot_0064(x) = 0  ' @12d1
        ' End If/Else 標記（kind35）  ' @12e1
    Next ' 本體跳回 @1055  ' @12e5
    For x = 0# To 7#  ' @12f1
        If (slot_0126(x).prop_0156 <> False) Then  ' @1301
            slot_007c(x) = 1  ' @131f
            If (x = 0#) Then  ' @132f
                ArjSwitchOptions = (ArjSwitchOptions & "-a ")  ' @133d
        ElseIf (x = 1#) Then  ' @1355
            ArjSwitchOptions = (ArjSwitchOptions & "-c ")  ' @1367
    ElseIf (x = 2#) Then  ' @137f
            ArjSwitchOptions = (ArjSwitchOptions & "-d ")  ' @1391
    ElseIf (x = 3#) Then  ' @13a9
            ArjSwitchOptions = (ArjSwitchOptions & "-n ")  ' @13bb
    ElseIf (x = 4#) Then  ' @13d3
            ArjSwitchOptions = (ArjSwitchOptions & "-s ")  ' @13e5
    ElseIf (x = 5#) Then  ' @13fd
            ArjSwitchOptions = (ArjSwitchOptions & "-u ")  ' @140f
    ElseIf (x = 6#) Then  ' @1427
            ArjSwitchOptions = (ArjSwitchOptions & "-e ")  ' @1439
    ElseIf (x = 7#) Then  ' @1451
            ArjSwitchOptions = (ArjSwitchOptions & "-g ")  ' @1463
            ArjPasswordSwitch = True  ' @147b
            ' End If/Else 標記（kind35）  ' @1485
        GoTo @14a3  ' @1489
    Else
        slot_007c(x) = 0  ' @148f
        ' End If/Else 標記（kind35）  ' @149f
    Next ' 本體跳回 @1301  ' @14a3
    If (Right$(LhaSwitchOptions, 1) <> " ") Then  ' @14b1
        LhaSwitchOptions = (LhaSwitchOptions & " ")  ' @14cd
        ' End If/Else 標記（kind35）  ' @14e3
    If (Right$(ArjSwitchOptions, 1) <> " ") Then  ' @14e7
        ArjSwitchOptions = (ArjSwitchOptions & " ")  ' @1503
        ' End If/Else 標記（kind35）  ' @1519
    slot_0136.Show/SetFocus ' 方法 kind24（推測）  ' @151f
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1527
End Sub

Sub Command2_Click()  ' desc=3978
    ' PROCENTRY 參數描述子  ' @153c
    slot_0136.Method_32() ' 方法碼推測  ' @1548
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1558
End Sub

Sub Command3_Click()  ' desc=4024
    ' PROCENTRY 參數描述子  ' @156d
    ZipSwitchOptions = ""  ' @157d
    UnzipSwitchOptions = ""  ' @158b
    ZipPasswordSwitch = False  ' @1599
    UnZipPasswordSwitch = False  ' @15a3
    For x = 0 To 4  ' @15af
        slot_00ee(x).prop_0156 = False  ' @15bf
    Next ' 本體跳回 @15bf  ' @15d5
    For x = 0 To 2  ' @15e3
        slot_0106(x).prop_0156 = False  ' @15f3
    Next ' 本體跳回 @15f3  ' @1609
    For x = 0 To 7  ' @1617
        slot_0116(x).prop_0156 = False  ' @1627
    Next ' 本體跳回 @1627  ' @163d
    For x = 0 To 7  ' @164b
        slot_0126(x).prop_0156 = False  ' @165b
    Next ' 本體跳回 @165b  ' @1671
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @167f
End Sub

Sub Form_Load()  ' desc=4070
    ' PROCENTRY 參數描述子  ' @1694
    For x = 0# To 4#  ' @16a0
        If (slot_0034(x) = 1) Then  ' @16b0
            slot_00ee(x).prop_0156 = True  ' @16c6
            GoTo @1700  ' @16de
    Else
        slot_00ee(x).prop_0156 = False  ' @16e4
        ' End If/Else 標記（kind35）  ' @16fc
    Next ' 本體跳回 @16b0  ' @1700
    For x = 0# To 2#  ' @170c
        If (slot_004c(x) = 1) Then  ' @171c
            slot_0106(x).prop_0156 = True  ' @1732
            GoTo @176c  ' @174a
    Else
        slot_0106(x).prop_0156 = False  ' @1750
        ' End If/Else 標記（kind35）  ' @1768
    Next ' 本體跳回 @171c  ' @176c
    For x = 0# To 7#  ' @1778
        If (slot_0064(x) = 1) Then  ' @1788
            slot_0116(x).prop_0156 = True  ' @179e
            GoTo @17d8  ' @17b6
    Else
        slot_0116(x).prop_0156 = False  ' @17bc
        ' End If/Else 標記（kind35）  ' @17d4
    Next ' 本體跳回 @1788  ' @17d8
    For x = 0# To 7#  ' @17e4
        If (slot_007c(x) = 1) Then  ' @17f4
            slot_0126(x).prop_0156 = True  ' @180a
            GoTo @1844  ' @1822
    Else
        slot_0126(x).prop_0156 = False  ' @1828
        ' End If/Else 標記（kind35）  ' @1840
    Next ' 本體跳回 @17f4  ' @1844
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1850
End Sub

