VERSION 2.00
Begin Form Graphform
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   1
   Caption         =   "Graph"
   ClientHeight    =   6270
   ClientLeft      =   210
   ClientTop       =   2325
   ClientWidth     =   9405
   ClipControls    =   0   'False
   Height          =   6270
   HelpContextID   =   401
   Icon            =   Graphfor.FRX:0000
   Left            =   210
   LinkTopic       =   "Form3"
   MDIChild        =   -1   'True
   ScaleMode       =   1
   Top             =   2325
   Width           =   9405
   Begin Frame Frame4
      BackColor       =   &H00C0C0C0&
      Caption         =   "Explode Pie"
      Height          =   735
      Left            =   60
      TabIndex        =   26
      Top             =   1800
      Width           =   1995
      Begin ComboBox Sectionslist
         BackColor       =   &H00C0C0C0&
         Enabled         =   0   'False
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   300
         Left            =   120
         Style           =   2
         TabIndex        =   27
         Text            =   ""
         Top             =   300
         Width           =   1335
      End
   End
   Begin Frame Explodepie
      BackColor       =   &H00C0C0C0&
      Caption         =   "Grid Lines"
      Height          =   555
      Left            =   60
      TabIndex        =   23
      Top             =   1200
      Width           =   1995
      Begin CheckBox Gridlinebox
         BackColor       =   &H00C0C0C0&
         Caption         =   "V"
         Height          =   195
         Index           =   1
         Left            =   1320
         TabIndex        =   25
         Top             =   300
         Width           =   555
      End
      Begin CheckBox Gridlinebox
         BackColor       =   &H00C0C0C0&
         Caption         =   "H"
         Height          =   195
         Index           =   0
         Left            =   180
         TabIndex        =   24
         Top             =   300
         Width           =   555
      End
   End
   Begin Frame Barframe
      BackColor       =   &H00C0C0C0&
      Caption         =   "Style"
      Height          =   1815
      Left            =   120
      TabIndex        =   16
      Top             =   2520
      Width           =   1935
      Begin OptionButton Stylebox
         BackColor       =   &H00C0C0C0&
         Caption         =   "Z-clustered"
         Height          =   195
         Index           =   6
         Left            =   180
         TabIndex        =   22
         Top             =   1500
         Width           =   1455
      End
      Begin OptionButton Stylebox
         BackColor       =   &H00C0C0C0&
         Caption         =   "Horizontal Stack"
         Height          =   195
         Index           =   3
         Left            =   180
         TabIndex        =   21
         Top             =   1260
         Width           =   1455
      End
      Begin OptionButton Stylebox
         BackColor       =   &H00C0C0C0&
         Caption         =   "Stacked %"
         Height          =   195
         Index           =   4
         Left            =   180
         TabIndex        =   20
         Top             =   1020
         Width           =   1455
      End
      Begin OptionButton Stylebox
         BackColor       =   &H00C0C0C0&
         Caption         =   "Stacked"
         Height          =   195
         Index           =   2
         Left            =   180
         TabIndex        =   19
         Top             =   780
         Width           =   1455
      End
      Begin OptionButton Stylebox
         BackColor       =   &H00C0C0C0&
         Caption         =   "Horizontal"
         Height          =   195
         Index           =   1
         Left            =   180
         TabIndex        =   18
         Top             =   540
         Width           =   1455
      End
      Begin OptionButton Stylebox
         BackColor       =   &H00C0C0C0&
         Caption         =   "Vertical"
         Height          =   195
         Index           =   0
         Left            =   180
         TabIndex        =   17
         Top             =   300
         Value           =   -1   'True
         Width           =   1455
      End
   End
   Begin Frame Frame1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Type"
      Height          =   1035
      Left            =   60
      TabIndex        =   9
      Top             =   120
      Width           =   1995
      Begin OptionButton Graphtype
         BackColor       =   &H00C0C0C0&
         Caption         =   "Area"
         Height          =   255
         Index           =   8
         Left            =   960
         TabIndex        =   15
         Top             =   720
         Width           =   975
      End
      Begin OptionButton Graphtype
         BackColor       =   &H00C0C0C0&
         Caption         =   "Line"
         Height          =   255
         Index           =   6
         Left            =   60
         TabIndex        =   14
         Top             =   720
         Width           =   975
      End
      Begin OptionButton Graphtype
         BackColor       =   &H00C0C0C0&
         Caption         =   "3D Bar"
         Height          =   255
         Index           =   4
         Left            =   960
         TabIndex        =   13
         Top             =   480
         Value           =   -1   'True
         Width           =   975
      End
      Begin OptionButton Graphtype
         BackColor       =   &H00C0C0C0&
         Caption         =   "2D Bar"
         Height          =   255
         Index           =   3
         Left            =   60
         TabIndex        =   12
         Top             =   480
         Width           =   975
      End
      Begin OptionButton Graphtype
         BackColor       =   &H00C0C0C0&
         Caption         =   "3D Pie"
         Height          =   255
         Index           =   2
         Left            =   960
         TabIndex        =   11
         Top             =   240
         Width           =   975
      End
      Begin OptionButton Graphtype
         BackColor       =   &H00C0C0C0&
         Caption         =   "2D Pie"
         Height          =   255
         Index           =   1
         Left            =   60
         TabIndex        =   10
         Top             =   240
         Width           =   975
      End
   End
   Begin CommandButton Exitbutton
      Caption         =   "&Close"
      Height          =   435
      Left            =   8400
      TabIndex        =   8
      Top             =   600
      Width           =   915
   End
   Begin CommandButton Rerunbutton
      Caption         =   "&Run"
      Height          =   435
      Left            =   8400
      TabIndex        =   7
      Top             =   120
      Width           =   915
   End
   Begin CommonDialog Dialogcontrol
      Height          =   30
      Left            =   8760
      Top             =   2160
      Width           =   30
   End
   Begin TextBox Toptitle
      BackColor       =   &H00C0C0C0&
      Height          =   288
      Left            =   120
      TabIndex        =   6
      Top             =   4620
      Width           =   1872
   End
   Begin TextBox Bottomtitle
      BackColor       =   &H00C0C0C0&
      Height          =   288
      Left            =   120
      TabIndex        =   5
      Top             =   5220
      Width           =   1872
   End
   Begin TextBox Lefttitle
      BackColor       =   &H00C0C0C0&
      Height          =   288
      Left            =   120
      TabIndex        =   4
      Top             =   5820
      Width           =   1932
   End
   Begin GRAPH Graphcontrol
      AsciiColor      =   &H00000000&   ' [inferred VBX prop name]
      AsciiData       =   0   ' [inferred VBX prop name]
      AsciiExtra      =   0   ' [inferred VBX prop name]
      AsciiFFamily    =   0   ' [inferred VBX prop name]
      AsciiFSize      =   0   ' [inferred VBX prop name]
      AsciiFStyle     =   0   ' [inferred VBX prop name]
      AsciiLabel      =   0   ' [inferred VBX prop name]
      AsciiLegend     =   0   ' [inferred VBX prop name]
      AsciiPattern    =   0   ' [inferred VBX prop name]
      AsciiSymbol     =   0   ' [inferred VBX prop name]
      AsciiXPos       =   0   ' [inferred VBX prop name]
      ColorData       =   0   ' [inferred VBX prop name]
      Enabled         =   0   'False   ' [inferred VBX prop name]
      ExtraData       =   0   ' [inferred VBX prop name]
      FontFamily      =   1   ' [inferred VBX prop name]
      FontStyle       =   0   ' [inferred VBX prop name]
      Foreground      =   0   ' [inferred VBX prop name]
      GraphData       =   1   ' [inferred VBX prop name]
      GraphType       =   4   ' [inferred VBX prop name]
      Height          =   6015
      LabelText       =   0   ' [inferred VBX prop name]
      Left            =   2160
      LegendText      =   0   ' [inferred VBX prop name]
      PatternData     =   0   ' [inferred VBX prop name]
      SymbolData      =   0   ' [inferred VBX prop name]
      TabIndex        =   0   ' [inferred VBX prop name]
      Top             =   84
      Visible         =   0   'False   ' [inferred VBX prop name]
      Width           =   6195
      XPosData        =   1   ' [inferred VBX prop name]
   End
   Begin Label Lefttitlelabel
      BackStyle       =   0
      Caption         =   "Left Title"
      Height          =   255
      Left            =   120
      TabIndex        =   1
      Top             =   5580
      Width           =   915
   End
   Begin Label Label4
      BackStyle       =   0
      Caption         =   "Bottom Title"
      Height          =   255
      Left            =   120
      TabIndex        =   2
      Top             =   4980
      Width           =   1335
   End
   Begin Label Label3
      BackStyle       =   0
      Caption         =   "Top Title"
      Height          =   255
      Left            =   120
      TabIndex        =   3
      Top             =   4380
      Width           =   915
   End
   Begin Menu mnuFile
      Caption         =   "&File"
      Begin Menu mnuSave
         Caption         =   "&Save As"
         Shortcut        =   ^S   ' [Ctrl+S]
      End
      Begin Menu printmenu
         Caption         =   "&Print B&W"
         Shortcut        =   ^P   ' [Ctrl+P]
      End
      Begin Menu printcolormenu
         Caption         =   "Print in &Color"
      End
      Begin Menu dash11
         Caption         =   "-"
      End
      Begin Menu mnuExit
         Caption         =   "E&xit"
      End
   End
   Begin Menu mnuEdit
      Caption         =   "&Edit"
      Begin Menu mnuCopy
         Caption         =   "&Copy to Clipboard"
         Shortcut        =   ^C   ' [Ctrl+C]
      End
   End
   Begin Menu helpmenu
      Caption         =   "&Help"
      Begin Menu helpsubmenu
         Caption         =   "Online &Help"
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Graphform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Graphform] [event-tail] ff23 000000000000000000000000a1180000000000006918000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Graphform] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Frame4] [event-tail] ff0  (raw, not a design property)
' [Sectionslist] [event-tail] ff11 0000091b000000000000000000000000000000000000 (raw, not a design property)
' [Explodepie] [event-tail] ff0  (raw, not a design property)
' [Gridlinebox] [event-tail] ff11 11190000000000000000000000000000000000000000 (raw, not a design property)
' [Gridlinebox] [event-tail] ff11 11190000000000000000000000000000000000000000 (raw, not a design property)
' [Barframe] [event-tail] ff0  (raw, not a design property)
' [Stylebox] [event-tail] ff12 411b00000000000000000000000000000000000000000000 (raw, not a design property)
' [Stylebox] [event-tail] ff12 411b00000000000000000000000000000000000000000000 (raw, not a design property)
' [Stylebox] [event-tail] ff12 411b00000000000000000000000000000000000000000000 (raw, not a design property)
' [Stylebox] [event-tail] ff12 411b00000000000000000000000000000000000000000000 (raw, not a design property)
' [Stylebox] [event-tail] ff12 411b00000000000000000000000000000000000000000000 (raw, not a design property)
' [Stylebox] [event-tail] ff12 411b00000000000000000000000000000000000000000000 (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Graphtype] [event-tail] ff12 d91800000000000000000000000000000000000000000000 (raw, not a design property)
' [Graphtype] [event-tail] ff12 d91800000000000000000000000000000000000000000000 (raw, not a design property)
' [Graphtype] [event-tail] ff12 d91800000000000000000000000000000000000000000000 (raw, not a design property)
' [Graphtype] [event-tail] ff12 d91800000000000000000000000000000000000000000000 (raw, not a design property)
' [Graphtype] [event-tail] ff12 d91800000000000000000000000000000000000000000000 (raw, not a design property)
' [Graphtype] [event-tail] ff12 d91800000000000000000000000000000000000000000000 (raw, not a design property)
' [Exitbutton] [event-tail] ff11 31180000000000000000000000000000000000000000 (raw, not a design property)
' [Rerunbutton] [event-tail] ff11 d11a0000000000000000000000000000000000000000 (raw, not a design property)
' [Dialogcontrol] [VBX class CommonDialog: requires the original .VBX; class name inferred from stream]
' [Dialogcontrol] [event-tail] ff0  (raw, not a design property)
' [Toptitle] [event-tail] ff17 0000000000000000000000000000000000000000791b000000000000000000000000 (raw, not a design property)
' [Bottomtitle] [event-tail] ff17 00000000000000000000000000000000000000008917000000000000000000000000 (raw, not a design property)
' [Lefttitle] [event-tail] ff17 00000000000000000000000000000000000000008119000000000000000000000000 (raw, not a design property)
' [Graphcontrol] [VBX class GRAPH: requires the original .VBX; class name inferred from stream]
' [Graphcontrol] [event-tail] ff0  (raw, not a design property)
' [Graphcontrol] [unresolved] prop_VARIANT = {'80': 'u16'} (raw)
' [Graphcontrol] [unresolved] prop_81 (FontSize) = [200, 150, 100, 100] (raw value preserved)
' [Lefttitlelabel] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [mnuFile] [event-tail] ff0  (raw, not a design property)
' [mnuFile] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuSave] [event-tail] ff1 291a (raw, not a design property)
' [mnuSave] [structural] prop_8 = 19 (Shortcut code, encoded as Shortcut line below)
' [printmenu] [event-tail] ff1 991a (raw, not a design property)
' [printmenu] [structural] prop_8 = 16 (Shortcut code, encoded as Shortcut line below)
' [printcolormenu] [event-tail] ff1 611a (raw, not a design property)
' [dash11] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuExit] [event-tail] ff1 f119 (raw, not a design property)
' [mnuEdit] [event-tail] ff0  (raw, not a design property)
' [mnuEdit] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuCopy] [event-tail] ff1 b919 (raw, not a design property)
' [mnuCopy] [structural] prop_8 = 3 (Shortcut code, encoded as Shortcut line below)
' [helpmenu] [event-tail] ff0  (raw, not a design property)
' [helpmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [helpsubmenu] [event-tail] ff1 4919 (raw, not a design property)

