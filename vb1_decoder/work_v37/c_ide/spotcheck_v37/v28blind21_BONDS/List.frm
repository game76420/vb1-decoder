VERSION 5.00
Begin VB.Form List
   BackColor       =   &H00C0C0C0&
   Caption         =   "Bond Tracker"
   BeginProperty Font
      Name            =   "Arial"
      Size            =   9.6
      Charset         =   0   ' [generated]
      Weight          =   700   ' [inferred from flag]
      Underline       =   0
      Italic          =   0
      Strikethrough   =   0
   EndProperty
   ForeColor       =   &H00C0C0C0&
   Height          =   4728
   Icon            =   "List.frx":0000
   Left            =   1788
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   2076
   Width           =   7620
   Begin PicBtn PicBtn1
      Caption         =   "PicBtn1"   ' [inferred VBX prop name]
      Height          =   588
      Left            =   0
      PicDown         =   "List.frx":030A
      PicUp           =   "List.frx":0E14
      Stretch         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   0   ' [inferred VBX prop name]
      Top             =   0
      Width           =   1380
   End
   Begin PicBtn PicBtn2
      Caption         =   "PicBtn1"   ' [inferred VBX prop name]
      Height          =   588
      Left            =   1380
      PicDown         =   "List.frx":191E
      PicUp           =   "List.frx":2428
      Stretch         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   1   ' [inferred VBX prop name]
      Top             =   0
      Width           =   1260
   End
   Begin PicBtn PicBtn6
      Caption         =   "PicBtn6"   ' [inferred VBX prop name]
      Height          =   588
      Left            =   2640
      PicDown         =   "List.frx":2F32
      PicUp           =   "List.frx":3A3C
      Stretch         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   21   ' [inferred VBX prop name]
      Top             =   0
      Width           =   1332
   End
   Begin PicBtn PicBtn3
      Caption         =   "PicBtn1"   ' [inferred VBX prop name]
      Height          =   588
      Left            =   3960
      PicDown         =   "List.frx":4546
      PicUp           =   "List.frx":5050
      Stretch         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   2   ' [inferred VBX prop name]
      Top             =   0
      Width           =   1200
   End
   Begin PicBtn PicBtn5
      Caption         =   "PicBtn1"   ' [inferred VBX prop name]
      Height          =   588
      Left            =   5160
      PicDown         =   "List.frx":5B5A
      PicUp           =   "List.frx":6664
      Stretch         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   3   ' [inferred VBX prop name]
      Top             =   0
      Width           =   1200
   End
   Begin PicBtn PicBtn4
      Caption         =   "PicBtn1"   ' [inferred VBX prop name]
      Height          =   588
      Left            =   6360
      PicDown         =   "List.frx":716E
      PicUp           =   "List.frx":7C78
      Stretch         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   4   ' [inferred VBX prop name]
      Top             =   0
      Width           =   1260
   End
   Begin SSPanel SSPanel2
      Alignment       =   7   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   0   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   3   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   "Registered to: Unregistered"   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Arial"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   372
      Left            =   0
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   11   ' [inferred VBX prop name]
      Top             =   600
      Width           =   4464
   End
   Begin PicBtn PicBtn8
      Caption         =   "PicBtn1"   ' [inferred VBX prop name]
      Height          =   768
      Left            =   5820
      PicDown         =   "List.frx":8782
      PicUp           =   "List.frx":928C
      Stretch         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   5   ' [inferred VBX prop name]
      Top             =   600
      Width           =   1800
   End
   Begin SSList List1
      Height          =   35
      Left            =   25   ' [inferred: geometry from scan, prop slot absent]
      Top             =   289
      Width           =   34
   End
   Begin SSCommand SSCommand1
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BevelWidth      =   2   ' [inferred VBX prop name]
      Caption         =   "Reset"   ' [inferred VBX prop name]
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   312
      Left            =   4500
      Outline         =   255   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      TabIndex        =   12   ' [inferred VBX prop name]
      Top             =   1020
      Width           =   672
   End
   Begin SSPanel SSPanel1
      Alignment       =   1   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   0   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   3   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   " Count "   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Arial"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   612
      Index           =   0   ' [inferred VBX prop name]
      Left            =   4500
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   6   ' [inferred VBX prop name]
      Top             =   1380
      Width           =   3120
      Begin VB.TextBox Text3
         BackColor       =   &H00C0C0C0&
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
         Left            =   1620
         TabIndex        =   16
         TabStop         =   0   'False
         Top             =   120
         Width           =   1392
      End
   End
   Begin SSPanel SSPanel1
      Alignment       =   1   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   0   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   3   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   " Cost "   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Arial"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   612
      Index           =   1   ' [inferred VBX prop name]
      Left            =   4500
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   7   ' [inferred VBX prop name]
      Top             =   2004
      Width           =   3120
      Begin VB.TextBox Text1
         BackColor       =   &H00C0C0C0&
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
         Left            =   1620
         TabIndex        =   17
         TabStop         =   0   'False
         Top             =   120
         Width           =   1392
      End
   End
   Begin SSPanel SSPanel1
      Alignment       =   1   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   0   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   3   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   " Current Value "   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Arial"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   612
      Index           =   2   ' [inferred VBX prop name]
      Left            =   4500
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   9   ' [inferred VBX prop name]
      Top             =   2628
      Width           =   3120
      Begin VB.TextBox Text4
         BackColor       =   &H00C0C0C0&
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
         Left            =   1620
         TabIndex        =   18
         TabStop         =   0   'False
         Top             =   120
         Width           =   1392
      End
   End
   Begin SSPanel SSPanel1
      Alignment       =   1   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   0   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   3   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   " Face Value "   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Arial"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   612
      Index           =   3   ' [inferred VBX prop name]
      Left            =   4500
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   8   ' [inferred VBX prop name]
      Top             =   3252
      Width           =   3120
      Begin VB.TextBox Text2
         BackColor       =   &H00C0C0C0&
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
         Left            =   1620
         TabIndex        =   19
         TabStop         =   0   'False
         Top             =   120
         Width           =   1392
      End
   End
   Begin SSPanel SSPanel1
      Alignment       =   1   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   0   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   3   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   " Using "   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Arial"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   612
      Index           =   4   ' [inferred VBX prop name]
      Left            =   4500
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   10   ' [inferred VBX prop name]
      Top             =   3876
      Width           =   3120
      Begin VB.TextBox Text5
         BackColor       =   &H00C0C0C0&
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
         Left            =   1620
         TabIndex        =   20
         TabStop         =   0   'False
         Top             =   120
         Width           =   1392
      End
   End
   Begin SSMenu SSMenu1
      Height          =   288
      Left            =   4860
      Top             =   4320
      Width           =   1032
   End
   Begin VB.Timer Timer1
      Interval        =   1000
      Left            =   4500   ' [inferred: VB1 Timer prop6 packed Left/Top]
      Top             =   4380   ' [inferred: VB1 Timer prop6 packed Left/Top]
   End
   Begin VB.Menu FileMenu
      Caption         =   "&File"
      Begin VB.Menu NewFileMenu
         Caption         =   "&New"
      End
      Begin VB.Menu OpenFileMenu
         Caption         =   "&Open"
      End
      Begin VB.Menu SaveAs
         Caption         =   "&Save As"
      End
      Begin VB.Menu SetInt
         Caption         =   "&Configure"
      End
      Begin VB.Menu PrinterSetup
         Caption         =   "Printer &Setup"
      End
      Begin VB.Menu PrintList
         Caption         =   "&Print"
      End
      Begin VB.Menu ExitProg
         Caption         =   "E&xit"
      End
   End
   Begin VB.Menu Edit
      Caption         =   "&Edit"
      Begin VB.Menu Addmenu
         Caption         =   "&Add"
      End
      Begin VB.Menu EditMenu
         Caption         =   "&Edit"
      End
      Begin VB.Menu CashBonds
         Caption         =   "&Cash In"
      End
      Begin VB.Menu Delete
         Caption         =   "&Delete"
      End
   End
   Begin VB.Menu ViewFileMenu
      Caption         =   "&View File"
      Begin VB.Menu ViewCurrent
         Caption         =   "&Held Bonds"
      End
      Begin VB.Menu ViewCashed
         Caption         =   "&Cashed Bonds"
      End
      Begin VB.Menu Owner
         Caption         =   "&Owner Information"
      End
   End
   Begin VB.Menu HelpMenu1
      Caption         =   "&Help"
      Begin VB.Menu HelpMenu
         Caption         =   "&Help"
      End
      Begin VB.Menu About
         Caption         =   "About"
      End
   End
