VERSION 5.00
Begin VB.Form CashIn
   BackColor       =   &H00C0C0C0&
   Caption         =   "Bond Tracker"
   BeginProperty Font
      Name            =   "Helv"
      Size            =   10.8
      Charset         =   0   ' [generated]
      Weight          =   700   ' [inferred from flag]
      Underline       =   0
      Italic          =   0
      Strikethrough   =   0
   EndProperty
   Height          =   5052
   Left            =   1824
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   2532
   Width           =   7596
   Begin SSFrame SSFrame1
      Alignment       =   2   ' [inferred VBX prop name]
      Caption         =   "Serial Number"   ' [inferred VBX prop name]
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
      Height          =   972
      Left            =   600
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   0   ' [inferred VBX prop name]
      Top             =   120
      Width           =   3852
      Begin VB.TextBox Text1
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
         Left            =   120
         TabIndex        =   1
         Text            =   "Text1"
         Top             =   360
         Width           =   3612
      End
   End
   Begin SSFrame SSFrame3
      Alignment       =   2   ' [inferred VBX prop name]
      Caption         =   "Issue Price"   ' [inferred VBX prop name]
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
      Height          =   972
      Left            =   5040
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   5   ' [inferred VBX prop name]
      Top             =   120
      Width           =   1812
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
         Height          =   492
         Left            =   120
         TabIndex        =   6
         Text            =   "Text4"
         Top             =   360
         Width           =   1572
      End
   End
   Begin SSFrame SSFrame2
      Alignment       =   2   ' [inferred VBX prop name]
      Caption         =   "Issue Date"   ' [inferred VBX prop name]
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
      Height          =   972
      Left            =   600
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   2   ' [inferred VBX prop name]
      Top             =   1440
      Width           =   3852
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
         Height          =   492
         Left            =   120
         TabIndex        =   3
         Text            =   "Text2"
         Top             =   360
         Width           =   2292
      End
      Begin VB.TextBox Text3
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
         Left            =   2640
         TabIndex        =   4
         Text            =   "Text3"
         Top             =   360
         Width           =   1092
      End
   End
   Begin SSFrame SSFrame4
      Alignment       =   2   ' [inferred VBX prop name]
      Caption         =   "Face Value"   ' [inferred VBX prop name]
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
      Height          =   972
      Left            =   5040
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   7   ' [inferred VBX prop name]
      Top             =   1440
      Width           =   1812
      Begin VB.TextBox Text5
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
         Left            =   120
         TabIndex        =   8
         Text            =   "Text5"
         Top             =   360
         Width           =   1572
      End
   End
   Begin SSFrame SSFrame5
      Alignment       =   2   ' [inferred VBX prop name]
      Caption         =   "Actual Cash Value"   ' [inferred VBX prop name]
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
      Height          =   972
      Left            =   600
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   11   ' [inferred VBX prop name]
      Top             =   2760
      Width           =   3852
      Begin VB.TextBox Text6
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
         Left            =   120
         TabIndex        =   12
         Text            =   "Text6"
         Top             =   360
         Width           =   3612
      End
   End
   Begin SSFrame SSFrame6
      Alignment       =   2   ' [inferred VBX prop name]
      Caption         =   "Date"   ' [inferred VBX prop name]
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
      Height          =   972
      Left            =   5040
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      ShadowStyle     =   1   ' [inferred VBX prop name]
      TabIndex        =   13   ' [inferred VBX prop name]
      Top             =   2760
      Width           =   1812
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
         Height          =   492
         Left            =   120
         TabIndex        =   14
         Text            =   "Text7"
         Top             =   360
         Width           =   1572
      End
   End
   Begin SSCommand SSCommand1
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BevelWidth      =   2   ' [inferred VBX prop name]
      Caption         =   "OK"   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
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
      Left            =   1920
      Outline         =   255   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      TabIndex        =   9   ' [inferred VBX prop name]
      Top             =   4080
      Width           =   1812
   End
   Begin SSCommand SSCommand2
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BevelWidth      =   2   ' [inferred VBX prop name]
      Caption         =   "Cancel"   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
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
      Left            =   3960
      Outline         =   255   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      TabIndex        =   10   ' [inferred VBX prop name]
      Top             =   4080
      Width           =   1812
   End
End
Attribute VB_Name = "CashIn"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [CashIn] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [CashIn] [no-picture] Icon sentinel len=-1 (not set at design time)
' [CashIn] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [CashIn] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [CashIn] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [SSFrame1] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [SSFrame1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSFrame3] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [SSFrame3] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSFrame2] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [SSFrame2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSFrame4] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [SSFrame4] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSFrame5] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [SSFrame5] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSFrame6] [VBX class SSFrame: requires the original .VBX; class name inferred from stream]
' [SSFrame6] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCommand1] [VBX class SSCommand: requires the original .VBX; class name inferred from stream]
' [SSCommand1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCommand1] [no-picture] Picture sentinel len=0 (not set at design time)
' [SSCommand2] [VBX class SSCommand: requires the original .VBX; class name inferred from stream]
' [SSCommand2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSCommand2] [no-picture] Picture sentinel len=0 (not set at design time)

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（CashIn） ===
    ' ENDPROC  ' @0827