Sub Bottomtitle_LostFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call Graphform_Proc14()  ' @0x2
End Sub

Function Graphform_Proc1(ByVal arg1 As Integer) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x626  ' @0x12
    array_free_desc(var_seg10_0022)  ' @0x18
    var_seg10_0022(current_flag, (global_002a.ctl_7.prop_18 - 1))  ' @0x22
    If ((global_002a.ctl_7.prop_24 = (global_002a.ctl_7.prop_17 - 1))) Then  ' @0x42
        global_002a.ctl_7.prop_24 = (global_002a.ctl_7.prop_24 - 1)  ' @0x68
    End If
    var_seg10_002e.prop_2a = 1  ' @0x8c
    var_seg10_002e.prop_2a = 4  ' @0x9a
    var_seg10_002e.prop_2a = 5  ' @0xa8
    var_seg10_002e.prop_1e = global_0034.ctl_12.prop_0b  ' @0xb6
    var_seg10_002e.prop_1f = global_0034.ctl_13.prop_0b  ' @0xcc
    local_0036 = Timer()  ' @0xe2
    If ((var_seg10_002e.prop_1a > 2)) Then  ' @0xec
        var_seg10_002e.prop_20 = global_0034.ctl_14.prop_0b  ' @0x100
    Else
        var_seg10_002e.prop_20 = ""  ' @0x11c
    End If
    local_003a = 1  ' @0x136
    local_003e = ((global_002a.ctl_7.prop_24 - global_002a.ctl_7.prop_23) + 1)  ' @0x140
    If ((var_seg10_002e.prop_1a < 3)) Then  ' @0x166
        var_seg10_0044.method_12()  ' @0x17a；method_12 推定 Clear（Tier B 名稱）
        var_seg10_0044.method_2("(none)")  ' @0x198；method_2 推定 AddItem（Tier B 名稱）
    End If
    var_seg10_002e.prop_10 = local_003e  ' @0x1ce
    var_seg10_002e.prop_25 = 1  ' @0x1dc
    global_002a.ctl_7.prop_1c = global_002a.ctl_7.prop_25  ' @0x1ea
    For var_seg10_0048 = global_002a.ctl_7.prop_23 To global_002a.ctl_7.prop_24  ' @0x204
        global_002a.ctl_7.prop_1b = local_0048  ' @0x228
        If ((var_seg10_002e.prop_1a > 2)) = False Then GoTo @0x264  ' 保留標籤：target_mid_stmt；@0x23a
        var_seg10_002e.prop_16 = global_002a.ctl_7  ' @0x24e
        GoTo Label_02ba  ' 保留標籤：branch_semantics_unverified；@0x260
        If ((var_seg10_002e.prop_1a < 3)) = False Then GoTo Label_02ba  ' 保留標籤：unreachable_part
        var_seg10_002e.prop_17 = global_002a.ctl_7  ' @0x278
        var_seg10_0044.method_2(global_002a.ctl_7)  ' @0x28a；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg10_0048  ' @0x2ba
    For var_seg10_0048 = (global_002a.ctl_7.prop_25 + 1) To global_002a.ctl_7.prop_26  ' @0x2c6
        If ((global_004e.prop_10(local_0048).prop_03 < 8)) Then  ' @0x2f0
            local_003a = (local_003a + 1)  ' @0x30e
            var_seg10_002e.prop_0f = local_003a  ' @0x31e
            global_002a.ctl_7.prop_1c = local_0048  ' @0x32c
            global_002a.prop_07 = (0)  ' @0x33e
            var_seg10_0022(local_0048) = global_002a.prop_07  ' @0x350
            For var_seg10_0050 = global_002a.ctl_7.prop_23 To global_002a.ctl_7.prop_24  ' @0x366
                global_002a.ctl_7.prop_1b = local_0050  ' @0x38a
                If ((global_002a.ctl_7 <> "")) Then  ' @0x39c
                    var_seg10_002e.prop_13 = global_002a.ctl_7  ' @0x3b8
                Else
                    var_seg10_002e.prop_13 = (0)  ' @0x3d0
                End If
            Next var_seg10_0050  ' @0x3e2
        End If
    Next var_seg10_0048  ' @0x3f2
    var_seg10_002e.prop_0f = (local_003a - 1)  ' @0x3fe
    If ((var_seg10_002e.prop_1a > 2)) Then  ' @0x412
        If ((var_seg10_002e.prop_0f > 1)) Then  ' @0x426
            For var_seg10_0048 = 1 To (global_002a.ctl_7.prop_18 - 1)  ' @0x43a
                If ((var_seg10_0022(local_0048) <> "")) Then  ' @0x45c
                    local_0054 = (local_0054 + 1)  ' @0x47c
                    var_seg10_002e.prop_11 = local_0054  ' @0x48c
                    var_seg10_002e.prop_17 = var_seg10_0022(local_0048)  ' @0x49a
                End If
            Next var_seg10_0048  ' @0x4b4
            var_seg10_005a(2).prop_09 = -1  ' @0x4c0
            var_seg10_005a(3).prop_09 = -1  ' @0x4d4
            var_seg10_005a(4).prop_09 = -1  ' @0x4e8
            var_seg10_005a(6).prop_09 = -1  ' @0x4fc
            local_0036 = Timer()  ' @0x510
        Else
            global_002a.ctl_7.prop_1c = (global_002a.ctl_7.prop_25 + 1)  ' @0x520
            global_002a.ctl_7.prop_1b = (0)  ' @0x540
            If ((global_0034.ctl_14.prop_0b = "")) Then  ' @0x552
                global_0034.ctl_14.prop_0b = global_002a.prop_07  ' @0x572
                var_seg10_002e.prop_20 = global_0034.ctl_14.prop_0b  ' @0x588
            End If
            var_seg10_005a(2).prop_09 = (0)  ' @0x5a2
            var_seg10_005a(3).prop_09 = (0)  ' @0x5b6
            var_seg10_005a(4).prop_09 = (0)  ' @0x5ca
            var_seg10_005a(6).prop_09 = (0)  ' @0x5de
            local_0036 = Timer()  ' @0x5f2
        End If
    End If
    var_seg10_002e.prop_22 = local_0020  ' @0x604
    var_seg10_002e.prop_07 = -1  ' @0x614
    Err = 0  ' @0x622
    If ((Err <> 0)) Then  ' @0x62e
        MsgBox Error$(Err), 0, -1  ' @0x63a
        local_001c = "error"  ' @0x64a
        global_0034.method_vt30()  ' @0x660；vtable offset 0x30 method，名稱未定
    End If