End
Attribute VB_Name = "List"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [List] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [List] [structural] prop_44 = 5 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [List] [structural] prop_45 = 5 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [List] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [PicBtn1] [VBX class PicBtn: requires the original .VBX; class name inferred from stream]
' [PicBtn1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [PicBtn2] [VBX class PicBtn: requires the original .VBX; class name inferred from stream]
' [PicBtn2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [PicBtn6] [VBX class PicBtn: requires the original .VBX; class name inferred from stream]
' [PicBtn6] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [PicBtn3] [VBX class PicBtn: requires the original .VBX; class name inferred from stream]
' [PicBtn3] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [PicBtn5] [VBX class PicBtn: requires the original .VBX; class name inferred from stream]
' [PicBtn5] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [PicBtn4] [VBX class PicBtn: requires the original .VBX; class name inferred from stream]
' [PicBtn4] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel2] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [PicBtn8] [VBX class PicBtn: requires the original .VBX; class name inferred from stream]
' [PicBtn8] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [List1] [VBX class SSList: requires the original .VBX; class name inferred from stream]
' [List1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCommand1] [VBX class SSCommand: requires the original .VBX; class name inferred from stream]
' [SSCommand1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCommand1] [no-picture] Picture sentinel len=0 (not set at design time)
' [SSPanel1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSMenu1] [VBX class SSMenu: requires the original .VBX; class name inferred from stream]
' [SSMenu1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [FileMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [OpenFileMenu] [event-tail] ff3 05264f70656e (raw, not a design property)
' [ExitProg] [event-tail] ff3 054526786974 (raw, not a design property)
' [Edit] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [EditMenu] [event-tail] ff3 052645646974 (raw, not a design property)
' [ViewFileMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [HelpMenu1] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [HelpMenu] [event-tail] ff3 052648656c70 (raw, not a design property)
' [About] [event-tail] ff3 0541626f7574 (raw, not a design property)

' [declare unresolved] Declare Function GetProfileString Lib "KERNEL" (ByVal ? As String, ByVal D As String, ByVal ? As String, ByVal ReleaseDC As String, ByVal ? As Integer) As Integer
' [declare unresolved] Declare Function DoPrinterSetup Lib "PSETUP.DLL" (ByVal ? As Integer, ByVal ? As String, ByVal X1 As String) As Integer

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（List） ===
    ' Declare 記錄（見 Declare 清單）  ' @be12
    ' Declare 記錄（見 Declare 清單）  ' @be5a
    ' ENDPROC  ' @be8a

Sub Command1_Click()  ' desc=672
    ' PROCENTRY 參數描述子  ' @be9d
    Add.Text9.Text = (recordnum + 1)  ' @bead
    Add.option3.Value = (-1)  ' @bec7
    Add.Text1.Text = ""  ' @bedd
    Add.Show()  ' @bef7
    List.Method_32() ' 方法碼推測  ' @bf09
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @bf1b
End Sub

Sub Command3_Click()  ' desc=718
    ' PROCENTRY 參數描述子  ' @bf30
    End ' 1337 清理跳轉（推測）  ' @bf3c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @bf40
End Sub

Sub Command2_Click()  ' desc=764
    ' PROCENTRY 參數描述子  ' @bf55
    For I = 1# To recordnum  ' @bf67
    Next ' 本體跳回 @bf7b  ' @bf7d
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @bff3
End Sub