Sub SSCommand1_Click()  ' desc=7638
    ' PROCENTRY 參數描述子  ' @083a
    For I = 1# To TR  ' @0848
        If (List.List1.Text = ((((Serial(I) & ",") & MM(I)) & ",") & YY(I))) Then Exit For  ' @085c
    Next ' 本體跳回 @085c  ' @08bc
    CashedRecord = I  ' @08ca
    TR = (TR - 1)  ' @08e6
    For J = I To TR  ' @08f4
        Serial(J) = Serial((J + 1#))  ' @090a
        MM(J) = MM((J + 1#))  ' @0928
        YY(J) = YY((J + 1#))  ' @0946
        Value(J) = Value((J + 1#))  ' @0964
    Next ' 本體跳回 @090a  ' @0982
    List.List1.EmptyList = (-1)  ' @098e
    For J = 1# To TR  ' @09a2
        List.List1.Method_4(((((Serial(J) & ",") & MM(J)) & ",") & YY(J))) ' 方法碼推測  ' @09b6
    Next ' 本體跳回 @09b6  ' @0a16
    Open Datafile For mode2 As #1 ' Open（推測）  ' @0a22
    MM((TR + 1)) = ""  ' @0a30
    For L = 1# To 800  ' @0a48
        If (MM(L) = "") Then Exit For  ' @0a5c
        Value(L)  ' @0a7c
    Next ' 本體跳回 @0a5c  ' @0ac2
    DoEvents  ' @0ace
    List.Text3.Text = TR  ' @0ad8
    For k = 1# To TR  ' @0af8
        Purchase = Value(k)  ' @0b0c
    Next ' 本體跳回 @0b0c  ' @0b28
    List.Text1.Text = Purchase  ' @0b34
    List.Text2.Text = (Purchase * 2#)  ' @0b5e
    ComputeRate = ((Interest * 0.01) / 4#)  ' @0b92
    For I = 1# To TR  ' @0bac
        For k = 1# To 12  ' @0bc0
            If (MM(I) = Months(k)) Then Exit For  ' @0bd4
    Next ' 本體跳回 @0bd4  ' @0bf8
    MonthNum = k  ' @0c04
    StartDay = 1  ' @0c0e
    90  ' @0c2a
    N = (N + 1#)  ' @0c42
    Next ' 本體跳回 @0c42  ' @0c50
    CurrValue = ((Value(I) * (1# + (N * ComputeRate))) * 1#)  ' @0c5c
    TotalValue = (TotalValue + CurrValue)  ' @0c86
    CurrValue = 0#  ' @0c96
    N = 0#  ' @0c9e
    Next ' 本體跳回 @0bc0  ' @0ca6
    List.Text4.Text = TotalValue  ' @0cb2
    List.Text5.Text = (Interest * 0.01)  ' @0cda
    List.List1.Visible = (-1)  ' @0d0c
    CR = 0  ' @0d22
    Cashfile = (Right$?(1, (Len(Datafile) - 3)) & "CSH")  ' @0d2a
    On Error GoTo @0fd2 ' 推測  ' @0d58
    Open Cashfile For mode1 As #1 ' Open（推測）  ' @0d5e
    If (EOF(1) = (-1)) Then  ' @0d6c
        CR = (CR + 1)  ' @0d7c
        Print #1, CashDate(CR) ' Print#（推測）  ' @0d8a
        Loop  ' @0ddc
    DoEvents  ' @0de2
    CR = (CR + 1)  ' @0dee
    CashSerial(CR) = CashIn.Text1.Text  ' @0dfc
    CashMM(CR) = CashIn.Text2.Text  ' @0e16
    CashYY(CR) = CashIn.Text3.Text  ' @0e30
    CashCost(CR) = Left$?(CashIn.Text4.Text, 2)  ' @0e4e
    CashValue(CR) = CashIn.Text6.Text  ' @0e72
    CashDate(CR) = CashIn.Text7.Text  ' @0e90
    Open Cashfile For mode2 As #1 ' Open（推測）  ' @0eac
    CashMM((CR + 1)) = ""  ' @0eba
    For L = 1# To 800  ' @0ed2
        If (CashMM(L) = "") Then Exit For  ' @0ee6
        Close/Input# 段 ['1', 'CashSerial(L)', 'CashMM(L)', 'CashYY(L)', 'CashCost(L)', 'CashValue(L)', 'CashDate(L)'] ' 檔案敘述（推測）  ' @0f06
    Next ' 本體跳回 @0ee6  ' @0f68
    DoEvents  ' @0f74
    If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @0f7e
    CashIn.Method_32() ' 方法碼推測  ' @0fba
    Exit Sub  ' @0fca
    Open Cashfile For mode2 As #1 ' Open（推測）  ' @0fd8
    DoEvents  ' @0fe6
    Err = 0 ' 4a95 錯誤清理（推測）  ' @0ff0
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0ff6
End Sub

Sub Form_Load()  ' desc=7684
    ' PROCENTRY 參數描述子  ' @100b
    If (WindowState = 0) Then  ' @1017
        Me.Move(((Screen.Width - CashIn.Width) / 2#), ((Screen.Height - CashIn.Height) / 2#))  ' @1027
        ' End If/Else 標記（kind35）  ' @1077
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @107f
End Sub

Sub SSCommand2_Click()  ' desc=7730
    ' PROCENTRY 參數描述子  ' @1094
    CashIn.Method_32() ' 方法碼推測  ' @10a0
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @10b0
End Sub