End Function

Sub Exitbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg10_002e.prop_07 = (0)  ' @0x67a
    global_0034.method_vt30()  ' @0x688；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_005e = ""  ' @0x698
    global_0064.prop_05 = "Arial"  ' @0x6aa
    global_0064.prop_06 = 12  ' @0x6c4
    global_002a.ctl_7.prop_1b = (0)  ' @0x6d4
    global_002a.ctl_7.prop_1c = global_002a.ctl_7.prop_25  ' @0x6e6
    local_0066 = global_002a.ctl_7  ' @0x700
    var_seg10_006c = local_0066  ' @0x70e
    local_0072 = var_seg10_0070  ' @0x718
    var_seg10_0078 = var_seg10_0070  ' @0x722
    local_007c = Graphform_Proc1(2)  ' @0x72c；間接呼叫 id2 模板命中 desc=0x17f8
    If ((local_007c = "")) Then  ' @0x73c
        var_seg10_002e.prop_07 = -1  ' @0x754
    End If
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg10_0086 = (global_0082.prop_02 - 120)  ' @0x76e
    var_seg10_008c = (global_0082.prop_03 - 660)  ' @0x784
    var_seg10_0092 = (0)  ' @0x79a
    var_seg10_0098 = ((global_0082.prop_02 - var_seg10_0086) / 2)  ' @0x7a4