Sub Command4_Click()  ' desc=810
    ' PROCENTRY 參數描述子  ' @c008
    If (List1.Listindex > (-1)) Then  ' @c016
        DelWarn.Show(Modal)  ' @c02c
        If (Deleteflag = 1#) Then  ' @c040
            For I = 1# To recordnum  ' @c050
                If (List1.Text = (((((BondNum(I) & "  ") & Serial(I)) & MM(I)) & ",") & YY(I))) Then Exit For  ' @c064
        Next ' 本體跳回 @c064  ' @c0d0
            For J = I To (recordnum - 1)  ' @c0de
                BondNum(J) = BondNum(J)  ' @c0f8
                Serial(J) = Serial((J + 1#))  ' @c112
                MM(J) = MM((J + 1#))  ' @c130
                YY(J) = YY((J + 1#))  ' @c14e
        Next ' 本體跳回 @c0f8  ' @c16c
            recordnum = (recordnum - 1)  ' @c17a
            For Index = 0# To recordnum  ' @c18a
                List.List1.Method_6(0) ' 方法碼推測  ' @c19e
        Next ' 本體跳回 @c19e  ' @c1b8
            For J = 1# To recordnum  ' @c1c6
                List1.Method_4(((((BondNum(J) & "  ") & MM(J)) & ",") & YY(J))) ' 方法碼推測  ' @c1da
        Next ' 本體跳回 @c1da  ' @c232
            Open Datafile For mode2 As #1 ' Open（推測）  ' @c240
            MM((recordnum + 1)) = ""  ' @c250
            For L = 1# To 800  ' @c268
                If (MM(L) = "") Then Exit For  ' @c27c
                Value(L)  ' @c29c
        Next ' 本體跳回 @c27c  ' @c2f0
            DoEvents  ' @c2fe
            ' End If/Else 標記（kind35）  ' @c308
            ' End If/Else 標記（kind35）  ' @c30c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @c310
End Sub

Sub Command5_Click()  ' desc=856
    ' PROCENTRY 參數描述子  ' @c325
    SavedPointer = Screen.MousePointer  ' @c331
    Screen.MousePointer = 11  ' @c341
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @c353
End Sub

Sub Command6_Click()  ' desc=902
    ' PROCENTRY 參數描述子  ' @c368
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @c374
End Sub

Sub Command7_Click()  ' desc=948
    ' PROCENTRY 參數描述子  ' @c389
    SavedPointer = Screen.MousePointer  ' @c397
    Screen.MousePointer = 11  ' @c3a7
    If (List.List1.Listindex > (-1)) Then  ' @c3b9
        CT = (List.List1.Listindex + 1)  ' @c3d3
        GoTo @c40b  ' @c3ed
    Else
    CT = List.List1.Listcount  ' @c3f3
    ' End If/Else 標記（kind35）  ' @c407
    PrtForm.Refresh ' 圖形更新（推測）  ' @c40d
    PrtForm.Print "  "; ' Print（推測）  ' @c419
    PrtForm.Print " Number               Date                              Time              Distance      Comments"; ' Print（推測）  ' @c42f
    PrtForm.Print " ________________________________________________________________________________"; ' Print（推測）  ' @c4a3
    Screenlimit = 25  ' @c50b
    If (CT < Screenlimit) Then Screenlimit = CT  ' @c517
    Currentct = Screenlimit  ' @c52f
    PrtForm.Show()  ' @c54b
    Screen.MousePointer = SavedPointer  ' @c55d
    List.Method_32() ' 方法碼推測  ' @c56d
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @c57d
End Sub

Sub PicBtn1_Click(Caption)  ' desc=994
    ' PROCENTRY 參數描述子  ' @c592
    SavedPointer = Screen.MousePointer  ' @c5a6
    Screen.MousePointer = 11  ' @c5b6
    EditFlag = 0  ' @c5c8
    Add.Label3d1.Caption = (TR + 1)  ' @c5d0
    Add.Text1.Text = ""  ' @c5ea
    If (Zoom = "On") Then ExplodeForm(Add, (-1)) Else Add.Show()  ' @c602
    List.Method_32() ' 方法碼推測  ' @c63e
    Screen.MousePointer = SavedPointer  ' @c64e
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @c660
End Sub

Sub PicBtn3_Click(Caption)  ' desc=1040
    ' PROCENTRY 參數描述子  ' @c675
    If (List1.Listindex > (-1)) Then  ' @c689
        DelWarn.Show(Modal)  ' @c69f
        SavedPointer = Screen.MousePointer  ' @c6b3
        Screen.MousePointer = 11  ' @c6c3
        If (Deleteflag = 1#) Then  ' @c6d3
            List1.Visible = 0  ' @c6e1
            For I = 1# To TR  ' @c6ef
                If (List1.Text = ((((Serial(I) & ",") & MM(I)) & ",") & YY(I))) Then Exit For  ' @c703
        Next ' 本體跳回 @c703  ' @c75f
            TR = (TR - 1)  ' @c76b
            For J = I To TR  ' @c779
                Serial(J) = Serial((J + 1#))  ' @c78f
                MM(J) = MM((J + 1#))  ' @c7ad
                YY(J) = YY((J + 1#))  ' @c7cb
                Value(J) = Value((J + 1#))  ' @c7e9
        Next ' 本體跳回 @c78f  ' @c807
            List1.EmptyList = (-1)  ' @c813
            For J = 1# To TR  ' @c823
                List.List1.Method_4(((((Serial(J) & ",") & MM(J)) & ",") & YY(J))) ' 方法碼推測  ' @c837
        Next ' 本體跳回 @c837  ' @c897
            Open Datafile For mode2 As #1 ' Open（推測）  ' @c8a3
            MM((TR + 1)) = ""  ' @c8b1
            For L = 1# To 800  ' @c8c9
                If (MM(L) = "") Then Exit For  ' @c8dd
                Value(L)  ' @c8fd
        Next ' 本體跳回 @c8dd  ' @c943
            DoEvents  ' @c94f
            Text3.Text = TR  ' @c959
            For k = 1# To TR  ' @c96b
                Purchase = Value(k)  ' @c97f
        Next ' 本體跳回 @c97f  ' @c99b
            Text1.Text = Purchase  ' @c9a7
            Text2.Text = (Purchase * 2#)  ' @c9cd
            ' End If/Else 標記（kind35）  ' @c9f9
        ' End If/Else 標記（kind35）  ' @c9fd
    ComputeRate = ((Interest * 0.01) / 4#)  ' @ca03
    For I = 1# To TR  ' @ca1d
        For k = 1# To 12  ' @ca31
            If (MM(I) = Months(k)) Then Exit For  ' @ca45
    Next ' 本體跳回 @ca45  ' @ca69
    MonthNum = k  ' @ca75
    StartDay = 1  ' @ca7f
    90  ' @ca9b
    N = (N + 1#)  ' @cab3
    Next ' 本體跳回 @cab3  ' @cac1
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @cacd
    TotalValue = (TotalValue + CurrValue)  ' @caf7
    CurrValue = 0#  ' @cb07
    N = 0#  ' @cb0f
    Next ' 本體跳回 @ca31  ' @cb17
    List.Text4.Text = TotalValue  ' @cb23
    List.Text5.Text = (Interest * 0.01)  ' @cb4b
    List1.Visible = (-1)  ' @cb7d
    Screen.MousePointer = SavedPointer  ' @cb8f
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @cba1
End Sub

Sub Picbtn5_Click(Caption)  ' desc=1086
    ' PROCENTRY 參數描述子  ' @cbb6
    SavedPointer = Screen.MousePointer  ' @cbcc
    Screen.MousePointer = 11  ' @cbdc
    PrtForm.SSList1.EmptyList = (-1)  ' @cbec
    PrtForm.SSList1.Method_4(((((((((((((("No." & ",") & "Serial Number") & ",") & " Issue Date ") & ",") & ",") & "Purch.") & ",") & "Current") & ",") & "Face") & ",") & "   Date of ")) ' 方法碼推測  ' @cc00
    PrtForm.SSList1.Method_4((((((((((((("," & ",") & "Month") & ",") & "Year") & ",") & " Price") & ",") & " Value") & ",") & "Value") & ",") & "  Maturity")) ' 方法碼推測  ' @ccee
    PrtForm.SSList1.Method_4("  ") ' 方法碼推測  ' @cdbc
    For I = 1# To TR  ' @cde0
        ComputeRate = ((Interest * 0.01) / 4#)  ' @cdf4
        For k = 1# To 12  ' @ce0e
            If (MM(I) = Months(k)) Then Exit For  ' @ce22
    Next ' 本體跳回 @ce22  ' @ce46
    MonthNum = k  ' @ce52
    StartDay = 1  ' @ce5c
    slot_24e3((Now + 90)) = StartDay  ' @ce78
    Next ' 本體跳回 @ce90  ' @ce9e
    MatureDate = 0#  ' @ceaa
    MatureYrs = (72 / ComputeRate)  ' @ceb2
    MatureDate = (1 + MatureYrs)  ' @cec4
    MMString = "mmm"  ' @cee8
    YYString = " yyyy"  ' @cf00
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @cf1a
    CurrVal = "$#####0.00"  ' @cf44
    Value2 = "$####.00"  ' @cf62
    Valu = "$####.00"  ' @cf8e
    TTLPurch = Value(I)  ' @cfb2
    TTLValue = (TTLValue + CurrValue)  ' @cfce
    TTLFace = 2  ' @cfde
    If (MM(I) <> "") Then PrtForm.SSList1.Method_4(((((((((((((((((I & ",") & Serial(I)) & ",") & MM(I)) & ",") & YY(I)) & ",") & Valu) & ",") & CurrVal) & ",") & Value2) & ",") & MMString) & " -") & YYString)) ' 方法碼推測  ' @d002
    CurrValue = 0#  ' @d0e6
    N = 0#  ' @d0ee
    Next ' 本體跳回 @cdf4  ' @d0f6
    PrtForm.SSList1.Method_4(" ") ' 方法碼推測  ' @d102
    PrtForm.SSList1.Method_4((((((((" " & ",") & " ") & ",") & " ") & "Totals") & ",") & ","), ((TTLPurch & "$#.00") & ",")) ' 方法碼推測  ' @d126
    If (Zoom = "On") Then ExplodeForm(PrtForm, (-1)) Else PrtForm.Show()  ' @d200
    Screen.MousePointer = SavedPointer  ' @d23c
    List.Method_32() ' 方法碼推測  ' @d24c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @d266
End Sub

Sub PicBtn8_Click(Caption)  ' desc=1132
    ' PROCENTRY 參數描述子  ' @d27b
    Add.Show/SetFocus ' 方法 kind24（推測）  ' @d28f
    DelWarn.Show/SetFocus ' 方法 kind24（推測）  ' @d297
    EmptyWarn.Show/SetFocus ' 方法 kind24（推測）  ' @d29f
    Graph.Show/SetFocus ' 方法 kind24（推測）  ' @d2a7
    List.Show/SetFocus ' 方法 kind24（推測）  ' @d2af
    Logo.Show/SetFocus ' 方法 kind24（推測）  ' @d2b7
    OpenFile.Show/SetFocus ' 方法 kind24（推測）  ' @d2bf
    PrtForm.Show/SetFocus ' 方法 kind24（推測）  ' @d2c7
    Register.Show/SetFocus ' 方法 kind24（推測）  ' @d2cf
    SetRate.Show/SetFocus ' 方法 kind24（推測）  ' @d2d7
    CashIn.Show/SetFocus ' 方法 kind24（推測）  ' @d2df
    UserData.Show/SetFocus ' 方法 kind24（推測）  ' @d2e7
    PrtCash.Show/SetFocus ' 方法 kind24（推測）  ' @d2ef
    DateForm.Show/SetFocus ' 方法 kind24（推測）  ' @d2f7
    Form2.Show/SetFocus ' 方法 kind24（推測）  ' @d2ff
    End ' 1337 清理跳轉（推測）  ' @d307
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @d30b
End Sub

Sub ExitProg_Click()  ' desc=1178
    ' PROCENTRY 參數描述子  ' @d320
    PicBtn8_Click(Tmp)  ' @d32c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @d342
End Sub

Sub Form_Load()  ' desc=1224
    ' PROCENTRY 參數描述子  ' @d357
    EditFlag = 0  ' @d365
    Dim CenterFlag As Integer  ' @d36d
    CenterFlag = (-1)  ' @d37d
    BackColor = BKGNDGRAY  ' @d387
    FrameWidth = DEFAULTWIDTH  ' @d39d
    PaintFrames(CTLRECESSED)  ' @d3a7
    SavedPointer = Screen.MousePointer  ' @d3b9
    Screen.MousePointer = 11  ' @d3c9
    Form2.Caption = "Program Now Loading.....Please Wait..."  ' @d3db
    ExplodeForm(Form2, (-1))  ' @d415
    Max = 1000  ' @d42b
    TR = 0  ' @d437
    recordnum = 0  ' @d43f
    AppName = "Settings"  ' @d44b
    FileName = "Bonds.INI"  ' @d461
    KeyName = "Interest"  ' @d479
    Defltstr = "6"  ' @d48f
    Dim RetStr As Static/Currency  ' @d49f
    0  ' @d4b1
    nSize = 255  ' @d4c1
    GetStr = GetPrivateProfileString()  ' @d4cb
    Interest = Left$(?, GetStr)  ' @d521
    SetRate.Text1.Text = Interest  ' @d535
    AppName = "Settings"  ' @d55b
    FileName = "Bonds.ini"  ' @d571
    KeyName = "Registration Number"  ' @d589
    Defltstr = "0"  ' @d5ab
    0  ' @d5bb
    nSize = 255  ' @d5cb
    GetStr = GetPrivateProfileString()  ' @d5d5
    Left$(?, GetStr)  ' @d62b
    SetRate.Text2.Text = Left$(?, GetStr)  ' @d641
    AppName = "Settings"  ' @d661
    FileName = "Bonds.ini"  ' @d677
    KeyName = "Username"  ' @d68f
    Defltstr = "Unregistered"  ' @d6a5
    0  ' @d6bf
    nSize = 255  ' @d6cf
    GetStr = GetPrivateProfileString()  ' @d6d9
    NameString = Left$(?, GetStr)  ' @d72f
    SetRate.Text3.Text = Left$(?, GetStr)  ' @d741
    AppName = "Settings"  ' @d761
    FileName = "Bonds.ini"  ' @d777
    KeyName = "Filename"  ' @d78f
    Defltstr = "Bonds.bnd"  ' @d7a5
    0  ' @d7bd
    nSize = 255  ' @d7cd
    GetStr = GetPrivateProfileString()  ' @d7d7
    Datafile = Left$(?, GetStr)  ' @d82d
    KeyName = "Zoom"  ' @d845
    Defltstr = "On"  ' @d857
    0  ' @d867
    nSize = 255  ' @d877
    GetStr = GetPrivateProfileString()  ' @d881
    Zoom = Left$(?, GetStr)  ' @d8d7
    If (Zoom = "On") Then SetRate.SSOption1.Value = (-1)  ' @d8e9
    If (Zoom = "Off") Then SetRate.SSOption2.Value = (-1)  ' @d911
    KeyName = "Font"  ' @d93f
    Defltstr = "Arial"  ' @d951
    0  ' @d965
    nSize = 255  ' @d975
    GetStr = GetPrivateProfileString()  ' @d97f
    Font = Left$(?, GetStr)  ' @d9d5
    On Error GoTo @ee93 ' 推測  ' @d9e7
    List.List1.Fontname = Font  ' @d9ed
    PrtForm.SSList1.Fontname = Font  ' @da01
    PrtCash.SSList1.Fontname = Font  ' @da15
    SetRate.SSCombo1.Text = Font  ' @da29
    SetRate.SSCombo1.Fontname = Font  ' @da3d
    SSPanel2.Fontname = Font  ' @da51
    SSMenu1.Fontname = Font  ' @da61
    PrtCash.SSMenu1.Fontname = Font  ' @da71
    PrtForm.SSMenu1.Fontname = Font  ' @da85
    SetRate.Text2.Fontname = Font  ' @da99
    SetRate.Text3.Fontname = Font  ' @daad
    KeyName = "FontSize"  ' @dac5
    Defltstr = "10.8"  ' @dadb
    0  ' @daed
    nSize = 255  ' @dafd
    GetStr = GetPrivateProfileString()  ' @db07
    Fontsize = Left$(?, GetStr)  ' @db5d
    List.List1.Fontsize = Fontsize  ' @db73
    PrtForm.SSList1.Fontsize = Fontsize  ' @db85
    PrtCash.SSList1.Fontsize = Fontsize  ' @db97
    PrtForm.SSMenu1.Fontsize = Fontsize  ' @dba9
    PrtCash.SSMenu1.Fontsize = Fontsize  ' @dbbb
    KeyName = "MainTop"  ' @dbd5
    Defltstr = "1644"  ' @dbeb
    0  ' @dbfd
    nSize = 255  ' @dc0d
    GetStr = GetPrivateProfileString()  ' @dc17
    MainTop = Left$(?, GetStr)  ' @dc6d
    List.Top = MainTop  ' @dc81
    KeyName = "MainLeft"  ' @dc95
    Defltstr = "1740"  ' @dcab
    0  ' @dcbd
    nSize = 255  ' @dccd
    GetStr = GetPrivateProfileString()  ' @dcd7
    MainLeft = Left$(?, GetStr)  ' @dd2d
    List.Left = MainLeft  ' @dd41
    KeyName = "MainWidth"  ' @dd55
    Defltstr = "7788"  ' @dd6d
    0  ' @dd7f
    nSize = 255  ' @dd8f
    GetStr = GetPrivateProfileString()  ' @dd99
    MainWidth = Left$(?, GetStr)  ' @ddef
    List.Width = MainWidth  ' @de03
    KeyName = "MainHeight"  ' @de17
    Defltstr = "5544"  ' @de2f
    0  ' @de41
    nSize = 255  ' @de51
    GetStr = GetPrivateProfileString()  ' @de5b
    MainHeight = Left$(?, GetStr)  ' @deb1
    List.Height = MainHeight  ' @dec5
    List.Scalemode = 1  ' @ded5
    KeyName = "ListTop"  ' @dee7
    Defltstr = "960"  ' @defd
    0  ' @df0f
    nSize = 255  ' @df1f
    GetStr = GetPrivateProfileString()  ' @df29
    ListTop = Left$(?, GetStr)  ' @df7f
    List.List1.Top = ListTop  ' @df93
    KeyName = "ListLeft"  ' @dfab
    Defltstr = "0"  ' @dfc1
    0  ' @dfd1
    nSize = 255  ' @dfe1
    GetStr = GetPrivateProfileString()  ' @dfeb
    ListLeft = Left$(?, GetStr)  ' @e041
    List.List1.Left = ListLeft  ' @e055
    KeyName = "ListWidth"  ' @e06d
    Defltstr = "4452"  ' @e085
    0  ' @e097
    nSize = 255  ' @e0a7
    GetStr = GetPrivateProfileString()  ' @e0b1
    ListWidth = Left$(?, GetStr)  ' @e107
    List.List1.Width = ListWidth  ' @e11b
    KeyName = "ListHeight"  ' @e133
    Defltstr = "3792"  ' @e14b
    0  ' @e15d
    nSize = 255  ' @e16d
    GetStr = GetPrivateProfileString()  ' @e177
    ListHeight = Left$(?, GetStr)  ' @e1cd
    List.List1.Height = ListHeight  ' @e1e1
    KeyName = "ViewTop"  ' @e1fb
    Defltstr = "960"  ' @e211
    0  ' @e223
    nSize = 255  ' @e233
    GetStr = GetPrivateProfileString()  ' @e23d
    ViewTop = Left$(?, GetStr)  ' @e293
    PrtForm.Top = ViewTop  ' @e2a7
    PrtCash.Top = ViewTop  ' @e2b7
    KeyName = "ViewLeft"  ' @e2cb
    Defltstr = "0"  ' @e2e1
    0  ' @e2f1
    nSize = 255  ' @e301
    GetStr = GetPrivateProfileString()  ' @e30b
    ViewLeft = Left$(?, GetStr)  ' @e361
    PrtForm.Left = ViewLeft  ' @e375
    PrtCash.Left = ViewLeft  ' @e385
    KeyName = "ViewWidth"  ' @e399
    Defltstr = "4452"  ' @e3b1
    0  ' @e3c3
    nSize = 255  ' @e3d3
    GetStr = GetPrivateProfileString()  ' @e3dd
    ViewWidth = Left$(?, GetStr)  ' @e433
    PrtForm.Width = ViewWidth  ' @e447
    PrtCash.Width = ViewWidth  ' @e457
    KeyName = "ViewHeight"  ' @e46b
    Defltstr = "3972"  ' @e483
    0  ' @e495
    nSize = 255  ' @e4a5
    GetStr = GetPrivateProfileString()  ' @e4af
    ViewHeight = Left$(?, GetStr)  ' @e505
    PrtForm.Height = ViewHeight  ' @e519
    PrtCash.Height = ViewHeight  ' @e529
    For I = 1# To Len(NameString)  ' @e541
        (Asc(Right$?(I, (I + 1#))) * 3.3)  ' @e55b
    Next ' 本體跳回 @e55b  ' @e593
    If ? Then  ' @e59f
        SSPanel2.Caption = ("Registered to: " & NameString)  ' @e5af
        SetRate.SSFrame3.Visible = 0  ' @e5d9
        SetRate.SSPanel2.Visible = (-1)  ' @e5eb
        GoTo @e7d7  ' @e5ff
    Else
    1  ' @e605
    NameString = "Unregistered"  ' @e60f
    SSPanel2.Caption = NameString  ' @e629
    AppName = "Settings"  ' @e639
    FileName = "Bonds.ini"  ' @e64f
    KeyName = "Registration Number"  ' @e667
    NewVal = "0"  ' @e689
    ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @e699
    If (ResultCode = 0) Then  ' @e6d3
        MsgBox("Error updating INI file!", 16, "ERROR!")  ' @e6e1
        ' End If/Else 標記（kind35）  ' @e721
    KeyName = "UserName"  ' @e727
    NewVal = NameString  ' @e73d
    ResultCode = WritePrivateProfileString(AppName, KeyName, NewVal, FileName)  ' @e747
    If (ResultCode = 0) Then  ' @e781
        MsgBox("Error updating INI file!", 16, "ERROR!")  ' @e78f
        ' End If/Else 標記（kind35）  ' @e7cf
    ' End If/Else 標記（kind35）  ' @e7d3
    Months(1) = "January "  ' @e7d9
    Months(2) = "February "  ' @e7f3
    Months(3) = "March "  ' @e80f
    Months(4) = "April "  ' @e827
    Months(5) = "May "  ' @e83f
    Months(6) = "June "  ' @e855
    Months(7) = "July "  ' @e86d
    Months(8) = "August "  ' @e885
    Months(9) = "September "  ' @e89f
    Months(10) = "October "  ' @e8bb
    Months(11) = "November "  ' @e8d5
    Months(12) = "December "  ' @e8f3
    Form2.Method_32() ' 方法碼推測  ' @e915
    If ? Then  ' @e925
        Screen.MousePointer = SavedPointer  ' @e935
        Register.Show(Modal)  ' @e945
        ' End If/Else 標記（kind35）  ' @e959
    On Error GoTo @ed6b ' 推測  ' @e961
    Open Datafile For mode1 As #1 ' Open（推測）  ' @e967
    If (EOF(1) = (-1)) Then  ' @e975
        TR = (TR + 1)  ' @e985
        Print #1, Value(TR) ' Print#（推測）  ' @e993
        List.List1.Method_4(((((Serial(TR) & ",") & MM(TR)) & ",") & YY(TR))) ' 方法碼推測  ' @e9cd
        recordnum = (recordnum + 1)  ' @ea27
        Purchase = Value(TR)  ' @ea35
        Loop  ' @ea4f
    DoEvents  ' @ea55
    List.Text1.Text = Purchase  ' @ea5f
    List.Text2.Text = (Purchase * 2#)  ' @ea89
    List.Text3.Text = TR  ' @eab7
    ComputeRate = ((Interest * 0.01) / 4#)  ' @eadb
    For I = 1# To TR  ' @eaf5
        For k = 1# To 12  ' @eb09
            If (MM(I) = Months(k)) Then Exit For  ' @eb1d
    Next ' 本體跳回 @eb1d  ' @eb41
    MonthNum = k  ' @eb4d
    StartDay = 1  ' @eb57
    90  ' @eb73
    N = (N + 1#)  ' @eb8b
    Next ' 本體跳回 @eb8b  ' @eb99
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @eba5
    TotalValue = (TotalValue + CurrValue)  ' @ebcf
    CurrValue = 0#  ' @ebdf
    N = 0#  ' @ebe7
    Next ' 本體跳回 @eb09  ' @ebef
    Text4.Text = TotalValue  ' @ebfb
    Text5.Text = (Interest * 0.01)  ' @ec1f
    UserFile = (Right$?(1, (Len(Datafile) - 3)) & "USR")  ' @ec4f
    Open UserFile For mode1 As #1 ' Open（推測）  ' @ec7b
    Print #1, UserName ' Print#（推測）  ' @ec89
    Print #1, UserAddress ' Print#（推測）  ' @ec99
    Print #1, UserCity ' Print#（推測）  ' @eca9
    Print #1, UserZip ' Print#（推測）  ' @ecb9
    Print #1, UserSSN ' Print#（推測）  ' @ecc9
    DoEvents  ' @ecd9
    List.List1.Caption = ("Bonds issued to: " & UserName)  ' @ece3
    If (Zoom = "On") Then ExplodeForm(List, CenterFlag) Else List.Show()  ' @ed17
    Screen.MousePointer = SavedPointer  ' @ed4f
    Exit Sub  ' @ed5f
    Screen.MousePointer = SavedPointer  ' @ed71
    Form2.Method_32() ' 方法碼推測  ' @ed81
    If (WindowState = 0) Then  ' @ed93
        Me.Move(((Screen.Width - List.Width) / 2#), ((Screen.Height - List.Height) / 2#))  ' @eda3
        ' End If/Else 標記（kind35）  ' @edf3
    If (Zoom = "On") Then ExplodeForm(List, CenterFlag) Else List.Show()  ' @edf9
    Screen.MousePointer = SavedPointer  ' @ee31
    MsgBox("There was a problem opening the data file.")  ' @ee41
    OpenFileMenu_Click()  ' @ee83
    Exit Sub  ' @ee8b
    Font = "Helv"  ' @ee99
    Err = 0 ' 4a95 錯誤清理（推測）  ' @eeab
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @eeb1
End Sub

Sub InitCtl(c, InOut, D)  ' desc=1270
    ' PROCENTRY 參數描述子  ' @eec6
    HighLight(c, InOut, D)  ' @eeec
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @ef04
End Sub

Sub PaintFrames(InOut)  ' desc=1316
    ' PROCENTRY 參數描述子  ' @ef19
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @ef45
End Sub

Sub Form_Paint()  ' desc=1362
    ' PROCENTRY 參數描述子  ' @ef5a
    PaintFrames(CTLRAISED)  ' @ef66
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @ef76
End Sub

Sub PicBtn2_Click(Caption)  ' desc=1408
    ' PROCENTRY 參數描述子  ' @ef8b
    SavedPointer = Screen.MousePointer  ' @ef9f
    Screen.MousePointer = 11  ' @efaf
    If (List1.Listindex > (-1)) Then  ' @efc1
        EditFlag = 1  ' @efd7
        For I = 1# To (TR + 1)  ' @efe1
            If (List1.Text = ((((Serial(I) & ",") & MM(I)) & ",") & YY(I))) Then Exit For  ' @eff9
    Next ' 本體跳回 @eff9  ' @f055
        Add.Label3d1.Caption = (List.List1.Listindex + 1)  ' @f063
        Add.Text1.Text = Serial(I)  ' @f087
        Add.Text7.Text = Value(I)  ' @f0a5
        Add.Text2.Text = MM(I)  ' @f0cb
        Add.Text4.Text = YY(I)  ' @f0e7
        For J = 0# To Add.List6.Listcount  ' @f107
            If Add.List6.List(J) Then Add.List6.Listindex = J  ' @f123
    Next ' 本體跳回 @f123  ' @f16b
        For J = 0# To Add.List1.Listcount  ' @f177
            If (MM(I) = Add.List1.List(J)) Then Add.List1.Listindex = J  ' @f193
    Next ' 本體跳回 @f193  ' @f1cf
        For J = 0# To Add.List3.Listcount  ' @f1db
            If (YY(I) = Add.List3.List(J)) Then Add.List3.Listindex = J  ' @f1f7
    Next ' 本體跳回 @f1f7  ' @f237
        If (Zoom = "On") Then ExplodeForm(Add, (-1)) Else Add.Show()  ' @f247
        List.Method_32() ' 方法碼推測  ' @f283
        ' End If/Else 標記（kind35）  ' @f293
    Screen.MousePointer = SavedPointer  ' @f297
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @f2a9
End Sub

Sub SetInt_Click()  ' desc=1454
    ' PROCENTRY 參數描述子  ' @f2be
    InterestTmp = Interest  ' @f2ca
    SetRate.Text1.Text = Interest  ' @f2d4
    SetRate.SSCombo1.Text = List.List1.Fontname  ' @f2f6
    If (Zoom = "On") Then ExplodeForm(SetRate, (-1)) Else SetRate.Show()  ' @f310
    List.Method_32() ' 方法碼推測  ' @f34c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @f360
End Sub

Sub List1_Click()  ' desc=1500
    ' PROCENTRY 參數描述子  ' @f375
    If (List.List1.Listindex <> (-1)) Then  ' @f381
        ComputeRate = ((Interest * 0.01) / 4#)  ' @f39d
        I = (List1.Listindex + 1)  ' @f3b7
        For k = 1# To 12  ' @f3cd
            If (MM(I) = Months(k)) Then Exit For  ' @f3e1
    Next ' 本體跳回 @f3e1  ' @f405
        MonthNum = k  ' @f411
        StartDay = 1  ' @f41b
        90  ' @f437
        N = (N + 1#)  ' @f44f
        Next ' 本體跳回 @f44f  ' @f45d
        CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @f469
        Text4.Text = CurrValue  ' @f493
        List.Text1.Text = Value(I)  ' @f4b9
        List.Text2.Text = Value(I)  ' @f4eb
        List.Text3.Text = I  ' @f523
        ' End If/Else 標記（kind35）  ' @f545
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @f549
End Sub

Sub About_Click()  ' desc=1546
    ' PROCENTRY 參數描述子  ' @f55e
    If (Zoom = "On") Then ExplodeForm(Logo, (-1)) Else Logo.Show()  ' @f56a
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @f5a6
End Sub

Sub Addmenu_Click()  ' desc=1592
    ' PROCENTRY 參數描述子  ' @f5bb
    EditFlag = 0  ' @f5c7
    Add.Label3d1.Caption = (TR + 1)  ' @f5cf
    Add.Text1.Text = ""  ' @f5e9
    If (Zoom = "On") Then ExplodeForm(Add, (-1)) Else Add.Show()  ' @f601
    List.Method_32() ' 方法碼推測  ' @f63d
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @f64f
End Sub

Sub EditMenu_Click()  ' desc=1638
    ' PROCENTRY 參數描述子  ' @f664
    If (List1.Listindex > (-1)) Then  ' @f670
        EditFlag = 1  ' @f686
        For I = 1# To (TR + 1)  ' @f690
            If (List1.Text = ((((Serial(I) & ",") & MM(I)) & ",") & YY(I))) Then Exit For  ' @f6a8
    Next ' 本體跳回 @f6a8  ' @f704
        Add.Label3d1.Caption = (List.List1.Listindex + 1)  ' @f712
        Add.Text1.Text = Serial(I)  ' @f736
        Add.Text7.Text = Value(I)  ' @f754
        Add.Text2.Text = MM(I)  ' @f77a
        Add.Text4.Text = YY(I)  ' @f796
        For J = 0# To Add.List6.Listcount  ' @f7b6
            If Add.List6.List(J) Then Add.List6.Listindex = J  ' @f7d2
    Next ' 本體跳回 @f7d2  ' @f81a
        For J = 0# To Add.List1.Listcount  ' @f826
            If (MM(I) = Add.List1.List(J)) Then Add.List1.Listindex = J  ' @f842
    Next ' 本體跳回 @f842  ' @f87e
        For J = 0# To Add.List3.Listcount  ' @f88a
            If (YY(I) = Add.List3.List(J)) Then Add.List3.Listindex = J  ' @f8a6
    Next ' 本體跳回 @f8a6  ' @f8e6
        If (Zoom = "On") Then ExplodeForm(Add, (-1)) Else Add.Show()  ' @f8f4
        List.Method_32() ' 方法碼推測  ' @f930
        ' End If/Else 標記（kind35）  ' @f940
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @f946
End Sub

Sub Delete_Click()  ' desc=1684
    ' PROCENTRY 參數描述子  ' @f95b
    If (List1.Listindex > (-1)) Then  ' @f967
        DelWarn.Show(Modal)  ' @f97d
        If (Deleteflag = 1#) Then  ' @f991
            For I = 1# To TR  ' @f99f
                If (List1.Text = ((((Serial(I) & ",") & MM(I)) & ",") & YY(I))) Then Exit For  ' @f9b3
        Next ' 本體跳回 @f9b3  ' @fa0f
            TR = (TR - 1)  ' @fa1b
            For J = I To TR  ' @fa29
                Serial(J) = Serial((J + 1#))  ' @fa3f
                MM(J) = MM((J + 1#))  ' @fa5d
                YY(J) = YY((J + 1#))  ' @fa7b
                Value(J) = Value((J + 1#))  ' @fa99
        Next ' 本體跳回 @fa3f  ' @fab7
            For M = 1# To List.List1.Listcount  ' @fac3
                List1.Method_6(0) ' 方法碼推測  ' @fadf
        Next ' 本體跳回 @fadf  ' @faf1
            For J = 1# To TR  ' @fafd
                List.List1.Method_4(((((Serial(J) & ",") & MM(J)) & ",") & YY(J))) ' 方法碼推測  ' @fb11
        Next ' 本體跳回 @fb11  ' @fb71
            Open Datafile For mode2 As #1 ' Open（推測）  ' @fb7d
            MM((TR + 1)) = ""  ' @fb8b
            For L = 1# To 800  ' @fba3
                If (MM(L) = "") Then Exit For  ' @fbb7
                Value(L)  ' @fbd7
        Next ' 本體跳回 @fbb7  ' @fc1d
            DoEvents  ' @fc29
            Text3.Text = (Text3.Text - 1#)  ' @fc33
            For k = 1# To TR  ' @fc51
                Purchase = Value(k)  ' @fc65
        Next ' 本體跳回 @fc65  ' @fc81
            Text1.Text = Purchase  ' @fc8d
            Text2.Text = (Purchase * 2#)  ' @fcb3
            ' End If/Else 標記（kind35）  ' @fcdf
        ' End If/Else 標記（kind35）  ' @fce3
    ComputeRate = ((Interest * 0.01) / 4#)  ' @fce9
    For I = 1# To TR  ' @fd03
        For k = 1# To 12  ' @fd17
            If (MM(I) = Months(k)) Then Exit For  ' @fd2b
    Next ' 本體跳回 @fd2b  ' @fd4f
    MonthNum = k  ' @fd5b
    StartDay = 1  ' @fd65
    90  ' @fd81
    N = (N + 1#)  ' @fd99
    Next ' 本體跳回 @fd99  ' @fda7
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @fdb3
    TotalValue = (TotalValue + CurrValue)  ' @fddd
    CurrValue = 0#  ' @fded
    N = 0#  ' @fdf5
    Next ' 本體跳回 @fd17  ' @fdfd
    List.Text4.Text = TotalValue  ' @fe09
    List.Text5.Text = (Interest * 0.01)  ' @fe31
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @fe65
End Sub

Sub ViewFile_Click()  ' desc=1730
    ' PROCENTRY 參數描述子  ' @fe7a
    Picbtn5_Click(Tmp)  ' @fe86
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @fe9e
End Sub

Sub PicBtn4_Click(Caption)  ' desc=1776
    ' PROCENTRY 參數描述子  ' @feb3
    If ? Then  ' @fec7
        Tmp = MsgBox("This feature requires registration")  ' @fed7
        GoTo @10899  ' @ff13
    Else
    If (TR > 3) Then  ' @ff1b
        Graph.PlotPic.Autoredraw = (-1)  ' @ff29
        Graph.PlotPic.Refresh ' 圖形更新（推測）  ' @ff3d
        Me.Refresh ' 圖形更新（推測）  ' @ff4d
        Xmin = 1#  ' @ff55
        count = TR  ' @ff5d
        Ymax = 0#  ' @ff69
        For I = 1# To count  ' @ff71
            If Ymax Then Ymax = 2  ' @ff83
    Next ' 本體跳回 @ff83  ' @ffbb
        Xmax = count  ' @ffc7
        Graph.PlotPic.Forecolor = 16711680  ' @ffd1
        Graph.XminLabel.Caption = Xmin  ' @ffe7
        Graph.XmaxLabel.Caption = Xmax  ' @fffd
        Graph.YminLabel.Caption = Ymin  ' @10013
        Graph.YmaxLabel.Caption = Ymax  ' @10029
        Graph.Ylabel.Caption = " Value "  ' @1004f
        Graph.Xlabel.Caption = " Bond Number "  ' @1006f
        Graph.SSPanel1.Caption = " Standard Graph "  ' @10095
        Dim Vtic As Single: Dim Htic As Single  ' @100c1
        Dim Shapefac As Single  ' @100db
        Graph.PlotPic.Forecolor = 12632256  ' @100eb
        Graph.PlotPic.Scalemode = 1  ' @10101
        Shapefac = (Graph.PlotPic.Width / Graph.PlotPic.Height)  ' @10113
        Vtic = (0.02 * (Ymax - Ymin))  ' @10137
        Htic = (0.02 * (Xmax - Xmin))  ' @10155
        (Ymin - Vtic)  ' @10173
        If (Ymax < 50) Then Z = 1#  ' @101ab
        If (Ymax > 50) Then Z = 10#  ' @101c3
        If (Ymax > 200) Then Z = 25  ' @101db
        If (Ymax > 499) Then Z = 50  ' @101f7
        If (Ymax > 1000) Then Z = 100  ' @10213
        Z  ' @1022f
        Graph.PlotPic.Line ((Xmin - Htic), (Ymin + I))-((Xmax + Htic), (Ymin + I))  ' @10245
        Next ' 本體跳回 @10245  ' @10283
        For I = 0# To Xmax  ' @1028f
            Graph.PlotPic.Line ((Xmin + I), (Ymin - Vtic))-((Xmin + I), (Ymax + Vtic))  ' @102a1
    Next ' 本體跳回 @102a1  ' @102df
        Graph.PlotPic.Line (Xmax, (Ymin - Vtic))-(Xmax, (Ymin + Vtic))  ' @102eb
        For I = 1# To count  ' @1031d
            Graph.PlotPic.Line ((Xmin + I), (Ymin - Vtic))-((Xmin + I), (Ymin + Vtic))  ' @1032f
    Next ' 本體跳回 @1032f  ' @1036d
        Graph.PlotPic.Line ((Xmin - Htic), Ymax)-((Xmin + Htic), Ymax)  ' @10379
        I.Line (1#, Ymax)-(Z, Graph.PlotPic), (Xmin - Htic)  ' @103ab
        Next ' 本體跳回 @103c1  ' @103ff
        Graph.PlotPic.CurrentX = 1  ' @1040d
        Graph.PlotPic.CurrentY = Value(1)  ' @10421
        Graph.PlotPic.Forecolor = 16711680  ' @1043f
        For I = 1# To count  ' @10455
            Graph.PlotPic.Line (I, Value(I), 2) ' 座標未全還原  ' @10467
            Graph.PlotPic.Circle (I, Value(I), 2, 0.05)  ' @10493
    Next ' 本體跳回 @10467  ' @104c7
        Graph.PlotPic.CurrentX = 1  ' @104d7
        Graph.PlotPic.CurrentY = Value(1)  ' @104eb
        Graph.PlotPic.Forecolor = 255  ' @10503
        For I = 1# To count  ' @10519
            Graph.PlotPic.Line (I, Value(I)) ' 座標未全還原  ' @1052b
            Graph.PlotPic.Circle (I, Value(I), 0.05)  ' @10551
    Next ' 本體跳回 @1052b  ' @1057f
        Graph.PlotPic.CurrentX = 1  ' @1058f
        ComputeRate = ((Interest * 0.01) / 4#)  ' @105a3
        For k = 1# To 12  ' @105bd
            If (MM(1) = Months(k)) Then Exit For  ' @105d1
    Next ' 本體跳回 @105d1  ' @105f1
        MonthNum = k  ' @105fd
        StartDay = 1  ' @10607
        N = (N + 1#)  ' @1061f
        Next ' 本體跳回 @10637  ' @10645
        StartY = ((Value(1) * (1# + (N * ComputeRate))) * 1#)  ' @10651
        Graph.PlotPic.CurrentY = StartY  ' @10677
        N = 0#  ' @1068b
        Graph.PlotPic.Forecolor = 0  ' @10693
        For I = 1# To TR  ' @106a9
            ComputeRate = ((Interest * 0.01) / 4#)  ' @106bd
            For k = 1# To 12  ' @106d7
                If (MM(I) = Months(k)) Then Exit For  ' @106eb
        Next ' 本體跳回 @106eb  ' @1070f
        MonthNum = k  ' @1071b
        StartDay = 1  ' @10725
        90  ' @10741
        N = (N + 1#)  ' @10759
    Next ' 本體跳回 @10759  ' @10767
        CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @10773
        Graph.PlotPic.Line (I, CurrValue) ' 座標未全還原  ' @1079d
        Graph.PlotPic.Circle (I, CurrValue, 0.05)  ' @107b9
        CurrValue = 0#  ' @107dd
        N = 0#  ' @107e5
        Next ' 本體跳回 @106bd  ' @107ed
        If (Zoom = "On") Then ExplodeForm(Graph, (-1)) Else Graph.Show()  ' @107f9
        List.Method_32() ' 方法碼推測  ' @10835
        GoTo @10895  ' @10845
    Else
    Tmp = MsgBox("You must have atleast 3 bonds to plot a graph")  ' @1084b
    ' End If/Else 標記（kind35）  ' @10891
    ' End If/Else 標記（kind35）  ' @10895
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @10899
End Sub

Sub SSCommand1_Click()  ' desc=1822
    ' PROCENTRY 參數描述子  ' @108ae
    ComputeRate = ((Interest * 0.01) / 4#)  ' @108bc
    For I = 1# To TR  ' @108d6
        For k = 1# To 12  ' @108ea
            If (MM(I) = Months(k)) Then Exit For  ' @108fe
    Next ' 本體跳回 @108fe  ' @10922
    MonthNum = k  ' @1092e
    StartDay = 1  ' @10938
    90  ' @10954
    N = (N + 1#)  ' @1096c
    Next ' 本體跳回 @1096c  ' @1097a
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @10986
    TotalValue = (TotalValue + CurrValue)  ' @109b0
    CurrValue = 0#  ' @109c0
    N = 0#  ' @109c8
    Next ' 本體跳回 @108ea  ' @109d0
    Text4.Text = TotalValue  ' @109dc
    For I = 1# To TR  ' @10a04
        Purchase = Value(I)  ' @10a18
    Next ' 本體跳回 @10a18  ' @10a34
    Text1.Text = Purchase  ' @10a40
    Text2.Text = (Purchase * 2#)  ' @10a66
    Text3.Text = TR  ' @10a90
    List.List1.Listindex = (-1)  ' @10aae
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @10ac4
End Sub

Sub List1_DblClick()  ' desc=1868
    ' PROCENTRY 參數描述子  ' @10ad9
    If (List1.Listindex > (-1)) Then  ' @10ae7
        EditFlag = 1  ' @10afd
        For I = 1# To (TR + 1)  ' @10b07
            If (List1.Text = ((((Serial(I) & ",") & MM(I)) & ",") & YY(I))) Then Exit For  ' @10b1f
    Next ' 本體跳回 @10b1f  ' @10b7b
        Add.Label3d1.Caption = (List.List1.Listindex + 1)  ' @10b89
        Add.Text1.Text = Serial(I)  ' @10bad
        Add.Text7.Text = Value(I)  ' @10bcb
        Add.Text2.Text = MM(I)  ' @10bf1
        Add.Text4.Text = YY(I)  ' @10c0d
        For J = 0# To Add.List6.Listcount  ' @10c2d
            If Add.List6.List(J) Then Add.List6.Listindex = J  ' @10c49
    Next ' 本體跳回 @10c49  ' @10c91
        For J = 0# To Add.List1.Listcount  ' @10c9d
            If (MM(I) = Add.List1.List(J)) Then Add.List1.Listindex = J  ' @10cb9
    Next ' 本體跳回 @10cb9  ' @10cf5
        For J = 0# To Add.List3.Listcount  ' @10d01
            If (YY(I) = Add.List3.List(J)) Then Add.List3.Listindex = J  ' @10d1d
    Next ' 本體跳回 @10d1d  ' @10d5d
        If (Zoom = "On") Then ExplodeForm(Add, (-1)) Else Add.Show()  ' @10d6b
        List.Method_32() ' 方法碼推測  ' @10da7
        ' End If/Else 標記（kind35）  ' @10db7
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @10dbf
End Sub

Sub PrintList_Click()  ' desc=1914
    ' PROCENTRY 參數描述子  ' @10dd4
    SavedPointer = Screen.MousePointer  ' @10de0
    Screen.MousePointer = 11  ' @10df0
    Printer.Fontname = Font  ' @10e00
    Printer.Fontsize = List.List1.Fontsize  ' @10e10
    Printer.Print "No.", 6, "Serial Number", 27, "Issue Date", 46, "Purch.", 54, "Current", 65, "Face", 74, "Date of "; ' Print（推測）  ' @10e26
    Printer.Print 24, "Month", 38, "Year", 46, " Price", 55, " Value", 65, "Value", 73, "  Maturity"; ' Print（推測）  ' @10eda
    Printer.Print "------------------------------------------------------------------------------------------------------------"; ' Print（推測）  ' @10f76
    For I = 1# To TR  ' @10ff6
        ComputeRate = ((Interest * 0.01) / 4#)  ' @1100a
        For k = 1# To 12  ' @11024
            If (MM(I) = Months(k)) Then Exit For  ' @11038
    Next ' 本體跳回 @11038  ' @1105c
    MonthNum = k  ' @11068
    StartDay = 1  ' @11072
    N = (90 + 1#)  ' @1108e
    Next ' 本體跳回 @110a6  ' @110b4
    MatureDate = 0#  ' @110c0
    MatureYrs = (72 / ComputeRate)  ' @110c8
    MatureDate = (1 + MatureYrs)  ' @110da
    MMString = "mmm"  ' @110fe
    YYString = " yyyy"  ' @11116
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @11130
    CurrVal = "$#####0.00"  ' @1115a
    Value2 = "$####"  ' @11178
    Valu = "$####"  ' @111a2
    TTLPurch = Value(I)  ' @111c4
    TTLValue = (TTLValue + CurrValue)  ' @111e0
    TTLFace = 2  ' @111f0
    If (MM(I) <> "") Then Printer.Print I, 6, Serial(I), 24, MM(I), 38, YY(I), 46, Valu, 54, CurrVal, 65, Value2, 74, MMString, 80, YYString; ' Print（推測）  ' @11214
    CurrValue = 0#  ' @112c8
    N = 0#  ' @112d0
    Next ' 本體跳回 @1100a  ' @112d8
    Printer.Print " "; ' Print（推測）  ' @112e4
    Printer.Print 38, "Totals", 45, TTLPurch, "$#.", 53, TTLValue, "$#.", 64, TTLFace, "$#."; ' Print（推測）  ' @112fa
    Printer.Method_34() ' 方法碼推測  ' @11370
    Screen.MousePointer = SavedPointer  ' @11380
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @11396
End Sub

Sub HelpMenu_Click()  ' desc=1960
    ' PROCENTRY 參數描述子  ' @113ab
    On Error GoTo @11437 ' 推測  ' @113b7
    Tmp = RuntimeFn_9("WinHelp.Exe", 1)  ' @113bd
    RuntimeFn_0("Windows Help")  ' @113e3
    SendKeys("%FOBonds.Hlp{Enter}")  ' @11405
    Exit Sub  ' @1142f
    Tmp = MsgBox("There was a problem opening Bond Tracker Help")  ' @1143d
    Exit Sub  ' @11483
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @11489
End Sub

Sub PicBtn6_Click(Caption)  ' desc=2006
    ' PROCENTRY 參數描述子  ' @1149e
    CashedRecord = 0  ' @114b2
    If (List1.Listindex > (-1)) Then  ' @114ba
        Tmp = MsgBox("Are you sure you want to cash in this Bond?", 36)  ' @114d0
        SavedPointer = Screen.MousePointer  ' @11518
        Screen.MousePointer = 11  ' @11528
        For I = 1# To TR  ' @1153a
            If (List.List1.Text = ((((Serial(I) & ",") & MM(I)) & ",") & YY(I))) Then Exit For  ' @1154e
    Next ' 本體跳回 @1154e  ' @115ae
        CashedRecord = I  ' @115bc
        CashIn.Text1.Text = Serial(CashedRecord)  ' @115c8
        CashIn.Text2.Text = MM(CashedRecord)  ' @115e2
        CashIn.Text3.Text = YY(CashedRecord)  ' @115fc
        CashIn.Text4.Text = Value(CashedRecord)  ' @11618
        CashIn.Text5.Text = Value(CashedRecord)  ' @11642
        CashIn.Text6.Text = ""  ' @11672
        CashIn.Text7.Text = Date$  ' @1168a
        If (Tmp = 6) Then  ' @1169e
            If (Zoom = "On") Then ExplodeForm(CashIn, (-1)) Else CashIn.Show()  ' @116ac
            CashIn.Text6.Method_38() ' 方法碼推測  ' @116e8
            ' End If/Else 標記（kind35）  ' @11700
        Screen.MousePointer = SavedPointer  ' @11704
        ' End If/Else 標記（kind35）  ' @11714
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1171c
End Sub

Sub PrinterSetup_Click()  ' desc=2052
    ' PROCENTRY 參數描述子  ' @11731
    RetStr = 0  ' @1173f
    RetStrSize = Len(RetStr)  ' @1174f
    X = GetProfileString("windows", "device", "", RetStr, RetStrSize)  ' @11763
    I = InStr(RetStr, ",")  ' @117cf
    If (I > 0) Then  ' @117e7
        a = Left$(RetStr, (I - 1))  ' @117f5
        b = Right$(RetStr, (Len(RetStr) - I))  ' @1180b
        J = InStr(b, ",")  ' @11827
        If (J > 0) Then  ' @1183f
            DriverName = Left$(b, (J - 1))  ' @1184d
            PortName = Right$(b, (Len(b) - J))  ' @11863
            ' End If/Else 標記（kind35）  ' @1187f
    ' End If/Else 標記（kind35）  ' @11883
    r = DoPrinterSetup(List.hwnd, DriverName, PortName)  ' @1188d
    If (Not r) Then MsgBox(((("Can't run Printer Setup" & Chr$(13)) & Chr$(10)) & "Please check your installation"), 64, "Printer Setup")  ' @118bd
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @11949
End Sub

Sub OpenFileMenu_Click()  ' desc=2098
    ' PROCENTRY 參數描述子  ' @1195e
    OpenFile.File1.Enabled = (-1)  ' @1196a
    OpenFile.Text1.Text = "*.BND"  ' @1197e
    OpenFile.Command1.Caption = "Open"  ' @1199c
    If (Zoom = "On") Then ExplodeForm(OpenFile, (-1)) Else OpenFile.Show()  ' @119b8
    OpenFile.Text1.Method_38() ' 方法碼推測  ' @119f4
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @11a0c
End Sub

Sub NewFileMenu_Click()  ' desc=2144
    ' PROCENTRY 參數描述子  ' @11a21
    OpenFile.File1.Enabled = 0  ' @11a2d
    OpenFile.Text1.Text = "*.BND"  ' @11a3f
    OpenFile.Command1.Caption = "Create File"  ' @11a5d
    If (Zoom = "On") Then ExplodeForm(OpenFile, (-1)) Else OpenFile.Show()  ' @11a81
    OpenFile.Text1.Method_38() ' 方法碼推測  ' @11abd
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @11ad5
End Sub

Sub SaveAs_Click()  ' desc=2190
    ' PROCENTRY 參數描述子  ' @11aea
    OpenFile.File1.Enabled = 0  ' @11af6
    OpenFile.Command1.Caption = "Save"  ' @11b08
    OpenFile.Text1.Text = Datafile  ' @11b24
    OpenFile.Show()  ' @11b38
    OpenFile.Text1.Method_38() ' 方法碼推測  ' @11b4a
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @11b62
End Sub

Sub Form_Unload(Cancel)  ' desc=2236
    ' PROCENTRY 參數描述子  ' @11b77
    If ? Then  ' @11b8b
        List.Method_32() ' 方法碼推測  ' @11b9b
        Form2.Caption = "Thank You for using Bond Tracker!  Please Register!"  ' @11bab
        ExplodeForm(Form2, (-1))  ' @11bf3
        Start = Timer  ' @11c07
        Finish = Timer  ' @11c0f
        While ((Finish - Start) < 7#)  ' @11c17
            Finish = Timer  ' @11c2b
        Wend  ' @11c33
        ' End If/Else 標記（kind35）  ' @11c39
    Add.Show/SetFocus ' 方法 kind24（推測）  ' @11c3d
    DelWarn.Show/SetFocus ' 方法 kind24（推測）  ' @11c45
    EmptyWarn.Show/SetFocus ' 方法 kind24（推測）  ' @11c4d
    Graph.Show/SetFocus ' 方法 kind24（推測）  ' @11c55
    List.Show/SetFocus ' 方法 kind24（推測）  ' @11c5d
    Logo.Show/SetFocus ' 方法 kind24（推測）  ' @11c65
    OpenFile.Show/SetFocus ' 方法 kind24（推測）  ' @11c6d
    PrtForm.Show/SetFocus ' 方法 kind24（推測）  ' @11c75
    Register.Show/SetFocus ' 方法 kind24（推測）  ' @11c7d
    SetRate.Show/SetFocus ' 方法 kind24（推測）  ' @11c85
    CashIn.Show/SetFocus ' 方法 kind24（推測）  ' @11c8d
    UserData.Show/SetFocus ' 方法 kind24（推測）  ' @11c95
    PrtCash.Show/SetFocus ' 方法 kind24（推測）  ' @11c9d
    DateForm.Show/SetFocus ' 方法 kind24（推測）  ' @11ca5
    Form2.Show/SetFocus ' 方法 kind24（推測）  ' @11cad
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @11cb7
End Sub

Sub Form_Resize()  ' desc=2282
    ' PROCENTRY 參數描述子  ' @11ccc
    If (WindowState = 0) Then  ' @11cd8
        Me.Move(((Screen.Width - List.Width) / 2#), ((Screen.Height - List.Height) / 2#))  ' @11ce8
        ' End If/Else 標記（kind35）  ' @11d38
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @11d40
End Sub

Sub SSCommand2_Click()  ' desc=2328
    ' PROCENTRY 參數描述子  ' @11d55
    CashedRecord = 0  ' @11d61
    If (List1.Listindex > (-1)) Then  ' @11d69
        Tmp = MsgBox("Are you sure you want to cash in this Bond?", 36)  ' @11d7f
        SavedPointer = Screen.MousePointer  ' @11dc7
        Screen.MousePointer = 11  ' @11dd7
        For I = 1# To TR  ' @11de9
            If (List.List1.Text = ((((Serial(I) & ",") & MM(I)) & ",") & YY(I))) Then Exit For  ' @11dfd
    Next ' 本體跳回 @11dfd  ' @11e5d
        CashedRecord = I  ' @11e6b
        CashIn.Text1.Text = Serial(CashedRecord)  ' @11e77
        CashIn.Text2.Text = MM(CashedRecord)  ' @11e91
        CashIn.Text3.Text = YY(CashedRecord)  ' @11eab
        CashIn.Text4.Text = Value(CashedRecord)  ' @11ec7
        CashIn.Text5.Text = Value(CashedRecord)  ' @11ef1
        CashIn.Text6.Text = ""  ' @11f21
        CashIn.Text7.Text = Date$  ' @11f39
        If (Tmp = 6) Then  ' @11f4d
            If (Zoom = "On") Then ExplodeForm(CashIn, (-1)) Else CashIn.Show()  ' @11f5b
            CashIn.Text6.Method_38() ' 方法碼推測  ' @11f97
            ' End If/Else 標記（kind35）  ' @11faf
        Screen.MousePointer = SavedPointer  ' @11fb3
        ' End If/Else 標記（kind35）  ' @11fc3
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @11fc9
End Sub

Sub ViewCurrent_Click()  ' desc=2374
    ' PROCENTRY 參數描述子  ' @11fde
    Picbtn5_Click(Tmp)  ' @11fea
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @12000
End Sub

Sub ViewCashed_Click()  ' desc=2420
    ' PROCENTRY 參數描述子  ' @12015
    CashFile = (Right$?(1, (Len(Datafile) - 3)) & "CSH")  ' @12021
    CR = 0  ' @1204d
    On Error GoTo @121b1 ' 推測  ' @12055
    Open CashFile For mode1 As #1 ' Open（推測）  ' @1205b
    If (EOF(1) = (-1)) Then  ' @12069
        CR = (CR + 1)  ' @12079
        Print #1, CashDate(CR) ' Print#（推測）  ' @12087
        Loop  ' @120d9
    DoEvents  ' @120df
    StartDate = Date$  ' @120ed
    EndDate = Date$  ' @120f5
    For I = 1# To CR  ' @120fd
        If StartDate Then StartDate = CashDate(I)  ' @12111
    Next ' 本體跳回 @12111  ' @12139
    DateForm.Text1.Text = StartDate  ' @12145
    DateForm.Text3.Text = EndDate  ' @12159
    If (Zoom = "On") Then ExplodeForm(DateForm, (-1)) Else DateForm.Show()  ' @1216d
    Exit Sub  ' @121a9
    MsgBox("There was a problem opening your file.")  ' @121b7
    Exit Sub  ' @121f5
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @121ff
End Sub

Sub Owner_Click()  ' desc=2466
    ' PROCENTRY 參數描述子  ' @12214
    UserFile = (Right$?(1, (Len(Datafile) - 3)) & "USR")  ' @12220
    Open UserFile For mode1 As #6 ' Open（推測）  ' @1224c
    Print #1, UserName ' Print#（推測）  ' @1225a
    Print #1, UserAddress ' Print#（推測）  ' @1226a
    Print #1, UserCity ' Print#（推測）  ' @1227a
    Print #1, UserState ' Print#（推測）  ' @1228a
    Print #1, UserZip ' Print#（推測）  ' @1229a
    Print #1, UserSSN ' Print#（推測）  ' @122aa
    DoEvents  ' @122ba
    UserData.Text1.Text = UserName  ' @122c6
    UserData.Text3.Text = UserAddress  ' @122da
    UserData.Text4.Text = UserCity  ' @122ee
    UserData.Text5.Text = UserState  ' @12302
    UserData.Text6.Text = UserZip  ' @12316
    UserData.Text2.Text = UserSSN  ' @1232a
    If (Zoom = "On") Then ExplodeForm(UserData, (-1)) Else UserData.Show()  ' @12340
    List.Method_32() ' 方法碼推測  ' @1237c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1238c
End Sub

Sub CashBonds_Click()  ' desc=2512
    ' PROCENTRY 參數描述子  ' @123a1
    PicBtn6_Click(Tmp)  ' @123ad
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @123c3
End Sub

Sub Text3_GotFocus()  ' desc=2558
    ' PROCENTRY 參數描述子  ' @123d8
    PicBtn1.Method_38() ' 方法碼推測  ' @123e4
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @123f4
End Sub

Sub TEXT1_GotFocus()  ' desc=2604
    ' PROCENTRY 參數描述子  ' @12409
    PicBtn1.Method_38() ' 方法碼推測  ' @12415
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @12425
End Sub

Sub Text4_GotFocus()  ' desc=2650
    ' PROCENTRY 參數描述子  ' @1243a
    PicBtn1.Method_38() ' 方法碼推測  ' @12446
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @12456
End Sub

Sub Text2_GotFocus()  ' desc=2696
    ' PROCENTRY 參數描述子  ' @1246b
    PicBtn1.Method_38() ' 方法碼推測  ' @12477
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @12487
End Sub

Sub Text5_GotFocus()  ' desc=2742
    ' PROCENTRY 參數描述子  ' @1249c
    PicBtn1.Method_38() ' 方法碼推測  ' @124a8
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @124b8
End Sub