End Sub

Sub Graphtype_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（OptionButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg10_002e.prop_1a = local_009c  ' @0x7c8
    var_seg10_00a0.prop_09 = -1  ' @0x7d8
    var_seg10_00a6.prop_0a = -1  ' @0x7e6
    If (((local_009c = 1) Or (local_009c = 2))) = False Then GoTo @0x8f6  ' 保留標籤：target_mid_stmt；@0x7f4
    var_seg10_00ac.prop_09 = -1  ' @0x80c
    var_seg10_0044.prop_08 = -1  ' @0x81a
    var_seg10_00b2((0)).prop_09 = (0)  ' @0x828
    var_seg10_00b2(1).prop_09 = (0)  ' @0x83c
    var_seg10_00b8.prop_09 = (0)  ' @0x850
    var_seg10_005a((0)).prop_09 = (0)  ' @0x85e
    var_seg10_005a(1).prop_09 = (0)  ' @0x872
    var_seg10_005a(2).prop_09 = (0)  ' @0x886
    var_seg10_005a(3).prop_09 = (0)  ' @0x89a
    var_seg10_005a(4).prop_09 = (0)  ' @0x8ae
    var_seg10_005a(6).prop_09 = (0)  ' @0x8c2
    var_seg10_00a0.prop_09 = (0)  ' @0x8d6
    var_seg10_00a6.prop_0a = (0)  ' @0x8e4
    GoTo Label_0aac  ' 保留標籤：branch_semantics_unverified；@0x8f2
    If (((local_009c = 3) Or (local_009c = 4))) = False Then GoTo Label_09de  ' 保留標籤：unreachable_part
    var_seg10_00b8.prop_09 = -1  ' @0x90e
    var_seg10_005a((0)).prop_09 = -1  ' @0x91c
    var_seg10_005a(1).prop_09 = -1  ' @0x930
    var_seg10_005a(2).prop_09 = -1  ' @0x944
    var_seg10_005a(3).prop_09 = -1  ' @0x958
    var_seg10_005a(4).prop_09 = -1  ' @0x96c
    var_seg10_005a(6).prop_09 = -1  ' @0x980
    var_seg10_00ac.prop_09 = (0)  ' @0x994
    var_seg10_0044.prop_08 = (0)  ' @0x9a2
    var_seg10_00b2((0)).prop_09 = -1  ' @0x9b0
    var_seg10_00b2(1).prop_09 = -1  ' @0x9c4
    GoTo Label_0aac  ' 保留標籤：user_goto_or_exit_unknown；@0x9d8
    Label_09de:  ' 保留標籤（結構化證據不足）
    var_seg10_00b8.prop_09 = (0)  ' @0x9de
    var_seg10_00ac.prop_09 = (0)  ' @0x9ec
    var_seg10_0044.prop_08 = (0)  ' @0x9fa
    var_seg10_005a((0)).prop_09 = (0)  ' @0xa08
    var_seg10_005a(1).prop_09 = (0)  ' @0xa1c
    var_seg10_005a(2).prop_09 = (0)  ' @0xa30
    var_seg10_005a(3).prop_09 = (0)  ' @0xa44
    var_seg10_005a(4).prop_09 = (0)  ' @0xa58
    var_seg10_005a(6).prop_09 = (0)  ' @0xa6c
    var_seg10_00b2((0)).prop_09 = -1  ' @0xa80
    var_seg10_00b2(1).prop_09 = -1  ' @0xa94
    Label_0aac:  ' 保留標籤（結構化證據不足）
    Call Graphform_Proc14()  ' @0xaac
End Sub

Sub Gridlinebox_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CheckBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (((var_seg10_00b2((0)) = 1) And (var_seg10_00b2(1) = 1))) = False Then GoTo @0xaf6  ' 保留標籤：target_mid_stmt；@0xabc
    var_seg10_002e.prop_29 = 3  ' @0xae4
    GoTo Label_0b6c  ' 保留標籤：branch_semantics_unverified；@0xaf2
    If (((var_seg10_00b2((0)) = (0)) And (var_seg10_00b2(1) = (0)))) = False Then GoTo @0xb30  ' 保留標籤：unreachable_part
    var_seg10_002e.prop_29 = (0)  ' @0xb1e
    GoTo Label_0b6c  ' 保留標籤：branch_semantics_unverified；@0xb2c
    If ((var_seg10_00b2((0)) = 1)) = False Then GoTo Label_0b5a  ' 保留標籤：unreachable_part
    var_seg10_002e.prop_29 = 1  ' @0xb46
    GoTo Label_0b6c  ' 保留標籤：user_goto_or_exit_unknown；@0xb54
    Label_0b5a:  ' 保留標籤（結構化證據不足）
    var_seg10_002e.prop_29 = 2  ' @0xb5a
    Label_0b6c:  ' 保留標籤（結構化證據不足）
    Call Graphform_Proc14()  ' @0xb6c
End Sub

Sub helpsubmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{F1}", 0  ' @0xb7c
End Sub

Sub Lefttitle_LostFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call Graphform_Proc14()  ' @0xb98
End Sub

Sub mnuCopy_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_00be = Graphform_Proc1(4)  ' @0xba8；間接呼叫 id2 模板命中 desc=0x17f8
End Sub

Sub mnuExit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg10_002e.prop_07 = (0)  ' @0xbc0
    global_0034.method_vt30()  ' @0xbce；vtable offset 0x30 method，名稱未定
End Sub

Sub mnuSave_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xcbe  ' @0xbde
    var_seg10_00c4.prop_1a = -1  ' @0xbe4
    var_seg10_00c4.prop_06 = "MetaFiles (*>WMF)|*.WMF"  ' @0xbf2
    var_seg10_00c4.prop_07 = 2  ' @0xc1e
    If ((UCase$(Right$(var_seg10_00c4.prop_03, 3)) <> "WMF")) Then  ' @0xc2c
        MsgBox "File must have WMF extension.", 0, -1  ' @0xc5e
        var_seg10_00c4.prop_07 = 2  ' @0xc8c
    End If
    var_seg10_002e.prop_2f = var_seg10_00c4.prop_03  ' @0xc9e
    local_00c8 = Graphform_Proc1(6)  ' @0xcb0；間接呼叫 id2 模板命中 desc=0x17f8
End Sub

Sub printcolormenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg10_002e.prop_1e = var_seg10_0078.prop_0b  ' @0xcd4
    var_seg10_002e.prop_1f = var_seg10_006c.prop_0b  ' @0xce6
    var_seg10_002e.prop_20 = var_seg10_00a0.prop_0b  ' @0xcf8
    var_seg10_002e.prop_2d = 1  ' @0xd0a
    local_00cc = Graphform_Proc1(5)  ' @0xd18；間接呼叫 id2 模板命中 desc=0x17f8
End Sub

Sub printmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg10_002e.prop_1e = var_seg10_0078.prop_0b  ' @0xd30
    var_seg10_002e.prop_1f = var_seg10_006c.prop_0b  ' @0xd42
    var_seg10_002e.prop_20 = var_seg10_00a0.prop_0b  ' @0xd54
    var_seg10_002e.prop_2d = (0)  ' @0xd66
    local_00d0 = Graphform_Proc1(5)  ' @0xd74；間接呼叫 id2 模板命中 desc=0x17f8
End Sub

Sub Graphform_Proc14()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg10_002e.prop_1e = var_seg10_0078.prop_0b  ' @0xd8c
    var_seg10_002e.prop_1f = var_seg10_006c.prop_0b  ' @0xd9e
    var_seg10_002e.prop_20 = var_seg10_00a0.prop_0b  ' @0xdb0
    local_00d4 = Graphform_Proc1(2)  ' @0xdc2；間接呼叫 id2 模板命中 desc=0x17f8
End Sub

Sub Rerunbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call Graphform_Proc14()  ' @0xdda
End Sub

Sub Sectionslist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ComboBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xe46  ' @0xdea
    If ((var_seg10_0044.prop_14 = (0))) Then  ' @0xdf0
        global_0034.ctl_15.prop_2a = 3  ' @0xe04
    Else
        var_seg10_002e.prop_12 = var_seg10_0044.prop_14  ' @0xe1c
        var_seg10_002e.prop_19 = 1  ' @0xe2e
    End If
    Call Graphform_Proc14()  ' @0xe40
    If ((Err <> 0)) Then  ' @0xe4e
        MsgBox Error$(Err), 0, -1  ' @0xe5a
    End If
End Sub

Sub Stylebox_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（OptionButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg10_002e.prop_1c = local_00d8  ' @0xe7c
    Call Graphform_Proc14()  ' @0xe8c
End Sub

Sub Toptitle_LostFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call Graphform_Proc14()  ' @0xe9c
End Sub

