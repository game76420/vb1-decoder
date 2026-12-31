VERSION 2.00
Begin Form SQLForm
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   1
   Caption         =   "SQL Query"
   ClientHeight    =   6555
   ClientLeft      =   1620
   ClientTop       =   2745
   ClientWidth     =   9600
   ClipControls    =   0   'False
   Height          =   6555
   HelpContextID   =   301
   Icon            =   SQLForm.FRX:0000
   KeyPreview      =   -1   'True
   Left            =   1620
   LinkTopic       =   "Form2"
   MDIChild        =   -1   'True
   ScaleMode       =   1
   Tag             =   "SQL"
   Top             =   2745
   Width           =   9600
   Begin TextBox Filterbox
      BackColor       =   &H00FFFFFF&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   375
      Left            =   5940
      MultiLine       =   -1   'True
      TabIndex        =   3
      Tag             =   "editfield"
      Top             =   3300
      Visible         =   0   'False
      Width           =   2475
   End
   Begin ListBox Thelist
      BackColor       =   &H00FFFFFF&
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   2175
      Left            =   4020
      TabIndex        =   2
      Top             =   3300
      Visible         =   0   'False
      Width           =   1635
   End
   Begin ListBox Sortlist
      Height          =   2175
      Left            =   4020
      TabIndex        =   6
      Top             =   -120
      Visible         =   0   'False
      Width           =   1875
   End
   Begin TextBox Addl_Sel_Box
      BackColor       =   &H00FFFFFF&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   360
      Left            =   600
      MultiLine       =   -1   'True
      TabIndex        =   5
      Tag             =   "editfield"
      Top             =   3330
      Visible         =   0   'False
      Width           =   3315
   End
   Begin TextBox SQLText
      BackColor       =   &H00FFFFFF&
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   1635
      Left            =   120
      MultiLine       =   -1   'True
      ScrollBars      =   3
      TabIndex        =   0
      Tag             =   "editfield"
      Top             =   3900
      Visible         =   0   'False
      Width           =   5595
   End
   Begin Grid Reportgrid
      BackColor       =   &H00FFFFFF&   ' [inferred VBX prop name]
      Cols            =   1   ' [inferred VBX prop name]
      FixedCols       =   0   ' [inferred VBX prop name]
      Height          =   3195
      Left            =   0
      TabIndex        =   4   ' [inferred VBX prop name]
      Top             =   3870
      Visible         =   0   'False   ' [inferred VBX prop name]
      Width           =   9255
   End
   Begin Grid Thegrid
      BackColor       =   &H00FFFFFF&   ' [inferred VBX prop name]
      Cols            =   9   ' [inferred VBX prop name]
      FixedCols       =   0   ' [inferred VBX prop name]
      Height          =   2175
      Left            =   0
      TabIndex        =   1   ' [inferred VBX prop name]
      Top             =   420
      Width           =   9291
   End
   Begin CommonDialog Dialogcontrol
      Height          =   30
      Left            =   4020
      Top             =   900
      Width           =   30
   End
   Begin Image Image11
      Height          =   330
      Left            =   2040
      Picture         =   SQLForm.FRX:0302
      Top             =   510
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image10
      Height          =   330
      Left            =   1620
      Picture         =   SQLForm.FRX:0484
      Top             =   510
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Imagebutton
      Height          =   330
      Left            =   900
      Picture         =   SQLForm.FRX:0606
      Top             =   15
      Width           =   360
   End
   Begin Image Image8
      Height          =   330
      Left            =   5700
      Picture         =   SQLForm.FRX:0788
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image7
      Height          =   330
      Left            =   5220
      Picture         =   SQLForm.FRX:090A
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image6
      Height          =   330
      Left            =   4740
      Picture         =   SQLForm.FRX:0A8C
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image5
      Height          =   330
      Left            =   4260
      Picture         =   SQLForm.FRX:0C0E
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image4
      Height          =   330
      Left            =   3780
      Picture         =   SQLForm.FRX:0D90
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image3
      Height          =   330
      Left            =   3300
      Picture         =   SQLForm.FRX:0F12
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image2
      Height          =   330
      Left            =   2820
      Picture         =   SQLForm.FRX:1094
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image1
      Height          =   330
      Left            =   2340
      Picture         =   SQLForm.FRX:1216
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Checkmarkbutton
      Height          =   330
      Index           =   1
      Left            =   360
      Picture         =   SQLForm.FRX:1398
      Top             =   15
      Width           =   360
   End
   Begin Image Checkmarkbutton
      Height          =   330
      Index           =   0
      Left            =   0
      Picture         =   SQLForm.FRX:151A
      Top             =   15
      Width           =   360
   End
   Begin Image Clearbutton
      Height          =   330
      Left            =   1260
      Picture         =   SQLForm.FRX:169C
      Top             =   15
      Width           =   360
   End
   Begin Image Reportbutton
      Height          =   330
      Left            =   1620
      Picture         =   SQLForm.FRX:181E
      Top             =   15
      Width           =   360
   End
   Begin Image Plusimage
      Height          =   180
      Left            =   2460
      Picture         =   SQLForm.FRX:19A0
      Top             =   3540
      Visible         =   0   'False
      Width           =   180
   End
   Begin Label SQLLabel
      BackStyle       =   0
      Caption         =   "SQL Report"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   0
      TabIndex        =   8
      Top             =   3630
      Visible         =   0   'False
      Width           =   2055
   End
   Begin Label Actionbox
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   2040
      TabIndex        =   7
      Top             =   60
      Width           =   2055
   End
   Begin Image Checkmark
      Height          =   240
      Left            =   2880
      Picture         =   SQLForm.FRX:1A7A
      Top             =   3540
      Visible         =   0   'False
      Width           =   240
   End
   Begin Menu Filemenu
      Caption         =   "&File"
      Begin Menu Fileopen
         Caption         =   "SQL File &Open"
      End
      Begin Menu filesave
         Caption         =   "SQL File &Save"
      End
      Begin Menu dash7
         Caption         =   "-"
      End
      Begin Menu printreportmenu
         Caption         =   "&Print Standard Report"
         Enabled         =   0   'False
      End
      Begin Menu printverticalmenu
         Caption         =   "Print &Vertical Report"
         Enabled         =   0   'False
      End
      Begin Menu dash8
         Caption         =   "-"
      End
      Begin Menu exportmenu
         Caption         =   "Export Data to &File"
      End
      Begin Menu exportclip
         Caption         =   "Export to &Clipboard"
      End
      Begin Menu dash9
         Caption         =   "-"
      End
      Begin Menu deletemenu
         Caption         =   "Purge"
      End
      Begin Menu dash10
         Caption         =   "-"
      End
      Begin Menu Fileexit
         Caption         =   "E&xit"
      End
   End
   Begin Menu Editmenu
      Caption         =   "&Edit"
      Begin Menu Editundo
         Caption         =   "&Undo Data"
      End
      Begin Menu clearmenu
         Caption         =   "C&lear Screen"
      End
      Begin Menu dash1
         Caption         =   "-"
      End
      Begin Menu Editcut
         Caption         =   "Cu&t"
         Shortcut        =   ^X   ' [Ctrl+X]
      End
      Begin Menu Editcopy
         Caption         =   "&Copy"
         Shortcut        =   ^C   ' [Ctrl+C]
      End
      Begin Menu Editpaste
         Caption         =   "&Paste"
         Shortcut        =   ^V   ' [Ctrl+V]
      End
      Begin Menu dash12
         Caption         =   "-"
      End
      Begin Menu edittag
         Caption         =   "&Tag Record"
      End
   End
   Begin Menu menumenu
      Caption         =   "&Menu"
      Begin Menu mastermenu
         Caption         =   "&Database Selection"
         Shortcut        =   {F9}   ' [F9]
      End
      Begin Menu mnuEdit
         Caption         =   "Data &Edit and Indexing"
         Shortcut        =   {F12}   ' [F12]
      End
      Begin Menu mnuImaging
         Caption         =   "&Imaging"
         Shortcut        =   ^{F1}   ' [Ctrl+F1]
      End
   End
   Begin Menu SQLmenu
      Caption         =   "&Report"
      Begin Menu mnuRunReport
         Caption         =   "&Run Report"
         Shortcut        =   {F8}   ' [F8]
      End
      Begin Menu viewsql
         Caption         =   "&View SQL Statement"
      End
      Begin Menu hideSQL
         Caption         =   "&Hide SQL Statement"
      End
      Begin Menu dash5
         Caption         =   "-"
      End
      Begin Menu runSQL
         Caption         =   "&Execute SQL Statment"
      End
      Begin Menu dash30
         Caption         =   "-"
      End
      Begin Menu mnuRefine
         Caption         =   "Re&fine Query"
         Begin Menu filtermenu
            Caption         =   "&Filter"
         End
         Begin Menu sortmenu
            Caption         =   "&Sort"
         End
      End
      Begin Menu dash31
         Caption         =   "-"
      End
      Begin Menu mnuSequence
         Caption         =   "&Sequence of Columns"
         Shortcut        =   ^S   ' [Ctrl+S]
      End
      Begin Menu mnuSummary
         Caption         =   "Summary of Record"
         Shortcut        =   ^Y   ' [Ctrl+Y]
      End
   End
   Begin Menu mnuWindows
      Caption         =   "&Windows"
      WindowList      =   -1   'True
   End
   Begin Menu mnuAbout
      Caption         =   "&About"
      Begin Menu mnuRegistration
         Caption         =   "&Registration, Copyright, License"
      End
   End
   Begin Menu helpmenu
      Caption         =   "&Help"
      Begin Menu helpsubmenu
         Caption         =   "Online &Help"
      End
      Begin Menu mnuTechInfo
         Caption         =   "&TechInfo"
      End
      Begin Menu mnuSupport
         Caption         =   "Technical &Support"
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [SQLForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [SQLForm] [event-tail] ff23 00000000000000000000000059140000c9140000d112000000000000000021140000000000000000911400000000 (raw, not a design property)
' [SQLForm] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Filterbox] [event-tail] ff17 41130000000000007913b11300000000000000000000000000000000000000000000 (raw, not a design property)
' [Thelist] [event-tail] ff12 c11d00000000000000000000000000000000000000000000 (raw, not a design property)
' [Sortlist] [event-tail] ff12 c91b00000000000000000000000000000000000000000000 (raw, not a design property)
' [Addl_Sel_Box] [event-tail] ff17 090c000000000000410c790c00000000000000000000000000000000000000000000 (raw, not a design property)
' [SQLText] [event-tail] ff17 0000000000000000000000000000000000000000000000000000000000000000a91c (raw, not a design property)
' [Reportgrid] [VBX class Grid: requires the original .VBX; class name inferred from stream]
' [Reportgrid] [event-tail] ff14 791ab11a00000000000000000000e91a000000000000211b00000000 (raw, not a design property)
' [Thegrid] [VBX class Grid: requires the original .VBX; class name inferred from stream]
' [Thegrid] [event-tail] ff14 e11c0000000000000000191d00000000511d891d0000000000000000 (raw, not a design property)
' [Dialogcontrol] [VBX class CommonDialog: requires the original .VBX; class name inferred from stream]
' [Dialogcontrol] [event-tail] ff0  (raw, not a design property)
' [Image11] [event-tail] ff0  (raw, not a design property)
' [Image10] [event-tail] ff0  (raw, not a design property)
' [Imagebutton] [event-tail] ff7 a915000000000000e11519160000 (raw, not a design property)
' [Image8] [event-tail] ff0  (raw, not a design property)
' [Image7] [event-tail] ff0  (raw, not a design property)
' [Image6] [event-tail] ff0  (raw, not a design property)
' [Image5] [event-tail] ff0  (raw, not a design property)
' [Image4] [event-tail] ff0  (raw, not a design property)
' [Image3] [event-tail] ff0  (raw, not a design property)
' [Image2] [event-tail] ff0  (raw, not a design property)
' [Image1] [event-tail] ff0  (raw, not a design property)
' [Checkmarkbutton] [event-tail] ff7 210d000000000000590d910d0000 (raw, not a design property)
' [Checkmarkbutton] [event-tail] ff7 210d000000000000590d910d0000 (raw, not a design property)
' [Clearbutton] [event-tail] ff7 c90d000000000000390e710e0000 (raw, not a design property)
' [Reportbutton] [event-tail] ff7 a117000000000000091a411a0000 (raw, not a design property)
' [Plusimage] [event-tail] ff0  (raw, not a design property)
' [SQLLabel] [event-tail] ff0  (raw, not a design property)
' [Actionbox] [event-tail] ff0  (raw, not a design property)
' [Checkmark] [event-tail] ff0  (raw, not a design property)
' [Filemenu] [event-tail] ff1 6112 (raw, not a design property)
' [Filemenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [Fileopen] [event-tail] ff1 9912 (raw, not a design property)
' [filesave] [event-tail] ff1 0913 (raw, not a design property)
' [dash7] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [printreportmenu] [event-tail] ff1 f118 (raw, not a design property)
' [printverticalmenu] [event-tail] ff1 9919 (raw, not a design property)
' [dash8] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [exportmenu] [event-tail] ff1 f111 (raw, not a design property)
' [exportclip] [event-tail] ff1 b911 (raw, not a design property)
' [dash9] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [deletemenu] [event-tail] ff1 c10f (raw, not a design property)
' [dash10] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [Fileexit] [event-tail] ff1 2912 (raw, not a design property)
' [Editmenu] [event-tail] ff1 d910 (raw, not a design property)
' [Editmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [Editundo] [event-tail] ff1 8111 (raw, not a design property)
' [clearmenu] [event-tail] ff1 a90e (raw, not a design property)
' [clearmenu] [structural] prop_8 = 78 (Shortcut code, encoded as Shortcut line below)
' [clearmenu] [unresolved] Shortcut code 78 (no FRM token)
' [dash1] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [Editcut] [event-tail] ff1 a110 (raw, not a design property)
' [Editcut] [structural] prop_8 = 24 (Shortcut code, encoded as Shortcut line below)
' [Editcopy] [event-tail] ff1 6910 (raw, not a design property)
' [Editcopy] [structural] prop_8 = 3 (Shortcut code, encoded as Shortcut line below)
' [Editpaste] [event-tail] ff1 1111 (raw, not a design property)
' [Editpaste] [structural] prop_8 = 22 (Shortcut code, encoded as Shortcut line below)
' [dash12] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [edittag] [event-tail] ff1 4911 (raw, not a design property)
' [menumenu] [event-tail] ff0  (raw, not a design property)
' [menumenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mastermenu] [event-tail] ff1 5116 (raw, not a design property)
' [mastermenu] [structural] prop_8 = 35 (Shortcut code, encoded as Shortcut line below)
' [mnuEdit] [event-tail] ff1 8916 (raw, not a design property)
' [mnuEdit] [structural] prop_8 = 37 (Shortcut code, encoded as Shortcut line below)
' [mnuImaging] [event-tail] ff1 c116 (raw, not a design property)
' [mnuImaging] [structural] prop_8 = 38 (Shortcut code, encoded as Shortcut line below)
' [SQLmenu] [event-tail] ff1 711c (raw, not a design property)
' [SQLmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuRunReport] [event-tail] ff1 6917 (raw, not a design property)
' [mnuRunReport] [structural] prop_8 = 34 (Shortcut code, encoded as Shortcut line below)
' [viewsql] [event-tail] ff1 f91d (raw, not a design property)
' [hideSQL] [event-tail] ff1 7115 (raw, not a design property)
' [dash5] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [runSQL] [event-tail] ff1 911b (raw, not a design property)
' [dash30] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuRefine] [event-tail] ff1 f916 (raw, not a design property)
' [mnuRefine] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [filtermenu] [event-tail] ff1 e913 (raw, not a design property)
' [sortmenu] [event-tail] ff1 011c (raw, not a design property)
' [dash31] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuSequence] [event-tail] ff1 d917 (raw, not a design property)
' [mnuSequence] [structural] prop_8 = 19 (Shortcut code, encoded as Shortcut line below)
' [mnuSummary] [event-tail] ff1 1118 (raw, not a design property)
' [mnuSummary] [structural] prop_8 = 25 (Shortcut code, encoded as Shortcut line below)
' [mnuWindows] [event-tail] ff0  (raw, not a design property)
' [mnuAbout] [event-tail] ff0  (raw, not a design property)
' [mnuAbout] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuRegistration] [event-tail] ff1 3117 (raw, not a design property)
' [helpmenu] [event-tail] ff0  (raw, not a design property)
' [helpmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [helpsubmenu] [event-tail] ff1 3915 (raw, not a design property)
' [mnuTechInfo] [event-tail] ff1 b918 (raw, not a design property)
' [mnuSupport] [event-tail] ff1 8118 (raw, not a design property)

Sub Addl_Sel_Box_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_0060 = var_seg7_005a  ' @0x2
    var_seg7_0060.prop_1c = (0)  ' @0xc
    If ((LTrim$(var_seg7_005a) <> "")) Then  ' @0x1a
        If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x3a
            var_seg7_0060.prop_27 = var_seg7_0066.prop_02  ' @0x4e
        End If
        If ((var_seg7_0060.prop_1b = (var_seg7_0060.prop_17 - 1))) Then  ' @0x64
            var_seg7_0060.method_2("")  ' @0x82；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0060.prop_1b = (var_seg7_0060.prop_17 - 1)  ' @0xae
            var_seg7_0060.prop_1c = 1  ' @0xc6
            var_seg7_0060.prop_27 = var_seg7_006c.prop_02  ' @0xd4
            var_seg7_0060.prop_1b = (var_seg7_0060.prop_17 - 2)  ' @0xe6
        End If
    Else
        var_seg7_0060.prop_27 = LoadPicture("")  ' @0x108
    End If
    var_seg7_0060.prop_1c = 1  ' @0x12c
End Sub

Sub Addl_Sel_Box_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (((var_seg7_005a.prop_19 = Len(var_seg7_005a)) And (local_0070 = 46))) Then  ' @0x142
        var_seg7_005a = ""  ' @0x16a
    End If
End Sub

Sub Addl_Sel_Box_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0074 = 13)) Then  ' @0x188
        local_0074 = 0  ' @0x198
    End If
End Sub

Function SQLForm_Proc3(ByVal arg1 As Integer) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x62e  ' @0x1ac
    local_007c = var_seg7_0060.prop_1b  ' @0x1b2
    local_0080 = var_seg7_0060.prop_1c  ' @0x1c0
    If ((local_007a < 0)) = False Then GoTo @0x400  ' 保留標籤：target_mid_stmt；@0x1ce
    var_seg7_0060.method_2("", (local_007c + local_007a))  ' @0x1dc；method_2 推定 AddItem（Tier B 名稱）
    For var_seg7_0084 = (0) To 8  ' @0x212
        var_seg7_0060.prop_1b = (local_007c + 1)  ' @0x226
        var_seg7_0060.prop_1c = local_0084  ' @0x23a
        If ((local_0084 = (0))) = False Then GoTo @0x27e  ' 保留標籤：target_mid_stmt；@0x248
        If ((var_seg7_0060.prop_27 <> (0))) Then  ' @0x258
            local_0088 = 1  ' @0x26c
        End If
        GoTo Label_02b4  ' 保留標籤：branch_semantics_unverified；@0x27a
        If ((local_0084 = 1)) = False Then GoTo Label_02b4  ' 保留標籤：unreachable_part
        If ((var_seg7_0060.prop_27 <> (0))) Then  ' @0x28e
            local_008c = 1  ' @0x2a2
        End If
        Label_02b4:  ' 保留標籤（結構化證據不足）
        local_0090 = var_seg7_0060  ' @0x2b4
        var_seg7_0060.prop_1b = (local_007c + local_007a)  ' @0x2be
        var_seg7_0060 = local_0090  ' @0x2d4
        If ((local_0084 = (0))) = False Then GoTo @0x318  ' 保留標籤：target_mid_stmt；@0x2de
        If ((local_0088 = 1)) Then  ' @0x2ee
            var_seg7_0060.prop_27 = var_seg7_0066.prop_02  ' @0x2fe
        End If
        GoTo Label_0352  ' 保留標籤：branch_semantics_unverified；@0x314
        If ((local_0084 = 1)) = False Then GoTo Label_0352  ' 保留標籤：unreachable_part
        If ((local_008c = 1)) Then  ' @0x328
            var_seg7_0060.prop_27 = var_seg7_006c.prop_02  ' @0x338
        End If
    Next var_seg7_0084  ' @0x352
    var_seg7_0060.method_3((local_007c + 1))  ' @0x35e；method_3 推定 RemoveItem（Tier B 名稱）
    var_seg7_0060.prop_1c = (0)  ' @0x388
    For var_seg7_0084 = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x396
        var_seg7_0060.prop_1b = local_0084  ' @0x3b4
        var_seg7_0060 = local_0084  ' @0x3c2
    Next var_seg7_0084  ' @0x3cc
    var_seg7_0060.prop_1b = (local_007c + local_007a)  ' @0x3d8
    var_seg7_0060.prop_1c = local_0080  ' @0x3ee
    GoTo @0x62e  ' 保留標籤：branch_semantics_unverified；@0x3fc
    If ((local_007a > 0)) = False Then GoTo @0x62e  ' 保留標籤：unreachable_part
    var_seg7_0060.method_2("", ((local_007c + local_007a) + 1))  ' @0x40e；method_2 推定 AddItem（Tier B 名稱）
    For var_seg7_0084 = (0) To 8  ' @0x44a
        var_seg7_0060.prop_1b = local_007c  ' @0x45e
        var_seg7_0060.prop_1c = local_0084  ' @0x46c
        If ((local_0084 = (0))) = False Then GoTo @0x4b0  ' 保留標籤：target_mid_stmt；@0x47a
        If ((var_seg7_0060.prop_27 <> (0))) Then  ' @0x48a
            local_0088 = 1  ' @0x49e
        End If
        GoTo Label_04e6  ' 保留標籤：branch_semantics_unverified；@0x4ac
        If ((local_0084 = 1)) = False Then GoTo Label_04e6  ' 保留標籤：unreachable_part
        If ((var_seg7_0060.prop_27 <> (0))) Then  ' @0x4c0
            local_008c = 1  ' @0x4d4
        End If
        Label_04e6:  ' 保留標籤（結構化證據不足）
        local_0090 = var_seg7_0060  ' @0x4e6
        var_seg7_0060.prop_1b = ((local_007c + local_007a) + 1)  ' @0x4f0
        var_seg7_0060 = local_0090  ' @0x50c
        If ((local_0084 = (0))) = False Then GoTo @0x550  ' 保留標籤：target_mid_stmt；@0x516
        If ((local_0088 = 1)) Then  ' @0x526
            var_seg7_0060.prop_27 = var_seg7_0066.prop_02  ' @0x536
        End If
        GoTo Label_058a  ' 保留標籤：branch_semantics_unverified；@0x54c
        If ((local_0084 = 1)) = False Then GoTo Label_058a  ' 保留標籤：unreachable_part
        If ((local_008c = 1)) Then  ' @0x560
            var_seg7_0060.prop_27 = var_seg7_006c.prop_02  ' @0x570
        End If
    Next var_seg7_0084  ' @0x58a
    var_seg7_0060.method_3(local_007c)  ' @0x596；method_3 推定 RemoveItem（Tier B 名稱）
    var_seg7_0060.prop_1c = (0)  ' @0x5ba
    For var_seg7_0084 = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x5c8
        var_seg7_0060.prop_1b = local_0084  ' @0x5e6
        var_seg7_0060 = local_0084  ' @0x5f4
    Next var_seg7_0084  ' @0x5fe
    var_seg7_0060.prop_1b = (local_007c + 1)  ' @0x60a
    var_seg7_0060.prop_1c = local_0080  ' @0x61e
End Function

Function SQLForm_Proc4() As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error Resume Next  ' @0x644
    var_seg7_00a0.method_2("")  ' @0x64a；method_2 推定 AddItem（Tier B 名稱）
    var_seg7_00a0.method_2("")  ' @0x676；method_2 推定 AddItem（Tier B 名稱）
    var_seg7_00a0.method_2("")  ' @0x6a2；method_2 推定 AddItem（Tier B 名稱）
    var_seg7_00a0.method_2("")  ' @0x6ce；method_2 推定 AddItem（Tier B 名稱）
    var_seg7_00a0.method_2("")  ' @0x6fa；method_2 推定 AddItem（Tier B 名稱）
    For var_seg7_00a4 = 1 To UBound(var_seg7_00a8)  ' @0x726
        local_00ae = var_seg7_00a8(local_00a4, 4)  ' @0x740
        If ((local_00ae <> "")) Then  ' @0x754
            var_seg7_00a0.prop_1c = (var_seg7_00a8(local_00a4, 1) - 1)  ' @0x76c
            local_0098 = 0#  ' @0x78a
            local_009a = 0#  ' @0x792
            local_009c = 999999999999.0#  ' @0x79a
            local_00b2 = (0)  ' @0x7aa
            global_00b6 = var_seg7_00a8(local_00a4, 3)  ' @0x7b4
            If ((var_seg7_00b6 = "")) Then  ' @0x7c8
                global_00b6 = "#,##0.##"  ' @0x7e0
            End If
            If ((local_00ae = "Sum")) = False Then GoTo @0x8b8  ' 保留標籤：target_mid_stmt；@0x7fe
            For var_seg7_00b8 = 1 To (var_seg7_00a0.prop_17 - 7)  ' @0x818
                var_seg7_00a0.prop_1b = local_00b8  ' @0x836
                If ((var_seg7_00a0 <> 0)) Then  ' @0x844
                    local_0098 = (var_seg7_0098 + var_seg7_00a0)  ' @0x850
                End If
            Next var_seg7_00b8  ' @0x868
            var_seg7_00a0.prop_1b = (var_seg7_00a0.prop_17 - 5)  ' @0x874
            var_seg7_00a0 = ("Sum " & Format$(var_seg7_0098, var_seg7_00b6))  ' @0x88c
            GoTo Label_0e3a  ' 保留標籤：branch_semantics_unverified；@0x8b4
            If ((local_00ae = "Max")) = False Then GoTo @0x980  ' 保留標籤：unreachable_part
            For var_seg7_00b8 = 1 To (var_seg7_00a0.prop_17 - 7)  ' @0x8d2
                var_seg7_00a0.prop_1b = local_00b8  ' @0x8f0
                If ((var_seg7_00a0 <> 0)) Then  ' @0x8fe
                    If ((var_seg7_00a0 > var_seg7_009a)) Then  ' @0x90a
                        local_009a = var_seg7_00a0  ' @0x91c
                    End If
                End If
            Next var_seg7_00b8  ' @0x930
            var_seg7_00a0.prop_1b = (var_seg7_00a0.prop_17 - 5)  ' @0x93c
            var_seg7_00a0 = ("Max " & Format$(var_seg7_009a, var_seg7_00b6))  ' @0x954
            GoTo Label_0e3a  ' 保留標籤：branch_semantics_unverified；@0x97c
            If ((local_00ae = "Min")) = False Then GoTo @0xa4a  ' 保留標籤：unreachable_part
            For var_seg7_00b8 = 1 To (var_seg7_00a0.prop_17 - 7)  ' @0x99a
                var_seg7_00a0.prop_1b = local_00b8  ' @0x9b8
                If ((var_seg7_00a0 <> 0)) Then  ' @0x9c6
                    If ((var_seg7_00a0 < var_seg7_009c)) Then  ' @0x9d2
                        local_009c = var_seg7_00a0  ' @0x9e6
                    End If
                End If
            Next var_seg7_00b8  ' @0x9fa
            var_seg7_00a0.prop_1b = (var_seg7_00a0.prop_17 - 5)  ' @0xa06
            var_seg7_00a0 = ("Min " & Format$(var_seg7_009c, var_seg7_00b6))  ' @0xa1e
            GoTo Label_0e3a  ' 保留標籤：branch_semantics_unverified；@0xa46
            If ((local_00ae = "Avg")) = False Then GoTo @0xb1a  ' 保留標籤：unreachable_part
            For var_seg7_00b8 = 1 To (var_seg7_00a0.prop_17 - 7)  ' @0xa64
                var_seg7_00a0.prop_1b = local_00b8  ' @0xa82
                If ((var_seg7_00a0 <> 0)) Then  ' @0xa90
                    local_0098 = (var_seg7_0098 + var_seg7_00a0)  ' @0xa9c
                    local_00b2 = (local_00b2 + 1)  ' @0xab0
                End If
            Next var_seg7_00b8  ' @0xac4
            var_seg7_00a0.prop_1b = (var_seg7_00a0.prop_17 - 5)  ' @0xad0
            var_seg7_00a0 = ("Avg " & Format$((var_seg7_0098 / local_00b2), var_seg7_00b6))  ' @0xae8
            GoTo Label_0e3a  ' 保留標籤：branch_semantics_unverified；@0xb16
            If ((local_00ae = "Count")) = False Then GoTo @0xbe6  ' 保留標籤：unreachable_part
            For var_seg7_00b8 = 1 To (var_seg7_00a0.prop_17 - 7)  ' @0xb36
                var_seg7_00a0.prop_1b = local_00b8  ' @0xb54
                If ((var_seg7_00a0 <> "")) Then  ' @0xb62
                    local_00b2 = (local_00b2 + 1)  ' @0xb7a
                End If
            Next var_seg7_00b8  ' @0xb8e
            var_seg7_00a0.prop_1b = (var_seg7_00a0.prop_17 - 5)  ' @0xb9a
            var_seg7_00a0 = ("Count " & Format$(local_00b2, "#,##0"))  ' @0xbb2
            GoTo Label_0e3a  ' 保留標籤：branch_semantics_unverified；@0xbe2
            If ((local_00ae = "All")) = False Then GoTo Label_0e3a  ' 保留標籤：unreachable_part
            For var_seg7_00b8 = 1 To (var_seg7_00a0.prop_17 - 7)  ' @0xc00
                var_seg7_00a0.prop_1b = local_00b8  ' @0xc1e
                If ((var_seg7_00a0 <> 0)) = False Then GoTo @0xca6  ' 保留標籤：target_mid_stmt；@0xc2c
                local_0098 = (var_seg7_0098 + var_seg7_00a0)  ' @0xc38
                local_00b2 = (local_00b2 + 1)  ' @0xc4c
                If ((var_seg7_00a0 < var_seg7_009c)) Then  ' @0xc5c
                    local_009c = var_seg7_00a0  ' @0xc70
                End If
                If ((var_seg7_00a0 > var_seg7_009a)) Then  ' @0xc80
                    local_009a = var_seg7_00a0  ' @0xc92
                End If
                GoTo Label_0cd2  ' 保留標籤：branch_semantics_unverified；@0xca2
                If ((var_seg7_0060 <> "")) = False Then GoTo Label_0cd2  ' 保留標籤：unreachable_part
                local_00bc = (local_00bc + 1)  ' @0xcbe
            Next var_seg7_00b8  ' @0xcd2
            var_seg7_00a0.prop_1b = (var_seg7_00a0.prop_17 - 5)  ' @0xcde
            var_seg7_00a0 = ("Sum " & Format$(var_seg7_0098, var_seg7_00b6))  ' @0xcf6
            var_seg7_00a0.prop_1b = (var_seg7_00a0.prop_17 - 4)  ' @0xd1e
            var_seg7_00a0 = ("Max " & Format$(var_seg7_009a, var_seg7_00b6))  ' @0xd36
            var_seg7_00a0.prop_1b = (var_seg7_00a0.prop_17 - 3)  ' @0xd5e
            var_seg7_00a0 = ("Min " & Format$(var_seg7_009c, var_seg7_00b6))  ' @0xd76
            var_seg7_00a0.prop_1b = (var_seg7_00a0.prop_17 - 2)  ' @0xd9e
            var_seg7_00a0 = ("Avg " & Format$((var_seg7_0098 / local_00b2), var_seg7_00b6))  ' @0xdb6
            var_seg7_00a0.prop_1b = (var_seg7_00a0.prop_17 - 1)  ' @0xde4
            var_seg7_00a0 = ("Count " & Format$((local_00b2 + local_00bc), "#,##0"))  ' @0xdfc
        End If
    Next var_seg7_00a4  ' @0xe3a
    Err = 0  ' @0xe46
    If ((Err <> 0)) Then  ' @0xe52
        MsgBox (Error$(Err) & "Error in summary calculation"), 0, -1  ' @0xe5e
    End If
End Function

Sub Checkmarkbutton_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_00c0 = 0)) Then  ' @0xeaa
        var_seg7_00ca((0)).prop_02 = var_seg7_00c4.prop_02  ' @0xeb8
        For var_seg7_00ce = 1 To (var_seg7_0060.prop_17 - 1)  ' @0xed0
            var_seg7_0060.prop_1c = 1  ' @0xeee
            var_seg7_0060.prop_1b = local_00ce  ' @0xefc
            If ((LTrim$(var_seg7_0060) <> "")) Then  ' @0xf0a
                var_seg7_0060.prop_1c = (0)  ' @0xf2a
                var_seg7_0060.prop_27 = var_seg7_0066.prop_02  ' @0xf38
            End If
        Next var_seg7_00ce  ' @0xf4e
    Else
        var_seg7_00ca(1).prop_02 = var_seg7_00d4.prop_02  ' @0xf60
        For var_seg7_00ce = 1 To (var_seg7_0060.prop_17 - 1)  ' @0xf78
            var_seg7_0060.prop_1b = local_00ce  ' @0xf96
            var_seg7_0060.prop_1c = (0)  ' @0xfa4
            var_seg7_0060.prop_27 = LoadPicture(frame_space)  ' @0xfb2
            var_seg7_0060.prop_1c = 2  ' @0xfcc
            If ((var_seg7_0060 = "")) Then  ' @0xfda
                var_seg7_0060.prop_1c = 6  ' @0xff2
                var_seg7_0060 = ""  ' @0x1000
                var_seg7_0060.prop_1c = 7  ' @0x1012
                var_seg7_0060 = ""  ' @0x1020
                var_seg7_0060.prop_1c = 8  ' @0x1032
                var_seg7_0060 = ""  ' @0x1040
            End If
        Next var_seg7_00ce  ' @0x1056
    End If
End Sub

Sub Checkmarkbutton_MouseDown(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_00d8 = 0)) Then  ' @0x106e
        var_seg7_00ca((0)).prop_02 = var_seg7_00e4.prop_02  ' @0x107c
    Else
        var_seg7_00ca(1).prop_02 = var_seg7_00ea.prop_02  ' @0x109a
    End If
End Sub

Sub Checkmarkbutton_MouseMove(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_00ee = 0)) Then  ' @0x10be
        var_seg7_00fa = "All checked"  ' @0x10cc
    Else
        var_seg7_00fa = "All un-checked"  ' @0x10ee
    End If
End Sub

Sub Clearbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_0106.prop_02 = var_seg7_0100.prop_02  ' @0x111a
    Call SQLForm_Proc13()  ' @0x112c
    var_seg7_010c.prop_0a = (0)  ' @0x1134
    var_seg7_00a0.prop_09 = (0)  ' @0x1142
End Sub

Sub Clearbutton_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_0106.prop_02 = var_seg7_011a.prop_02  ' @0x1158
End Sub

Sub Clearbutton_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_00fa = "Clear screen"  ' @0x1172
End Sub

Sub clearmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call SQLForm_Proc13()  ' @0x1198
End Sub

Sub SQLForm_Proc12()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x11a8
    var_seg7_0128.method_12()  ' @0x11ae；method_12 推定 Clear（Tier B 名稱）
    var_seg7_012e.prop_09 = (0)  ' @0x11cc
    var_seg7_005a = ""  ' @0x11da
    var_seg7_005a.prop_09 = (0)  ' @0x11ec
    var_seg7_0134 = ""  ' @0x11fa
    var_seg7_0134.prop_09 = (0)  ' @0x120c
    var_seg7_00a0.prop_17 = 2  ' @0x121a
    var_seg7_00a0.prop_18 = 1  ' @0x1228
    var_seg7_00a0.prop_1b = (0)  ' @0x1236
    var_seg7_00a0.prop_1c = (0)  ' @0x1244
    var_seg7_00a0 = ""  ' @0x1252
    var_seg7_00a0.prop_1b = 1  ' @0x1264
    var_seg7_00a0 = ""  ' @0x1272
    var_seg7_013a = ""  ' @0x1284
    var_seg7_013a.prop_09 = (0)  ' @0x1296
    var_seg7_0140.prop_05 = (0)  ' @0x12a4
    var_seg7_0146.prop_05 = (0)  ' @0x12b2
End Sub

Sub SQLForm_Proc13()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x12c8
    Call SQLForm_Proc12()  ' @0x12ce
    var_seg7_0060.prop_17 = 2  ' @0x12d6
    LoadPicture(frame_space)  ' partial @0x12e4；堆疊殘留 4 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    global_014e.prop_06  ' @0x1300
    var_seg7_0001.prop_07  ' partial @0x1310；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    If ((global_0158.prop_00 < 13)) Then  ' @0x1326
        var_seg7_0060.prop_07 = ((global_0158.prop_00 + 1) * 240)  ' @0x133c
    Else
        var_seg7_0060.prop_07 = (13 * 240)  ' @0x1364
    End If
    var_seg7_00a0.prop_05 = ((var_seg7_0060.prop_05 + var_seg7_0060.prop_07) + 252)  ' @0x137e
    var_seg7_013a.prop_05 = ((var_seg7_0060.prop_05 + var_seg7_0060.prop_07) + 252)  ' @0x13a2
    var_seg7_010c.prop_06 = (var_seg7_0060.prop_05 + var_seg7_0060.prop_07)  ' @0x13c6
    var_seg7_00a0.prop_07 = ((global_015c.prop_08 - var_seg7_00a0.prop_05) - 540)  ' @0x13e2
    var_seg7_005a.prop_05 = (var_seg7_0060.prop_05 + var_seg7_0060.prop_07)  ' @0x1406
    var_seg7_0134.prop_05 = (var_seg7_0060.prop_05 + var_seg7_0060.prop_07)  ' @0x1422
    var_seg7_0128.prop_05 = (var_seg7_0060.prop_05 + var_seg7_0060.prop_07)  ' @0x143e
    var_seg7_005a.prop_04 = 615  ' @0x145a
    var_seg7_0134.prop_04 = 5640  ' @0x146a
    var_seg7_0128.prop_04 = 3960  ' @0x147a
    For var_seg7_015e = 1 To global_0158.prop_00  ' @0x148a
        local_0162 = var_seg7_0001.prop_04  ' @0x14a2
        var_seg7_0060.method_2("")  ' @0x14bc；method_2 推定 AddItem（Tier B 名稱）
        var_seg7_0060.prop_1b = (local_015e + 1)  ' @0x14e8
        var_seg7_0060.prop_1c = 1  ' @0x14fc
        var_seg7_0060 = local_0162  ' @0x150a
        var_seg7_0060.prop_1c = (0)  ' @0x1514
        var_seg7_0060.prop_27 = var_seg7_0066.prop_02  ' @0x1522
    Next var_seg7_015e  ' @0x1534
    var_seg7_0060.method_2("")  ' @0x1540；method_2 推定 AddItem（Tier B 名稱）
    var_seg7_0060.prop_1b = (var_seg7_0060.prop_17 - 1)  ' @0x156c
    var_seg7_0060.prop_1c = 1  ' @0x1584
    var_seg7_0060.prop_27 = var_seg7_006c.prop_02  ' @0x1592
    var_seg7_0060.method_3(1)  ' @0x15a4；method_3 推定 RemoveItem（Tier B 名稱）
    var_seg7_0060.prop_1c = (0)  ' @0x15c4
    For var_seg7_015e = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x15d2
        var_seg7_0060.prop_1b = local_015e  ' @0x15f0
        var_seg7_0060 = local_015e  ' @0x15fe
    Next var_seg7_015e  ' @0x1608
    local_0166 = (0)  ' @0x1614
End Sub

Function SQLForm_Proc14() As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1626
    For var_seg7_016e = 1 To (var_seg7_00a0.prop_18 - 1)  ' @0x162c
        var_seg7_00a0.prop_1c = local_016e  ' @0x164a
        For var_seg7_0172 = 1 To (var_seg7_00a0.prop_17 - 2)  ' @0x1658
            var_seg7_00a0.prop_1b = local_0172  ' @0x1676
            var_seg7_00a0 = Format$(var_seg7_00a0, local_0176)  ' @0x1684
        Next var_seg7_0172  ' @0x1698
    Next var_seg7_016e  ' @0x16a4
End Function

Sub SQLForm_Proc15()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg7_0060.prop_1c = 4  ' @0x16b8
    If ((var_seg7_0060 = "")) Then  ' @0x16c6
        var_seg7_0060.prop_1c = 1  ' @0x16de
        local_017a = InStr(var_seg7_0060, ".")  ' @0x16ec
        If ((local_017a = (0))) Then  ' @0x1704
            local_017e = var_seg7_0154  ' @0x1714
            local_0182 = var_seg7_0060  ' @0x171e
        Else
            local_017e = Left$(var_seg7_0060, (local_017a - 1))  ' @0x172e
            local_0182 = Mid$(var_seg7_0060, (local_017a + 1))  ' @0x174c
        End If
        var_seg7_0001.prop_07  ' partial @0x176e；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
        local_0186 = var_seg7_0001.prop_03  ' @0x1784
        var_seg7_0060.prop_1c = 4  ' @0x1798
        If ((local_0186 < 9)) = False Then GoTo @0x17d2  ' 保留標籤：target_mid_stmt；@0x17a6
        var_seg7_0060 = "=   Is"  ' @0x17b6
        GoTo Label_180a  ' 保留標籤：branch_semantics_unverified；@0x17ce
        If (((local_0186 = 10) Or (local_0186 = 12))) = False Then GoTo Label_180a  ' 保留標籤：unreachable_part
        var_seg7_0060 = "LIKE"  ' @0x17f0
        Label_180a:  ' 保留標籤（結構化證據不足）
        Call SQLForm_Proc34()  ' @0x180a
    End If
End Sub

Sub deletemenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x1b0a  ' @0x181e
    var_seg7_00a0.prop_1c = (0)  ' @0x1824
    local_018a = (0)  ' @0x1832
    var_seg7_0056 = 0  ' @0x183c
    var_seg7_0190 = 11  ' @0x1844
    For var_seg7_0194 = 1 To (var_seg7_00a0.prop_17 - 1)  ' @0x1850
        var_seg7_00a0.prop_1b = local_0194  ' @0x186e
        If ((var_seg7_00a0.prop_27 <> (0))) Then  ' @0x187c
            MsgBox "You must remove all tag flags before running a purge.", 0, -1  ' @0x1890
            var_seg7_0190 = (0)  ' @0x18d6
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x18e0
        End If
    Next var_seg7_0194  ' @0x18ea
    If ((MsgBox((("Approximately " & (var_seg7_00a0.prop_17 - 2)) & " records will be deleted.  Are you sure?  The action cannot (NOT) be reversed.  Make a backup first.  Be careful."), 33, "Purge") = 1)) Then  ' @0x18f6
        global_019a.method_31()  ' @0x19c0
        Do Until (global_019a.prop_09)  ' @0x19de；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
            local_018a = (local_018a + 1)  ' @0x19ec
            global_019a.method_24()  ' @0x19fc
            global_019e = (("Record " & local_018a) & " purged.  Press Escape key to stop.")  ' @0x1a1e
            local_01a0 = Timer()  ' @0x1a70
            If ((var_seg7_0056 = 1)) Then  ' @0x1a7a
                Exit Do ' kind3c 落點迴圈出口  ' @0x1a88；Exit kind 0x3c（Exit For/Do 依目標推定）
                global_019e = "Process stopped"  ' @0x1a8e
            End If
            global_019a.method_33()  ' @0x1ab6
        Loop  ' @0x1ad4
    End If
    var_seg7_0190 = (0)  ' @0x1ade
    global_019e = ""  ' @0x1ae8
    Call SQLForm_Proc12()  ' @0x1afe
    Err = 0  ' @0x1b06
    If ((Err <> 0)) Then  ' @0x1b12
        var_seg7_0190 = (0)  ' @0x1b1e
        MsgBox Error$(Err), 0, -1  ' @0x1b28
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub SQLForm_Proc17()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0x219e  ' @0x1b4a
    global_01a4 = 0  ' @0x1b50
    local_01a6 = (0)  ' @0x1b58
    var_seg7_0190 = 11  ' @0x1b62
    var_seg7_01ac.prop_05 = -1  ' @0x1b6e
    var_seg7_00a0.method_2("")  ' @0x1b7c；method_2 推定 AddItem（Tier B 名稱）
    var_seg7_00a0.prop_1b = 1  ' @0x1ba8
    For var_seg7_01b0 = 1 To (var_seg7_00a0.prop_17 - 2)  ' @0x1bb6
        var_seg7_00a0.method_3(1)  ' @0x1bd4；method_3 推定 RemoveItem（Tier B 名稱）
    Next var_seg7_01b0  ' @0x1bf4
    local_01b4 = global_019a.prop_10.prop_00  ' @0x1c00
    var_seg7_00a0.prop_18 = local_01b4  ' @0x1c12
    var_seg7_00a0.prop_1b = (0)  ' @0x1c20
    For var_seg7_01b0 = (0) To (local_01b4 - 1)  ' @0x1c2e
        var_seg7_00a0.prop_1c = local_01b0  ' @0x1c48
        var_seg7_00a0 = global_019a.prop_10(local_01b0).prop_04  ' @0x1c56
        var_seg7_00a0.prop_1f = 1200  ' @0x1c6e
        local_01b8 = (local_01b8 + 1200)  ' @0x1c84
        If ((global_019a.prop_10(local_01b0).prop_06 > 12)) Then  ' @0x1c96
            var_seg7_00a0.prop_1f = 2400  ' @0x1cb6
            local_01b8 = (local_01b8 + 1200)  ' @0x1ccc
        End If
        If ((global_019a.prop_10(local_01b0).prop_03 <= 7)) Then  ' @0x1ce2
            var_seg7_00a0.prop_20 = 1  ' @0x1d00
        Else
            var_seg7_00a0.prop_20 = (0)  ' @0x1d1a
        End If
    Next var_seg7_01b0  ' @0x1d32
    Do Until (global_019a.prop_09)  ' @0x1d3e；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
        local_01a6 = (local_01a6 + 1)  ' @0x1d4c
        local_01bc = (local_01bc + 1)  ' @0x1d5c
        If ((local_01bc = 50)) Then  ' @0x1d6c
            var_seg7_0128.method_12()  ' @0x1d7e；method_12 推定 Clear（Tier B 名稱）
            global_019e = (local_01a6 & " records found.  Stop anytime by pressing the Esc key.")  ' @0x1d9c
            local_01bc = (0)  ' @0x1dee
            local_01c0 = Timer()  ' @0x1df8
            If ((var_seg7_0056 = 1)) Then  ' @0x1e02
                global_01a4 = 1  ' @0x1e10
                Exit Do ' kind3c 落點迴圈出口  ' @0x1e18；Exit kind 0x3c（Exit For/Do 依目標推定）
            End If
        End If
        For var_seg7_01b0 = (0) To (local_01b4 - 1)  ' @0x1e26
            If ((local_01b0 = (0))) Then  ' @0x1e40
                If ((global_019a.prop_10(local_01b0).prop_03 = 5)) Then  ' @0x1e50
                    local_01c4 = Format$(var_seg7_019a(local_01b0), "Standard")  ' @0x1e6e
                Else
                    local_01c4 = var_seg7_019a(local_01b0)  ' @0x1e9a
                End If
            ElseIf ((global_019a.prop_10(local_01b0).prop_03 = 5)) Then  ' @0x1eb4
                local_01c4 = ((local_01c4 & Chr$(9)) & Format$(var_seg7_019a(local_01b0), "Standard"))  ' @0x1ed2
            Else
                local_01c4 = ((local_01c4 & Chr$(9)) & var_seg7_019a(local_01b0))  ' @0x1f0c
            End If
        Next var_seg7_01b0  ' @0x1f32
        var_seg7_00a0.method_2(local_01c4)  ' @0x1f3e；method_2 推定 AddItem（Tier B 名稱）
        global_019a.method_33()  ' @0x1f66
    Loop  ' @0x1f84
    If ((var_seg7_00a0.prop_17 > 2)) Then  ' @0x1f8a
        var_seg7_00a0.method_2("")  ' @0x1f9e；method_2 推定 AddItem（Tier B 名稱）
        var_seg7_00a0.method_3(1)  ' @0x1fca；method_3 推定 RemoveItem（Tier B 名稱）
    End If
    For var_seg7_01b0 = (0) To UBound(var_seg7_00a8)  ' @0x1fee
        If ((var_seg7_00a8(local_01b0, 4) <> "")) Then  ' @0x2008
            local_01c0 = SQLForm_Proc4()  ' @0x202a；間接呼叫 id2 模板命中 desc=0xce8
            GoTo Label_204e  ' 保留標籤：user_goto_or_exit_unknown；@0x2038
        End If
    Next var_seg7_01b0  ' @0x2042
    Label_204e:  ' 保留標籤（結構化證據不足）
    For var_seg7_01b0 = (0) To UBound(var_seg7_00a8)  ' @0x204e
        If ((var_seg7_00a8(local_01b0, 3) <> "")) Then  ' @0x2068
            local_01c0 = SQLForm_Proc60()  ' @0x208a；間接呼叫 id2 模板命中 desc=0x19d0
            GoTo Label_20ae  ' 保留標籤：user_goto_or_exit_unknown；@0x2098
        End If
    Next var_seg7_01b0  ' @0x20a2
    Label_20ae:  ' 保留標籤（結構化證據不足）
    If (((local_01c8 = "") Or (local_01c8 = "(none)"))) Then  ' @0x20ae
        GoTo Label_20f8  ' 空 Then 本體（原 GoTo join）
    Else
        local_01c0 = SQLForm_Proc14()  ' @0x20e6；間接呼叫 id2 模板命中 desc=0xf18
    End If
    Label_20f8:  ' 保留標籤（結構化證據不足）
    Call SQLForm_Proc68()  ' @0x20f8
    var_seg7_0060.prop_1b = 1  ' @0x2100
    var_seg7_0060.prop_1c = (0)  ' @0x210e
    var_seg7_0060.prop_23 = 1  ' @0x211c
    var_seg7_0060.prop_24 = 1  ' @0x212a
    var_seg7_0060.prop_25 = (0)  ' @0x2138
    var_seg7_0060.prop_26 = (0)  ' @0x2146
    var_seg7_0190 = (0)  ' @0x2154
    var_seg7_010c.prop_0a = -1  ' @0x215e
    var_seg7_00a0.prop_09 = -1  ' @0x216c
    var_seg7_0190 = (0)  ' @0x217a
    global_019e = ""  ' @0x2184
    Err = 0  ' @0x219a
    If ((Err <> 0)) Then  ' @0x21a6
        If ((Err = 30009)) Then  ' @0x21b2
            MsgBox "Capacity exceeded", 0, -1  ' @0x21c0
        Else
            MsgBox (((Error$(Err) & Chr$(13)) & Chr$(13)) & " Error in SQL"), 0, -1  ' @0x21e8
        End If
        var_seg7_0190 = (0)  ' @0x222a
        global_019e = ""  ' @0x2234
    End If
End Sub

Sub Editcopy_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x225c
    global_01ce.method_12()  ' @0x2262；method_12 推定 Clear（Tier B 名稱）
    If (var_seg7_01d2.prop_48) Then  ' @0x2280
        global_01ce.method_10(var_seg7_01d2)  ' @0x228e
    Else
        global_01ce.method_10(var_seg7_01d2.prop_03)  ' @0x22be
    End If
End Sub

Sub Editcut_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x22f8
    global_01ce.method_12()  ' @0x22fe；method_12 推定 Clear（Tier B 名稱）
    global_01ce.method_10(var_seg7_01d2.prop_03)  ' @0x231c
    var_seg7_01d2 = ""  ' @0x234a
End Sub

Sub Editmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x2368
    If ((global_01ce.method_8() <> "")) Then  ' @0x236e；method id 原始編碼 0xc008
        If ((var_seg7_01d2.prop_04 = "editfield")) Then  ' @0x23a0
            var_seg7_01d8.prop_05 = -1  ' @0x23c4
        Else
            var_seg7_01d8.prop_05 = (0)  ' @0x23d8
        End If
    Else
        var_seg7_01d8.prop_05 = (0)  ' @0x23f0
    End If
    If ((var_seg7_01d2.prop_03 = "")) Then  ' @0x2402
        var_seg7_01de.prop_05 = (0)  ' @0x241e
        var_seg7_01e4.prop_05 = (0)  ' @0x242c
    Else
        var_seg7_01de.prop_05 = -1  ' @0x2440
        var_seg7_01e4.prop_05 = -1  ' @0x244e
    End If
    If ((sendmessage(var_seg7_01d2.prop_05, var_seg7_01e8, 0, 0) <> 0)) Then  ' @0x2460；間接呼叫 id2 模板命中 desc=0x6b8
        var_seg7_01ee.prop_05 = -1  ' @0x248e
    Else
        var_seg7_01ee.prop_05 = (0)  ' @0x24a2
    End If
End Sub

Sub Editpaste_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x24bc
    var_seg7_01d2 = global_01ce.method_8()  ' @0x24c2；method id 原始編碼 0xc008
    If ((var_seg7_01d2.prop_06 = 5)) Then  ' @0x24ee
        Call SQLForm_Proc15()  ' @0x2502
    End If
End Sub

Sub edittag_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x2516
    var_seg7_00a0.prop_1c = (0)  ' @0x251c
    For var_seg7_01f2 = var_seg7_00a0.prop_23 To var_seg7_00a0.prop_24  ' @0x252a
        var_seg7_00a0.prop_1b = local_01f2  ' @0x2546
        var_seg7_00a0.prop_27 = var_seg7_0066.prop_02  ' @0x2554
    Next var_seg7_01f2  ' @0x2566
End Sub

Sub Editundo_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_01f8 = sendmessage(var_seg7_01d2.prop_05, var_seg7_01f6, 0, 0)  ' @0x257a；間接呼叫 id2 模板命中 desc=0x6b8
End Sub

Sub exportclip_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x25ac
    If ((((var_seg7_00a0.prop_24 - var_seg7_00a0.prop_23) < 1) And ((var_seg7_00a0.prop_26 - var_seg7_00a0.prop_25) < 1))) Then  ' @0x25b2
        MsgBox "You must highlight the area of cells to be exported to the clipboard.", 0, -1  ' @0x25ea
    Else
        For var_seg7_01fc = var_seg7_00a0.prop_23 To var_seg7_00a0.prop_24  ' @0x264a
            var_seg7_00a0.prop_1b = local_01fc  ' @0x2666
            local_0200 = ""  ' @0x2674
            For var_seg7_0204 = var_seg7_00a0.prop_25 To var_seg7_00a0.prop_26  ' @0x2686
                var_seg7_00a0.prop_1c = local_0204  ' @0x26a2
                local_0208 = global_019a.prop_10(local_0204).prop_03  ' @0x26b0
                If ((local_0208 < 8)) = False Then GoTo @0x26f4  ' 保留標籤：target_mid_stmt；@0x26c8
                local_0200 = ((local_0200 & var_seg7_00a0) & Chr$(9))  ' @0x26d8
                GoTo Label_2746  ' 保留標籤：branch_semantics_unverified；@0x26f0
                If ((local_0208 = 8)) = False Then GoTo Label_272a  ' 保留標籤：unreachable_part
                local_0200 = ((local_0200 & date_convert_id52(var_seg7_00a0)) & Chr$(9))  ' @0x2704
                GoTo Label_2746  ' 保留標籤：user_goto_or_exit_unknown；@0x2724
                Label_272a:  ' 保留標籤（結構化證據不足）
                local_0200 = ((local_0200 & var_seg7_00a0) & Chr$(9))  ' @0x272a
            Next var_seg7_0204  ' @0x2746
            local_020c = (((local_020c & Left$(local_0200, (Len(local_0200) - 1))) & Chr$(13)) & Chr$(10))  ' @0x2752
        Next var_seg7_01fc  ' @0x278c
        global_01ce.method_12()  ' @0x2798；method_12 推定 Clear（Tier B 名稱）
        global_01ce.method_10(Left$(local_020c, (Len(local_020c) - 2)))  ' @0x27b6
        Close  ' @0x27f8
    End If
End Sub

Sub exportmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_0212.prop_1a = -1  ' @0x2806
    On Error GoTo @0x2d0e  ' @0x2814
    var_seg7_0212.prop_06 = "Text Files (*.txt)|*.txt"  ' @0x281a
    var_seg7_0212.prop_0d = 1  ' @0x2848
    var_seg7_0212.prop_09 = global_0218.prop_02  ' @0x2856
    var_seg7_0212.prop_07 = 2  ' @0x2868
    On Error GoTo @0xfffe  ' @0x2876
    If ((InStr(var_seg7_0212.prop_03, ".") = (0))) Then  ' @0x287c
        var_seg7_0212.prop_03 = (var_seg7_0212.prop_03 & ".txt")  ' @0x289e
    End If
    var_seg7_00a0.prop_1c = (0)  ' @0x28c6
    local_021a = (0)  ' @0x28d4
    For var_seg7_021e = 1 To (var_seg7_00a0.prop_17 - 1)  ' @0x28de
        var_seg7_00a0.prop_1b = local_021e  ' @0x28fc
        If ((var_seg7_00a0.prop_27 <> (0))) Then  ' @0x290a
            local_021a = 1  ' @0x291e
            GoTo Label_293e  ' 保留標籤：user_goto_or_exit_unknown；@0x2928
        End If
    Next var_seg7_021e  ' @0x2932
    Label_293e:  ' 保留標籤（結構化證據不足）
    If ((Dir$(var_seg7_0212.prop_03) > 0)) Then  ' @0x293e
        If ((Err = 0)) Then  ' @0x2956
            local_0222 = (("File already exists.  OK to overwrite?" & Chr$(13)) & Chr$(10))  ' @0x2962
            local_0222 = (((local_0222 & "Choose YES to OVERWRITE the existing file.") & Chr$(13)) & Chr$(10))  ' @0x29ac
            local_0222 = (((local_0222 & "Choose NO to APPEND the data to the exiting file.") & Chr$(13)) & Chr$(10))  ' @0x2a00
            local_0222 = (local_0222 & "Choose CANCEL to abort.")  ' @0x2a5a
            local_0222 = MsgBox(local_0222, 51, "Save")  ' @0x2a88
            If ((local_0222 = 2)) = False Then GoTo @0x2ac6  ' 保留標籤：target_mid_stmt；@0x2aac
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2abc
            GoTo @0x2b2c  ' 保留標籤：branch_semantics_unverified；@0x2ac2
            If ((local_0222 = 7)) = False Then GoTo @0x2afa  ' 保留標籤：unreachable_part
            local_0226 = FreeFile()  ' @0x2ad6
            Open var_seg7_0212.prop_03 For mode_8 As #local_0226  ' @0x2ae0
            GoTo @0x2b2c  ' 保留標籤：branch_semantics_unverified；@0x2af6
            If ((local_0222 = 6)) = False Then GoTo @0x2b2c  ' 保留標籤：unreachable_part
            local_0226 = FreeFile()  ' @0x2b0a
            Open var_seg7_0212.prop_03 For mode_2 As #local_0226  ' @0x2b14
        Else
            local_0226 = FreeFile()  ' @0x2b34
            Open var_seg7_0212.prop_03 For mode_2 As #local_0226  ' @0x2b3e
        End If
    End If
    On Error GoTo @0xfffe  ' @0x2b5c
    For var_seg7_021e = 1 To (var_seg7_00a0.prop_17 - 2)  ' @0x2b62
        var_seg7_00a0.prop_1b = local_021e  ' @0x2b80
        var_seg7_00a0.prop_1c = (0)  ' @0x2b8e
        If (((local_021a = 1) And (var_seg7_00a0.prop_27 = (0)))) Then  ' @0x2b9c
            GoTo Label_2cf8  ' 空 Then 本體（原 GoTo join）
        Else
            local_022a = ""  ' @0x2bc2
            For var_seg7_022e = (0) To (var_seg7_00a0.prop_18 - 1)  ' @0x2bd4
                var_seg7_00a0.prop_1c = local_022e  ' @0x2bf2
                local_0232 = global_019a.prop_10(local_022e).prop_03  ' @0x2c00
                If ((local_0232 < 8)) = False Then GoTo @0x2c46  ' 保留標籤：target_mid_stmt；@0x2c18
                local_022a = ((local_022a & var_seg7_00a0) & Chr$(44))  ' @0x2c28
                GoTo Label_2cb0  ' 保留標籤：branch_semantics_unverified；@0x2c42
                If ((local_0232 = 8)) = False Then GoTo Label_2c7e  ' 保留標籤：unreachable_part
                local_022a = ((local_022a & date_convert_id52(var_seg7_00a0)) & Chr$(44))  ' @0x2c56
                GoTo Label_2cb0  ' 保留標籤：user_goto_or_exit_unknown；@0x2c78
                Label_2c7e:  ' 保留標籤（結構化證據不足）
                local_022a = ((((local_022a & Chr$(34)) & var_seg7_00a0) & Chr$(34)) & Chr$(44))  ' @0x2c7e
            Next var_seg7_022e  ' @0x2cb0
            local_022a = Left$(local_022a, (Len(local_022a) - 1))  ' @0x2cbc
            print_file.Print local_022a  ' @0x2cde
        End If
    Next var_seg7_021e  ' @0x2cf8
    Close  ' @0x2d04
    Err = 0  ' @0x2d0a
    If ((Err <> 0)) Then  ' @0x2d16
        If ((Err <> 32755)) Then  ' @0x2d22
            MsgBox Error$(Err), 0, -1  ' @0x2d30
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Fileexit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
End Sub

Sub Filemenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg7_00a0.prop_17 > 2)) Then  ' @0x2d62
        var_seg7_0238.prop_05 = -1  ' @0x2d76
        var_seg7_023e.prop_05 = -1  ' @0x2d84
        var_seg7_0244.prop_05 = -1  ' @0x2d92
        var_seg7_01ac.prop_05 = -1  ' @0x2da0
    Else
        var_seg7_0238.prop_05 = (0)  ' @0x2db4
        var_seg7_023e.prop_05 = (0)  ' @0x2dc2
        var_seg7_0244.prop_05 = (0)  ' @0x2dd0
        var_seg7_01ac.prop_05 = (0)  ' @0x2dde
    End If
    If ((((var_seg7_00a0.prop_24 - var_seg7_00a0.prop_23) < 1) And ((var_seg7_00a0.prop_26 - var_seg7_00a0.prop_25) < 1))) Then  ' @0x2df0
        var_seg7_024a.prop_05 = (0)  ' @0x2e28
    Else
        var_seg7_024a.prop_05 = -1  ' @0x2e3c
    End If
    If ((LTrim$(var_seg7_013a) = "")) Then  ' @0x2e4e
        var_seg7_0250.prop_05 = (0)  ' @0x2e6e
    Else
        var_seg7_0250.prop_05 = -1  ' @0x2e82
    End If
End Sub

Sub Fileopen_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x3178  ' @0x2e9c
    var_seg7_0212.prop_1a = -1  ' @0x2ea2
    var_seg7_0212.prop_09 = global_0218.prop_02  ' @0x2eb0
    var_seg7_0212.prop_06 = "SQL Files(*.SQL)|*.SQL"  ' @0x2ec2
    var_seg7_0212.prop_0d = 1  ' @0x2eee
    var_seg7_0212.prop_0b = (0)  ' @0x2efc
    var_seg7_0212.prop_07 = 1  ' @0x2f0a
    local_0254 = FreeFile()  ' @0x2f18
    Open var_seg7_0212.prop_03 For mode_1 As #local_0254  ' @0x2f22
    Input #file, var_seg7_0258  ' @0x2f38
    Input #file, var_seg7_025c  ' @0x2f4c
    Input #file, var_seg7_0260  ' @0x2f60
    var_seg7_00a8(current_flag, local_0260, current_flag, 4)  ' partial @0x2f74；bare_array_fragment，降 partial（第十三輪 E）；bare 殘留未出現在下句渲染，降 partial（第十二輪 E）
    Do
        For var_seg7_0264 = (0) To 4  ' @0x2f8e
            Input #file, var_seg7_0268  ' @0x2fa2
            If ((local_0268 = "SQLTEXT")) Then  ' @0x2fb6
                Exit Do ' kind3c 落點迴圈出口  ' @0x2fd4；Exit kind 0x3c（Exit For/Do 依目標推定）
            End If
            var_seg7_00a8(local_026c, local_0264) = local_0268  ' @0x2fde
        Next var_seg7_0264  ' @0x2ff6
        local_026c = (local_026c + 1)  ' @0x3002
    Loop  ' @0x3012
    Do Until (file_eof_id91(local_0254))  ' @0x3018；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
        Input #file, var_seg7_0268  ' @0x3026
        local_0270 = (((local_0270 & local_0268) & Chr$(13)) & Chr$(10))  ' @0x303a
    Loop  ' @0x305c
    Close  ' @0x3062
    If ((local_0258 <> var_seg7_014a)) Then  ' @0x3068
        local_0274 = "yes"  ' @0x3078
        global_014a = local_0258  ' @0x308c
    End If
    If ((local_025c <> var_seg7_0154)) Then  ' @0x309a
        local_0274 = "yes"  ' @0x30aa
        global_0154 = local_025c  ' @0x30be
    End If
    If ((local_0274 = "yes")) Then  ' @0x30cc
        global_0278 = 1  ' @0x30e6
        Call Form_Activate()  ' @0x30ee
    End If
    var_seg7_013a = local_0270  ' @0x30fa
    var_seg7_012e.prop_09 = (0)  ' @0x3104
    var_seg7_0128.method_12()  ' @0x3112；method_12 推定 Clear（Tier B 名稱）
    var_seg7_013a.prop_09 = (0)  ' @0x3130
    var_seg7_0128.method_12().method_26(global_014e)  ' @0x313e；method id 原始編碼 0xc01a
    Call SQLForm_Proc17()  ' @0x3170
    If (((Err <> 0) And (Err <> 32755))) Then  ' @0x3180
        MsgBox Error$(Err), 0, -1  ' @0x3196
    End If
End Sub

Sub filesave_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x3478  ' @0x31b8
    var_seg7_0212.prop_1a = -1  ' @0x31be
    var_seg7_0212.prop_09 = global_0218.prop_02  ' @0x31cc
    var_seg7_0212.prop_06 = "SQL Files|*.SQL"  ' @0x31de
    var_seg7_0212.prop_0d = 1  ' @0x3202
    var_seg7_0212.prop_0b = (0)  ' @0x3210
    var_seg7_0212.prop_07 = 2  ' @0x321e
    local_027a = InStr(var_seg7_0212.prop_03, ".")  ' @0x322c
    If ((local_027a = (0))) Then  ' @0x3248
        var_seg7_0212.prop_03 = (var_seg7_0212.prop_03 & ".sql")  ' @0x3258
    End If
    On Error GoTo @0xfffe  ' @0x3280
    local_027e = Dir$(var_seg7_0212.prop_03)  ' @0x3286
    If ((local_027e > (0))) = False Then GoTo Label_3318  ' 保留標籤：crossing_then_to_else；@0x329a
    If ((MsgBox((var_seg7_0212.prop_03 & " file already exists.  OK to over-write?"), 49, "Save") = 2)) = False Then GoTo Label_3318  ' 保留標籤：external_entry_into_body；@0x32aa
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x330a
    Label_3318:  ' 保留標籤（結構化證據不足）
    On Error GoTo @0x3478  ' @0x3318
    local_0282 = FreeFile()  ' @0x331e
    Open var_seg7_0212.prop_03 For mode_2 As #local_0282  ' @0x3328
    local_0286 = (((((var_seg7_014a & Chr$(13)) & Chr$(10)) & var_seg7_0154) & Chr$(13)) & Chr$(10))  ' @0x333e
    local_0286 = (((local_0286 & UBound(var_seg7_00a8)) & Chr$(13)) & Chr$(10))  ' @0x3372
    For var_seg7_028a = (0) To UBound(var_seg7_00a8)  ' @0x339a
        For var_seg7_028e = (0) To 4  ' @0x33b4
            local_0286 = (((local_0286 & var_seg7_00a8(local_028a, local_028e)) & Chr$(13)) & Chr$(10))  ' @0x33c8
        Next var_seg7_028e  ' @0x33f8
    Next var_seg7_028a  ' @0x3404
    local_0286 = (((local_0286 & "SQLTEXT") & Chr$(13)) & Chr$(10))  ' @0x3410
    local_0286 = (local_0286 & var_seg7_013a)  ' @0x3440
    print_file.Print local_0286  ' @0x3450
    Close  ' @0x3466
    var_seg7_013a.prop_09 = (0)  ' @0x346c
    If ((Err <> 0)) Then  ' @0x3480
        MsgBox Error$(Err), 0, -1  ' @0x348c
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Filterbox_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_0060.prop_1c = 5  ' @0x34ae
    var_seg7_0060 = var_seg7_0134  ' @0x34bc
End Sub

Sub Filterbox_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (((var_seg7_0134.prop_19 = Len(var_seg7_0134)) And (local_0292 = 46))) Then  ' @0x34ce
        var_seg7_0134 = ""  ' @0x34f6
    End If
    If ((local_0292 = 40)) = False Then GoTo @0x3588  ' 保留標籤：target_mid_stmt；@0x350c
    If ((var_seg7_0060.prop_1b < (var_seg7_0060.prop_17 - 2))) Then  ' @0x351c
        var_seg7_0060.prop_1b = (var_seg7_0060.prop_1b + 1)  ' @0x353a
        var_seg7_0060.prop_23 = var_seg7_0060.prop_1b  ' @0x3552
        var_seg7_0060.prop_24 = var_seg7_0060.prop_1b  ' @0x3564
        var_seg7_0134 = var_seg7_0060  ' @0x3576
    End If
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x3584
    If ((local_0292 = 38)) = False Then GoTo @0x35fa  ' 保留標籤：unreachable_part
    If ((var_seg7_0060.prop_1b > 1)) Then  ' @0x3598
        var_seg7_0060.prop_1b = (var_seg7_0060.prop_1b - 1)  ' @0x35ac
        var_seg7_0060.prop_23 = var_seg7_0060.prop_1b  ' @0x35c4
        var_seg7_0060.prop_24 = var_seg7_0060.prop_1b  ' @0x35d6
        var_seg7_0134 = var_seg7_0060  ' @0x35e8
    End If
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x35f6
    If ((local_0292 <> 46)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    Call SQLForm_Proc15()  ' @0x360a
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Filterbox_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0296 = 13)) Then  ' @0x361e
        local_0296 = 0  ' @0x362e
    End If
End Sub

Sub filtermenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_0054 = 1  ' @0x3642
    local_0298 = 1  ' @0x364a
    global_029e.method_15(1)  ' @0x3654；method_15 推定 Show（Tier B 名稱）
    global_019a.prop_0b = global_029e.prop_03  ' @0x3674
    global_019a.method_26()  ' @0x3686；method id 原始編碼 0xc01a
    Call SQLForm_Proc17()  ' @0x36ae
End Sub

Sub SQLForm_Proc34()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_02a0 = var_seg7_0060.prop_1b  ' @0x36be
    local_02a4 = var_seg7_0060.prop_1c  ' @0x36cc
    local_02a8 = (0)  ' @0x36da
    For var_seg7_02ac = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x36e4
        var_seg7_0060.prop_1c = 4  ' @0x3702
        var_seg7_0060.prop_1b = local_02ac  ' @0x3710
        If ((var_seg7_0060 <> "")) Then  ' @0x371e
            If ((local_02a8 = 1)) Then  ' @0x3736
                var_seg7_0060.prop_1c = 3  ' @0x3746
                If ((var_seg7_0060 = "")) Then  ' @0x3754
                    var_seg7_0060 = "And"  ' @0x376c
                End If
            Else
                local_02a8 = 1  ' @0x378a
                var_seg7_0060.prop_1c = 3  ' @0x3794
                var_seg7_0060 = ""  ' @0x37a2
            End If
        End If
    Next var_seg7_02ac  ' @0x37bc
    var_seg7_0060.prop_1b = local_02a0  ' @0x37c8
    var_seg7_0060.prop_1c = local_02a4  ' @0x37d6
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg7_0154 = "")) Then  ' @0x37ec
        global_02b2.method_15()  ' @0x3804；method_15 推定 Show（Tier B 名稱）
    Else
        global_02b4 = ""  ' @0x3830
        If ((var_seg7_0054 = 1)) Then  ' @0x3842
            var_seg7_0054 = 0  ' @0x3850
        Else
            If ((global_0278 = 1)) Then  ' @0x3862
                global_0278 = 0  ' @0x3870
                Call SQLForm_Proc13()  ' @0x3878
                var_seg7_0060.prop_1b = 1  ' @0x3880
                var_seg7_0060.prop_1c = (0)  ' @0x388e
                If ((var_seg7_0154 <> "")) Then  ' @0x389c
                    var_seg7_02b8 = ("Query    Table: " & UCase$(var_seg7_0154))  ' @0x38b4
                Else
                    var_seg7_02b8 = "Query"  ' @0x38ea
                End If
                local_02bc = (0)  ' @0x3904
            End If
            global_019e = "Specify query criteria and press F8 or green button."  ' @0x3912
            var_seg7_00a0.method_4()  ' @0x395c
            Err = 0  ' @0x397a
            If ((Err <> 0)) Then  ' @0x3986
                MsgBox Error$(Err), 0, -1  ' @0x3992
            End If
        End If
    End If
End Sub

Sub Form_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_02c0 = 27)) Then  ' @0x39b4
        var_seg7_0056 = 1  ' @0x39c4
    End If
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x39d8
    If (((var_seg7_014a = "") Or (var_seg7_0154 = ""))) Then  ' @0x39de
        MsgBox "Please select the database.", 0, -1  ' @0x3a0a
        global_015c.method_vt30()  ' @0x3a36；vtable offset 0x30 method，名稱未定
        global_02b2.method_15()  ' @0x3a3e；method_15 推定 Show（Tier B 名稱）
    Else
        var_seg7_02ca = (global_02c6.prop_03 - 1320)  ' @0x3a6a
        var_seg7_02d0 = (global_02c6.prop_02 - 60)  ' @0x3a80
        var_seg7_02d6 = (0)  ' @0x3a96
        var_seg7_02dc = ((global_02c6.prop_02 - var_seg7_02d0) / 2)  ' @0x3aa0
        var_seg7_00a0.prop_06 = (var_seg7_02d0 - 252)  ' @0x3abc
        var_seg7_0060.prop_1b = (0)  ' @0x3ad2
        var_seg7_0060.prop_1c = (0)  ' @0x3ae0
        var_seg7_0060 = "Select"  ' @0x3aee
        var_seg7_0060.prop_1f = 600  ' @0x3b06
        var_seg7_0060.prop_20 = 1  ' @0x3b1c
        var_seg7_0060.prop_1c = 1  ' @0x3b30
        var_seg7_0060 = "Source Expression"  ' @0x3b3e
        var_seg7_0060.prop_1f = 1860  ' @0x3b60
        var_seg7_0060.prop_1c = 2  ' @0x3b76
        var_seg7_0060 = "Summary"  ' @0x3b84
        var_seg7_0060.prop_1f = 810  ' @0x3b9c
        var_seg7_0060.prop_1c = 3  ' @0x3bb2
        var_seg7_0060 = "And/Or"  ' @0x3bc0
        var_seg7_0060.prop_1f = 660  ' @0x3bd8
        var_seg7_0060.prop_1c = 4  ' @0x3bee
        var_seg7_0060 = "Filter Operator"  ' @0x3bfc
        var_seg7_0060.prop_1f = 1356  ' @0x3c1c
        var_seg7_0060.prop_1c = 5  ' @0x3c32
        var_seg7_0060 = "Filter Expression"  ' @0x3c40
        var_seg7_0060.prop_1f = 1800  ' @0x3c62
        var_seg7_0060.prop_1c = 6  ' @0x3c78
        var_seg7_0060 = "Sort"  ' @0x3c86
        var_seg7_0060.prop_1f = 510  ' @0x3c9c
        var_seg7_0060.prop_1c = 7  ' @0x3cb2
        var_seg7_0060 = "Format"  ' @0x3cc0
        var_seg7_0060.prop_1f = 720  ' @0x3cd8
        var_seg7_0060.prop_1c = 8  ' @0x3cee
        var_seg7_0060 = "Total"  ' @0x3cfc
        var_seg7_0060.prop_1f = 510  ' @0x3d12
        global_0278 = 1  ' @0x3d28
        var_seg7_00ca(1).prop_03 = (var_seg7_00ca((0)).prop_03 + var_seg7_00ca((0)).prop_05)  ' @0x3d30
        var_seg7_02e2.prop_03 = (var_seg7_00ca(1).prop_03 + var_seg7_00ca(1).prop_05)  ' @0x3d5e
        var_seg7_0106.prop_03 = (var_seg7_02e2.prop_03 + var_seg7_02e2.prop_05)  ' @0x3d86
        var_seg7_02e8.prop_03 = (var_seg7_0106.prop_03 + var_seg7_0106.prop_05)  ' @0x3da2
        ctl_4(6).prop_08 = -1  ' @0x3dbe
    End If
End Sub

Sub Form_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_00fa = ""  ' @0x3dde
    var_seg7_0190 = (0)  ' @0x3df0
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    ctl_4(6).prop_08 = (0)  ' @0x3e02
    global_019e = ""  ' @0x3e1a
End Sub

Sub SQLForm_Proc40()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0x424a  ' @0x3e38
    For var_seg7_02f6 = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x3e3e
        var_seg7_0060.prop_1b = local_02f6  ' @0x3e5c
        var_seg7_0060.prop_1c = 2  ' @0x3e6a
        If ((LTrim$(var_seg7_0060) <> "")) Then  ' @0x3e78
            For var_seg7_02fa = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x3e98
                var_seg7_0060.prop_1c = (0)  ' @0x3eb6
                var_seg7_0060.prop_1b = local_02fa  ' @0x3ec4
                If ((var_seg7_0060.prop_27 <> (0))) Then  ' @0x3ed2
                    var_seg7_00a8(local_02fa, 2) = 1  ' @0x3ee6
                End If
            Next var_seg7_02fa  ' @0x3efe
            var_seg7_0060.prop_1b = local_02f6  ' @0x3f0a
            var_seg7_0060.prop_1c = 5  ' @0x3f18
            If ((LTrim$(var_seg7_0060) <> "")) Then  ' @0x3f26
                local_02fe = var_seg7_0060  ' @0x3f46
                var_seg7_0060.prop_1c = 1  ' @0x3f50
                For var_seg7_02fa = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x3f5e
                    var_seg7_0060.prop_1b = local_02fa  ' @0x3f7c
                    If ((InStr(UCase$(local_02fe), UCase$(var_seg7_0060)) <> (0))) Then  ' @0x3f8a
                        var_seg7_00a8(local_02fa, 2) = 1  ' @0x3fb0
                    End If
                Next var_seg7_02fa  ' @0x3fc8
            End If
            GoTo Label_3fee  ' 保留標籤：user_goto_or_exit_unknown；@0x3fd8
        End If
    Next var_seg7_02f6  ' @0x3fe2
    Label_3fee:  ' 保留標籤（結構化證據不足）
    local_0302 = (0)  ' @0x3fee
    local_0306 = (0)  ' @0x3ff8
    For var_seg7_02f6 = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x4002
        var_seg7_0060.prop_1b = local_02f6  ' @0x4020
        var_seg7_0060.prop_1c = 7  ' @0x402e
        If ((LTrim$(var_seg7_0060) <> "")) Then  ' @0x403c
            var_seg7_0060.prop_1c = 1  ' @0x405c
            If ((LTrim$(var_seg7_0060) <> "")) Then  ' @0x406a
                var_seg7_0060.prop_1c = (0)  ' @0x408a
                If ((var_seg7_0060.prop_27 <> (0))) Then  ' @0x4098
                    local_0302 = 1  ' @0x40ac
                End If
                var_seg7_0060.prop_1c = 2  ' @0x40ba
                If ((var_seg7_0060 <> "")) Then  ' @0x40c8
                    local_0306 = 1  ' @0x40e0
                End If
                If (((local_0302 = 1) Or (local_0306 = 1))) Then  ' @0x40ee
                    var_seg7_0060.prop_1c = 7  ' @0x410a
                    var_seg7_00a8(local_02f6, 3) = var_seg7_0060  ' @0x4118
                End If
            End If
        End If
        var_seg7_0060.prop_1c = 8  ' @0x4138
        If ((var_seg7_0060 <> "")) Then  ' @0x4146
            var_seg7_0060.prop_1c = 1  ' @0x415e
            If ((LTrim$(var_seg7_0060) <> "")) Then  ' @0x416c
                var_seg7_0060.prop_1c = (0)  ' @0x418c
                If ((var_seg7_0060.prop_27 <> (0))) Then  ' @0x419a
                    local_0302 = 1  ' @0x41ae
                End If
                var_seg7_0060.prop_1c = 2  ' @0x41bc
                If ((var_seg7_0060 <> "")) Then  ' @0x41ca
                    local_0306 = 1  ' @0x41e2
                End If
                If (((local_0302 = 1) Or (local_0306 = 1))) Then  ' @0x41f0
                    var_seg7_0060.prop_1c = 8  ' @0x420c
                    var_seg7_00a8(local_02f6, 4) = var_seg7_0060  ' @0x421a
                End If
            End If
        End If
    Next var_seg7_02f6  ' @0x423a
    Err = 0  ' @0x4246
    If ((Err <> 0)) Then  ' @0x4252
        MsgBox (Error$(Err) & " groupby"), 0, -1  ' @0x425e
    End If
End Sub

Sub helpsubmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{F1}", 0  ' @0x4296
End Sub

Sub hideSQL_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_013a.prop_09 = (0)  ' @0x42b2
End Sub

Sub Imagebutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_02e2.prop_02 = var_seg7_030c.prop_02  ' @0x42c8
    local_0310 = Timer()  ' @0x42da
    local_0310 = seg4_Proc5(var_seg7_00a0.prop_1b, var_seg7_00a0.prop_1c)  ' @0x42e4；間接呼叫 id2 模板命中 desc=0x640
End Sub

Sub Imagebutton_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_02e2.prop_02 = var_seg7_0320.prop_02  ' @0x430e
End Sub

Sub Imagebutton_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_00fa = "Display image"  ' @0x4328
End Sub

Sub mastermenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_02b2.method_15()  ' @0x434e；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuEdit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x4378
    var_seg7_0128.method_12()  ' @0x437e；method_12 推定 Clear（Tier B 名稱）
    var_seg7_012e.prop_09 = (0)  ' @0x439c
    global_032e.method_15()  ' @0x43aa；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuImaging_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0330 = seg4_Proc5(var_seg7_00a0.prop_1b, var_seg7_00a0.prop_1c)  ' @0x43d4；間接呼叫 id2 模板命中 desc=0x640
End Sub

Sub mnuRefine_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_01a4 = 1)) Then  ' @0x43fe
        MsgBox "Refine is not available when the query is 'cut short'.", 0, -1  ' @0x440c
    End If
End Sub

Sub mnuRegistration_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0336.method_15()  ' @0x4466；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuRunReport_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call Reportbutton_Click()  ' @0x4490
End Sub

Sub mnuSequence_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x4560  ' @0x44a0
    var_seg7_0060.prop_1c = 1  ' @0x44a6
    global_033a.method_15(1)  ' @0x44b4；method_15 推定 Show（Tier B 名稱）
    If ((global_033c = (-1))) Then  ' @0x44d4
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        local_033e = (0)  ' @0x44ee
        local_0342 = SQLForm_Proc3((global_033c - var_seg7_0060.prop_1b))  ' @0x44f8；間接呼叫 id2 模板命中 desc=0xcb0
        Call SQLForm_Proc34()  ' @0x4518
        var_seg7_005a.prop_09 = (0)  ' @0x4520
        var_seg7_0134.prop_09 = (0)  ' @0x452e
        var_seg7_0060.prop_23 = var_seg7_0060.prop_1b  ' @0x453c
        var_seg7_0060.prop_24 = var_seg7_0060.prop_1b  ' @0x454e
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x4568
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub mnuSummary_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call SQLForm_Proc76()  ' @0x457c
End Sub

Sub mnuSupport_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0348.method_15()  ' @0x458c；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuTechInfo_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0350 = ((((((("Application: " & var_seg7_034a) & " ") & var_seg7_034c) & Chr$(13)) & Chr$(10)) & "Registration ") & var_seg7_034e)  ' @0x45b6
    MsgBox local_0350, 64, "TechInfo"  ' @0x4620
End Sub

Sub printreportmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x4720  ' @0x4648
    var_seg7_0212.prop_1a = -1  ' @0x464e
    global_0354 = InputBox("Enter optional report title", "Report", var_seg7_0154)  ' @0x465c
    var_seg7_0212.prop_0b = (((8 Or 0) Or 4) Or 1048576)  ' @0x46a2
    var_seg7_0212.prop_07 = 5  ' @0x46cc
    global_0358.prop_05 = "Arial"  ' @0x46da
    For var_seg7_035a = 1 To var_seg7_0212.prop_18  ' @0x46f4
        Call SQLForm_Proc57()  ' @0x470c
    Next var_seg7_035a  ' @0x4714
End Sub

Sub SQLForm_Proc57()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_0358.prop_06 = 9.6#  ' @0x4736
    global_0358.prop_07 = (0)  ' @0x474c
    global_0358.prop_0f = (-720)  ' @0x475a
    global_0358.prop_0d = (0)  ' @0x476c
    global_0358.prop_0e = (-720)  ' @0x477a
    global_0358.prop_0c = (0)  ' @0x478c
    global_0358.Print var_seg7_0354  ' @0x479a
    global_0358.Print ("Printed: " & Format$(Date(), "short date"))  ' @0x47aa；dispatch id75 Date 推定
    global_0358.Print ""  ' @0x47e6
    global_0358.Print ""  ' @0x47fc
    var_seg7_00a0.prop_1c = (0)  ' @0x4812
    local_035e = (0)  ' @0x4820
    For var_seg7_0362 = 1 To (var_seg7_00a0.prop_17 - 1)  ' @0x482a
        var_seg7_00a0.prop_1b = local_0362  ' @0x4848
        If ((var_seg7_00a0.prop_27 <> (0))) Then  ' @0x4856
            local_035e = 1  ' @0x486a
            GoTo Label_488a  ' 保留標籤：user_goto_or_exit_unknown；@0x4874
        End If
    Next var_seg7_0362  ' @0x487e
    Label_488a:  ' 保留標籤（結構化證據不足）
    array_free_desc(var_seg7_0024)  ' @0x488a
    var_seg7_00a0.prop_1b = (0)  ' @0x4894
    For var_seg7_0362 = (0) To (var_seg7_00a0.prop_18 - 1)  ' @0x48a2
        var_seg7_00a0.prop_1c = local_0362  ' @0x48c0
        If ((local_0362 = (0))) Then  ' @0x48ce
            var_seg7_0024(local_0362, 0) = (0)  ' @0x48de
        Else
            var_seg7_0024(local_0362, 0) = ((var_seg7_0024((local_0362 - 1), 0) + var_seg7_00a0.prop_1f((local_0362 - 1))) + 120)  ' @0x48f8
        End If
        var_seg7_0024(local_0362, 1) = Left$(var_seg7_00a0, 12)  ' @0x493e
        var_seg7_0024(local_0362, 2) = var_seg7_00a0.prop_1f(local_0362)  ' @0x4960
        If ((var_seg7_0024(local_0362, 0) > (global_0358.prop_03 - 1800))) Then  ' @0x497e
            local_0362 = (local_0362 + 1)  ' @0x49a6
            GoTo Label_49cc  ' 保留標籤：user_goto_or_exit_unknown；@0x49b6
        End If
    Next var_seg7_0362  ' @0x49c0
    Label_49cc:  ' 保留標籤（結構化證據不足）
    local_0366 = (local_0362 - 1)  ' @0x49cc
    var_seg7_00a0.prop_1b = (0)  ' @0x49dc
    For var_seg7_0362 = (0) To local_0366  ' @0x49ea
        var_seg7_00a0.prop_1c = local_0362  ' @0x49fe
        If ((local_0362 > (0))) Then  ' @0x4a0c
            If ((var_seg7_00a0.prop_20(local_0362) = 1)) Then  ' @0x4a1c
                If ((Val(var_seg7_0024((local_0362 + 1), 0)) > 0#)) Then  ' @0x4a36
                    global_0358.prop_0c = ((var_seg7_0024((local_0362 + 1), 0) - global_0358.TextWidth(var_seg7_0024(local_0362, 1))) - 120)  ' @0x4a5a
                Else
                    global_0358.prop_0c = (((var_seg7_0024(local_0362, 0) + var_seg7_0024(local_0362, 2)) + 120) - global_0358.TextWidth(var_seg7_0024(local_0362, 1)))  ' @0x4aa6
                End If
            Else
                global_0358.prop_0c = var_seg7_0024(local_0362, 0)  ' @0x4b00
            End If
        End If
        global_0358.Print var_seg7_0024(local_0362, 1)  ' @0x4b20
        global_0358.Print
    Next var_seg7_0362  ' @0x4b3c
    global_0358.Print ""  ' @0x4b48
    global_0358.Line ((global_0358.prop_03 - 1800), 0#)  ' @0x4b5e
    global_0358.Print ""  ' @0x4b82
    For var_seg7_0362 = 1 To (var_seg7_00a0.prop_17 - 1)  ' @0x4b98
        var_seg7_00a0.prop_1b = local_0362  ' @0x4bb6
        var_seg7_00a0.prop_1c = (0)  ' @0x4bc4
        If (((local_035e = 1) And (var_seg7_00a0.prop_27 = (0)))) Then  ' @0x4bd2
            GoTo Label_4ddc  ' 空 Then 本體（原 GoTo join）
        Else
            For var_seg7_036a = (0) To local_0366  ' @0x4bf8
                var_seg7_00a0.prop_1c = local_036a  ' @0x4c0c
                If ((var_seg7_00a0.prop_20(local_036a) = 1)) Then  ' @0x4c1a
                    If ((Val(var_seg7_0024((local_036a + 1), 0)) > 0#)) Then  ' @0x4c34
                        global_0358.prop_0c = ((var_seg7_0024((local_036a + 1), 0) - global_0358.TextWidth(var_seg7_00a0)) - 120)  ' @0x4c58
                    Else
                        global_0358.prop_0c = (((var_seg7_0024(local_036a, 0) + var_seg7_0024(local_036a, 2)) + 120) - global_0358.TextWidth(var_seg7_00a0))  ' @0x4c9a
                    End If
                Else
                    global_0358.prop_0c = var_seg7_0024(local_036a, 0)  ' @0x4cea
                End If
                local_036e = var_seg7_00a0  ' @0x4d06
                If ((global_0358.TextWidth(local_036e) >= (var_seg7_0024(local_036a, 2) - 12))) Then  ' @0x4d10
                    Do Until ((global_0358.TextWidth(local_036e) < (var_seg7_0024(local_036a, 2) - 12)))  ' @0x4d44；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
                        local_036e = Left$(local_036e, (Len(local_036e) - 1))  ' @0x4d78
                    Loop  ' @0x4d9a
                End If
                global_0358.Print local_036e  ' @0x4da4
                global_0358.Print
            Next var_seg7_036a  ' @0x4db6
            global_0358.Print ""  ' @0x4dc2
        End If
        Label_4ddc:  ' 保留標籤（結構化證據不足）
        If ((global_0358.prop_0d > (global_0358.prop_04 - 2160))) Then  ' @0x4ddc
            global_0358.method_18()  ' @0x4dfe
            global_0358.prop_0f = (-720)  ' @0x4e1c
            global_0358.prop_0d = (0)  ' @0x4e2e
            global_0358.Print ("Page " & global_0358.prop_19)  ' @0x4e3c
            For var_seg7_036a = (0) To local_0366  ' @0x4e62
                If ((local_036a > (0))) Then  ' @0x4e76
                    If ((var_seg7_00a0.prop_20(local_036a) = 1)) Then  ' @0x4e86
                        global_0358.prop_0c = (var_seg7_0024((local_036a + 1), 0) - global_0358.TextWidth(var_seg7_0024(local_036a, 1)))  ' @0x4ea0
                    Else
                        global_0358.prop_0c = var_seg7_0024(local_036a, 0)  ' @0x4ee4
                    End If
                End If
                global_0358.Print var_seg7_0024(local_036a, 1)  ' @0x4f04
                global_0358.Print
            Next var_seg7_036a  ' @0x4f20
            global_0358.Print ""  ' @0x4f2c
            global_0358.Line ((global_0358.prop_03 - 1800), 0#)  ' @0x4f42
            global_0358.Print ""  ' @0x4f66
        End If
    Next var_seg7_0362  ' @0x4f80
    global_0358.method_17()  ' @0x4f8c；method_17 推定 PrintForm（Tier B 名稱）
End Sub

Sub SQLForm_Proc58()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_0358.prop_06 = 9.6#  ' @0x4fb2
    global_0358.prop_07 = (0)  ' @0x4fc8
    global_0358.prop_0f = (-720)  ' @0x4fd6
    global_0358.prop_0d = (0)  ' @0x4fe8
    global_0358.prop_0e = (-1200)  ' @0x4ff6
    global_0358.prop_0c = (0)  ' @0x5008
    global_0358.Print var_seg7_0354  ' @0x5016
    global_0358.Print ("Printed: " & Format$(Date(), "short date"))  ' @0x5026；dispatch id75 Date 推定
    global_0358.Print ""  ' @0x5062
    global_0358.Print ""  ' @0x5078
    var_seg7_00a0.prop_1c = (0)  ' @0x508e
    local_0372 = (0)  ' @0x509c
    For var_seg7_0376 = 1 To (var_seg7_00a0.prop_17 - 1)  ' @0x50a6
        var_seg7_00a0.prop_1b = local_0376  ' @0x50c4
        If ((var_seg7_00a0.prop_27 <> (0))) Then  ' @0x50d2
            local_0372 = 1  ' @0x50e6
            GoTo Label_5106  ' 保留標籤：user_goto_or_exit_unknown；@0x50f0
        End If
    Next var_seg7_0376  ' @0x50fa
    Label_5106:  ' 保留標籤（結構化證據不足）
    array_free_desc(var_seg7_0024)  ' @0x5106
    var_seg7_00a0.prop_1b = (0)  ' @0x5110
    For var_seg7_0376 = (0) To (var_seg7_00a0.prop_18 - 1)  ' @0x511e
        var_seg7_00a0.prop_1c = local_0376  ' @0x513c
        var_seg7_0024(local_0376, 1) = Left$(var_seg7_00a0, 18)  ' @0x514a
    Next var_seg7_0376  ' @0x516c
    global_0358.Print ""  ' @0x5178
    global_0358.Line ((global_0358.prop_03 - 1800), 0#)  ' @0x518e
    global_0358.Print ""  ' @0x51b2
    global_0358.Print ""  ' @0x51c8
    For var_seg7_0376 = 1 To (var_seg7_00a0.prop_17 - 2)  ' @0x51de
        var_seg7_00a0.prop_1c = (0)  ' @0x51fc
        var_seg7_00a0.prop_1b = local_0376  ' @0x520a
        If (((local_0372 = 1) And (var_seg7_00a0.prop_27 = (0)))) Then  ' @0x5218
            GoTo Label_541c  ' 空 Then 本體（原 GoTo join）
        Else
            For var_seg7_037a = (0) To (var_seg7_00a0.prop_18 - 1)  ' @0x523e
                global_0358.prop_0e = (-1440)  ' @0x525c
                global_0358.prop_0c = (0)  ' @0x526e
                var_seg7_00a0.prop_1c = local_037a  ' @0x527c
                global_0358.Print var_seg7_0024(local_037a, 1)  ' @0x528a
                global_0358.Print
                global_0358.prop_0e = (-3600)  ' @0x52a6
                global_0358.prop_0c = (0)  ' @0x52b8
                var_seg7_00a0.prop_1c = local_037a  ' @0x52c6
                local_037e = var_seg7_00a0  ' @0x52d4
                Do Until ((local_037e = ""))  ' @0x52de；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
                    local_0382 = InStr(local_037e, Chr$(32))  ' @0x52f6
                    If ((local_0382 = (0))) Then  ' @0x530a
                        local_0386 = local_037e  ' @0x531a
                        local_037e = ""  ' @0x5324
                    Else
                        local_0386 = Left$(local_037e, local_0382)  ' @0x533c
                        local_037e = Mid$(local_037e, (local_0382 + 1))  ' @0x5354
                    End If
                    If (((global_0358.prop_0c + global_0358.TextWidth(local_0386)) > (global_0358.prop_03 - 4500))) Then  ' @0x5376
                        global_0358.Print ""  ' @0x53ae
                    End If
                    global_0358.Print local_0386  ' @0x53c8
                    global_0358.Print
                Loop  ' @0x53da
                global_0358.Print ""  ' @0x53e0
            Next var_seg7_037a  ' @0x53f6
            global_0358.Print ""  ' @0x5402
        End If
        Label_541c:  ' 保留標籤（結構化證據不足）
        If ((global_0358.prop_0d > (global_0358.prop_04 - 1800))) Then  ' @0x541c
            global_0358.method_18()  ' @0x543e
            global_0358.prop_0f = (-720)  ' @0x545c
            global_0358.prop_0d = (0)  ' @0x546e
            global_0358.Print ("Page " & global_0358.prop_19)  ' @0x547c
            global_0358.Line ((global_0358.prop_03 - 1800), 0#)  ' @0x54a2
            global_0358.Print ""  ' @0x54c6
            global_0358.Print ""  ' @0x54dc
        End If
    Next var_seg7_0376  ' @0x54f6
    global_0358.method_17()  ' @0x5502；method_17 推定 PrintForm（Tier B 名稱）
End Sub

Sub printverticalmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x5600  ' @0x5528
    var_seg7_0212.prop_1a = -1  ' @0x552e
    global_0354 = InputBox("Enter optional report title", "Report", var_seg7_0154)  ' @0x553c
    var_seg7_0212.prop_0b = (((8 Or 0) Or 4) Or 1048576)  ' @0x5582
    var_seg7_0212.prop_07 = 5  ' @0x55ac
    global_0358.prop_05 = "Arial"  ' @0x55ba
    For var_seg7_038a = 1 To var_seg7_0212.prop_18  ' @0x55d4
        Call SQLForm_Proc58()  ' @0x55ec
    Next var_seg7_038a  ' @0x55f4
End Sub

Function SQLForm_Proc60() As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x5616
    For var_seg7_0392 = (0) To UBound(var_seg7_00a8)  ' @0x561c
        If ((var_seg7_00a8(local_0392, 3) <> "")) Then  ' @0x5636
            var_seg7_00a0.prop_1c = (var_seg7_00a8(local_0392, 1) - 1)  ' @0x5658
            For var_seg7_0396 = 1 To (var_seg7_00a0.prop_17 - 2)  ' @0x5676
                var_seg7_00a0.prop_1b = local_0396  ' @0x5694
                var_seg7_00a0 = Format$(var_seg7_00a0, var_seg7_00a8(local_0392, 3))  ' @0x56a2
            Next var_seg7_0396  ' @0x56c0
        End If
    Next var_seg7_0392  ' @0x56d0
End Function

Sub Reportbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x57d8  ' @0x56e4
    global_019e = ""  ' @0x56ea
    local_039a = Timer()  ' @0x5700
    var_seg7_02e8.prop_02 = var_seg7_03a0.prop_02  ' @0x570a
    var_seg7_0128.method_12()  ' @0x571c；method_12 推定 Clear（Tier B 名稱）
    var_seg7_012e.prop_09 = (0)  ' @0x573a
    If ((SQLForm_Proc73(1) = "error")) Then  ' @0x5748；間接呼叫 id2 模板命中 desc=0x1c38
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        var_seg7_013a.prop_09 = (0)  ' @0x5774
        global_014e.method_26(global_015c.ctl_5)  ' @0x5782；method id 原始編碼 0xc01a
        Call SQLForm_Proc17()  ' @0x57b4
        var_seg7_0140.prop_05 = -1  ' @0x57bc
        var_seg7_0146.prop_05 = -1  ' @0x57ca
        If ((Err <> 0)) Then  ' @0x57e0
            If ((Err <> 30010)) Then  ' @0x57ec
                If ((Err = 3096)) Then  ' @0x57fa
                    MsgBox "Summary (aggregate) functions not permitted in the Filter expression", 0, -1  ' @0x5808
                Else
                    MsgBox ((("SQL Statment not complete.  Review all fields." & Chr$(13)) & Chr$(10)) & Error$(Err)), 0, -1  ' @0x5864
                End If
            End If
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Reportbutton_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_02e8.prop_02 = var_seg7_03ae.prop_02  ' @0x58dc
End Sub

Sub Reportbutton_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_00fa = "Run report"  ' @0x58f6
End Sub

Sub Reportgrid_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_03ba = var_seg7_00a0.prop_1b  ' @0x591a
    local_03be = global_019a.prop_10(var_seg7_00a0.prop_1c).prop_03  ' @0x5928
    If ((local_03be = 12)) = False Then GoTo @0x5968  ' 保留標籤：target_mid_stmt；@0x5944
    MsgBox var_seg7_00a0, 0, -1  ' @0x5956
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x5964
    If ((local_03be = 10)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    If ((((Len(var_seg7_00a0) / 18) * 1440) > var_seg7_00a0.prop_1f(var_seg7_00a0.prop_1c))) Then  ' @0x5978
        MsgBox var_seg7_00a0, 0, -1  ' @0x59b0
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Reportgrid_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_00a0.prop_1c = (0)  ' @0x59ce
    If ((var_seg7_00a0.prop_27 = (0))) Then  ' @0x59dc
        var_seg7_00a0.prop_27 = var_seg7_0066.prop_02  ' @0x59f0
    Else
        var_seg7_00a0.prop_27 = LoadPicture(frame_space)  ' @0x5a08
    End If
End Sub

Sub Reportgrid_KeyUp(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 7）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_03c2 = 46)) Then  ' @0x5a2e
        var_seg7_00a0.prop_1c = (0)  ' @0x5a3e
        var_seg7_00a0.prop_27 = LoadPicture(frame_space)  ' @0x5a4c
    End If
End Sub

Sub Reportgrid_MouseUp(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 11）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_03c6 = 2)) Then  ' @0x5a72
        Call SQLForm_Proc76()  ' @0x5a80
    End If
End Sub

Sub SQLForm_Proc68()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x5a94
    If ((var_seg7_00a0.prop_17 < 10)) Then  ' @0x5a9a
        local_03ce = (var_seg7_00a0.prop_17 - 1)  ' @0x5aae
    Else
        local_03ce = 10  ' @0x5aca
    End If
    For var_seg7_03d0 = (0) To (var_seg7_00a0.prop_18 - 1)  ' @0x5ad6
        var_seg7_00a0.prop_1c = local_03d0  ' @0x5af4
        local_03d4 = (0)  ' @0x5b02
        For var_seg7_03d8 = (0) To local_03ce  ' @0x5b0c
            var_seg7_00a0.prop_1b = local_03d8  ' @0x5b22
            local_03dc = global_015c.TextWidth(var_seg7_00a0)  ' @0x5b30
            If ((local_03dc > local_03d4)) Then  ' @0x5b4a
                local_03d4 = local_03dc  ' @0x5b5a
            End If
        Next var_seg7_03d8  ' @0x5b68
        var_seg7_00a0.prop_1f = (local_03d4 + 180)  ' @0x5b74
    Next var_seg7_03d0  ' @0x5b90
End Sub

Sub SQLForm_Proc69()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x5ba4
    var_seg7_0134 = ""  ' @0x5baa
    var_seg7_0134.prop_09 = (0)  ' @0x5bbc
    var_seg7_005a = ""  ' @0x5bca
    var_seg7_005a.prop_09 = (0)  ' @0x5bdc
    var_seg7_0060.prop_17 = 2  ' @0x5bea
    LoadPicture(frame_space)  ' partial @0x5bf8；堆疊殘留 4 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    global_014e.prop_06  ' @0x5c14
    var_seg7_0001.prop_07  ' partial @0x5c24；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    For var_seg7_03e0 = 1 To global_0158.prop_00  ' @0x5c3a
        var_seg7_0060.prop_1c = 1  ' @0x5c52
        local_03e4 = UCase$(var_seg7_0001.prop_04)  ' @0x5c60
        var_seg7_0060.method_2((("" & Chr$(9)) & local_03e4))  ' @0x5c82；method_2 推定 AddItem（Tier B 名稱）
        var_seg7_0060.prop_1c = (0)  ' @0x5cc0
        var_seg7_0060.prop_1b = (local_03e0 + 1)  ' @0x5cce
        var_seg7_0060.prop_27 = var_seg7_0066.prop_02  ' @0x5ce2
    Next var_seg7_03e0  ' @0x5cf4
    local_03e8 = local_03e0  ' @0x5d00
    var_seg7_0060.method_2("")  ' @0x5d0a；method_2 推定 AddItem（Tier B 名稱）
    var_seg7_0060.prop_1b = (var_seg7_0060.prop_17 - 1)  ' @0x5d36
    var_seg7_0060.prop_1c = 1  ' @0x5d4e
    var_seg7_0060.prop_27 = var_seg7_006c.prop_02  ' @0x5d5c
    var_seg7_0060.method_3(1)  ' @0x5d6e；method_3 推定 RemoveItem（Tier B 名稱）
    local_03ec = (0)  ' @0x5d8e
End Sub

Sub runSQL_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x5e28  ' @0x5da0
    var_seg7_012e.prop_09 = (0)  ' @0x5da6
    var_seg7_0128.method_12()  ' @0x5db4；method_12 推定 Clear（Tier B 名稱）
    var_seg7_013a.prop_09 = (0)  ' @0x5dd2
    global_014e.method_26(global_015c.ctl_5)  ' @0x5de0；method id 原始編碼 0xc01a
    Call SQLForm_Proc17()  ' @0x5e12
    var_seg7_013a.prop_09 = (0)  ' @0x5e1a
    If ((Err <> 0)) Then  ' @0x5e30
        MsgBox Error$(Err), 0, -1  ' @0x5e3c
    End If
End Sub

Sub Sortlist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg7_012e = "(none)")) Then  ' @0x5e5e
        var_seg7_012e.prop_09 = (0)  ' @0x5e7c
    ElseIf ((Left$(var_seg7_012e, 4) = "Dupl")) Then  ' @0x5e94
        MsgBox "Duplicate field names cannot be processed.  Exclude the duplicate field and rerun the SQL.", 0, -1  ' @0x5ebc
    Else
        local_03f0 = ((("[" & LTrim$(Left$(var_seg7_012e, (Len(var_seg7_012e) - 4)))) & "] ") & Right$(var_seg7_012e, 4))  ' @0x5f32
        global_019a.prop_0c = local_03f0  ' @0x5f8e
        global_019a.method_26()  ' @0x5f9c；method id 原始編碼 0xc01a
        var_seg7_012e.prop_09 = (0)  ' @0x5fc4
        Call SQLForm_Proc17()  ' @0x5fd2
    End If
End Sub

Sub sortmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_0128.method_12()  ' @0x5fe2；method_12 推定 Clear（Tier B 名稱）
    var_seg7_012e.method_12()  ' @0x6000；method_12 推定 Clear（Tier B 名稱）
    For var_seg7_03f4 = (0) To (var_seg7_00a0.prop_18 - 1)  ' @0x601e
        local_03f8 = var_seg7_0001.prop_04  ' @0x603c
        local_03fc = InStr(local_03f8, ".")  ' @0x6050
        If ((local_03fc = (0))) Then  ' @0x6068
            var_seg7_012e.method_2((local_03f8 & " ASC "))  ' @0x6078；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_012e.method_2((local_03f8 & " DESC"))  ' @0x60b2；method_2 推定 AddItem（Tier B 名稱）
        Else
            var_seg7_012e.method_2(("Dupl " & local_03f8))  ' @0x60f2；method_2 推定 AddItem（Tier B 名稱）
        End If
    Next var_seg7_03f4  ' @0x6130
    var_seg7_012e.method_2("(none)")  ' @0x613c；method_2 推定 AddItem（Tier B 名稱）
    var_seg7_012e.prop_09 = -1  ' @0x616e
End Sub

Function SQLForm_Proc73(ByVal arg1 As Integer) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x77ba  ' @0x6184
    global_01a4 = 0  ' @0x618a
    var_seg7_0134.prop_09 = (0)  ' @0x6192
    var_seg7_0128.prop_09 = (0)  ' @0x61a0
    var_seg7_005a.prop_09 = (0)  ' @0x61ae
    var_seg7_0060.prop_25 = (0)  ' @0x61bc
    var_seg7_0060.prop_26 = (0)  ' @0x61ca
    var_seg7_00a8(current_flag, var_seg7_0060.prop_17, current_flag, 4)  ' @0x61d8
    var_seg7_0190 = 11  ' @0x61f2
    Call SQLForm_Proc40()  ' @0x61fe
    If ((local_0408 = 1)) Then  ' @0x6206
        local_0400 = "error"  ' @0x6216
        local_0408 = (0)  ' @0x622c
        var_seg7_0190 = (0)  ' @0x6236
    Else
        For var_seg7_040c = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x624a
            var_seg7_0060.prop_1b = local_040c  ' @0x6268
            var_seg7_0060.prop_1c = 5  ' @0x6276
            If ((var_seg7_0060 = "")) Then  ' @0x6284
                var_seg7_0060.prop_1c = 4  ' @0x629c
                If (((var_seg7_0060 = "IS NULL") Or (var_seg7_0060 = "IS NOT NULL"))) Then  ' @0x62aa
                    GoTo Label_6326  ' 空 Then 本體（原 GoTo join）
                Else
                    var_seg7_0060 = ""  ' @0x62ec
                    var_seg7_0060.prop_1c = 3  ' @0x62fe
                    var_seg7_0060 = ""  ' @0x630c
                End If
            End If
        Next var_seg7_040c  ' @0x6326
        Call SQLForm_Proc34()  ' @0x6332
        var_seg7_013a = ""  ' @0x633a
        If ((local_0404 = 1)) = False Then GoTo Label_6adc  ' 保留標籤：crossing_then_to_else；@0x634c
        local_0410 = (("SELECT" & Chr$(13)) & Chr$(10))  ' @0x635a
        For var_seg7_040c = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x6384
            global_00b6 = ""  ' @0x63a2
            var_seg7_0060.prop_1b = local_040c  ' @0x63b4
            var_seg7_0060.prop_1c = 7  ' @0x63c2
            If ((var_seg7_0060 <> "")) Then  ' @0x63d0
                global_00b6 = ((Chr$(34) & var_seg7_0060) & Chr$(34))  ' @0x63e8
            End If
            var_seg7_0060.prop_1c = 1  ' @0x640a
            local_0414 = LTrim$(var_seg7_0060)  ' @0x6418
            If ((InStr(UCase$(local_0414), "FORMAT") <> (0))) Then  ' @0x642a
                global_00b6 = ""  ' @0x6456
            End If
            var_seg7_0060.prop_1c = (0)  ' @0x646c
            local_0418 = local_0414  ' @0x647a
            If (((var_seg7_0060.prop_27 <> (0)) And (local_0414 <> ""))) Then  ' @0x6484
                var_seg7_0060.prop_1c = 1  ' @0x64ac
                If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x64ba
                    local_041c = (("[" & local_0418) & "]")  ' @0x64ce
                    local_0410 = (((((local_0410 & Chr$(9)) & local_041c) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x64f4
                    local_0406 = (local_0406 + 1)  ' @0x6528
                    var_seg7_00a8(local_040c, 1) = local_0406  ' @0x6536
                ElseIf ((LTrim$(local_0414) <> "")) Then  ' @0x6552
                    local_0420 = InStr(UCase$(local_0414), " AS ")  ' @0x6572
                    If ((local_0420 <> (0))) Then  ' @0x6596
                        local_0424 = Mid$(local_0414, (local_0420 + 4))  ' @0x65a8
                        local_0414 = Left$(local_0414, (local_0420 - 1))  ' @0x65c8
                    Else
                        local_0424 = ("CALC" & local_040c)  ' @0x65ee
                    End If
                    local_0410 = (((((((local_0410 & Chr$(9)) & local_0414) & " AS ") & local_0424) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x660e
                    local_0406 = (local_0406 + 1)  ' @0x665a
                    var_seg7_00a8(local_040c, 1) = local_0406  ' @0x6668
                End If
            End If
            var_seg7_0060.prop_1c = 2  ' @0x668a
            If (((var_seg7_0060 <> "") And (local_0414 <> ""))) Then  ' @0x6698
                If ((var_seg7_0060 = "Sum")) = False Then GoTo @0x66f8  ' 保留標籤：target_mid_stmt；@0x66c4
                local_0428 = "Sum_"  ' @0x66de
                GoTo Label_67ca  ' 保留標籤：branch_semantics_unverified；@0x66f4
                If ((var_seg7_0060 = "Max")) = False Then GoTo @0x672c  ' 保留標籤：unreachable_part
                local_0428 = "Max_"  ' @0x6712
                GoTo Label_67ca  ' 保留標籤：branch_semantics_unverified；@0x6728
                If ((var_seg7_0060 = "Min")) = False Then GoTo @0x6760  ' 保留標籤：unreachable_part
                local_0428 = "Min_"  ' @0x6746
                GoTo Label_67ca  ' 保留標籤：branch_semantics_unverified；@0x675c
                If ((var_seg7_0060 = "Count")) = False Then GoTo @0x6796  ' 保留標籤：unreachable_part
                local_0428 = "Cnt_"  ' @0x677c
                GoTo Label_67ca  ' 保留標籤：branch_semantics_unverified；@0x6792
                If ((var_seg7_0060 = "Avg")) = False Then GoTo Label_67ca  ' 保留標籤：unreachable_part
                local_0428 = "Avg_"  ' @0x67b0
                Label_67ca:  ' 保留標籤（結構化證據不足）
                var_seg7_0060.prop_1c = 1  ' @0x67ca
                If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x67d8
                    var_seg7_0060.prop_1c = 2  ' @0x67ec
                    local_042c = (((var_seg7_0060 & "([") & local_0418) & "])")  ' @0x67fa
                    local_0410 = ((((((((local_0410 & Chr$(9)) & local_042c) & " AS ") & local_0428) & Left$(local_0418, 6)) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x682a
                    local_0406 = (local_0406 + 1)  ' @0x6888
                    var_seg7_00a8(local_040c, 1) = local_0406  ' @0x6896
                Else
                    var_seg7_0060.prop_1c = 1  ' @0x68b2
                    local_0420 = InStr(UCase$(var_seg7_0060), " AS ")  ' @0x68c0
                    If ((local_0420 = (0))) Then  ' @0x68e4
                        local_0430 = var_seg7_0060  ' @0x68f4
                        local_0424 = ((local_0428 & "Calc") & local_040c)  ' @0x68fe
                    Else
                        local_0430 = Left$(var_seg7_0060, (local_0420 - 1))  ' @0x6926
                        local_0424 = (local_0428 & LTrim$(Mid$(var_seg7_0060, (local_0420 + 4))))  ' @0x6944
                    End If
                    var_seg7_0060.prop_1c = 2  ' @0x6974
                    local_042c = (((var_seg7_0060 & "(") & local_0430) & ")")  ' @0x6982
                    local_0410 = (((((((local_0410 & Chr$(9)) & local_042c) & " AS ") & local_0424) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x69ae
                    local_0406 = (local_0406 + 1)  ' @0x69fa
                    var_seg7_00a8(local_040c, 1) = local_0406  ' @0x6a08
                End If
            End If
        Next var_seg7_040c  ' @0x6a26
        local_0410 = ((Left$(local_0410, (Len(local_0410) - 3)) & Chr$(13)) & Chr$(10))  ' @0x6a32
        If ((Len(local_0410) < 8)) = False Then GoTo Label_6adc  ' 保留標籤：external_entry_into_body；@0x6a66
        MsgBox "You must select at least ONE field.", 0, -1  ' @0x6a7a
        var_seg7_0190 = (0)  ' @0x6aae
        local_0400 = "error"  ' @0x6ab8
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x6ace
        Label_6adc:  ' 保留標籤（結構化證據不足）
        For var_seg7_040c = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x6adc
            var_seg7_0060.prop_1b = local_040c  ' @0x6afa
            var_seg7_0060.prop_1c = 4  ' @0x6b08
            local_0434 = var_seg7_0060  ' @0x6b16
            var_seg7_0060.prop_1c = 5  ' @0x6b20
            local_0438 = LTrim$(var_seg7_0060)  ' @0x6b2e
            var_seg7_0060.prop_1c = 2  ' @0x6b40
            local_043c = var_seg7_0060  ' @0x6b4e
            var_seg7_0060.prop_1c = 1  ' @0x6b58
            local_0414 = var_seg7_0060  ' @0x6b66
            If (((local_0434 <> "") And (local_0414 <> ""))) Then  ' @0x6b70
                var_seg7_0060.prop_1c = 3  ' @0x6b9c
                local_0440 = (UCase$(var_seg7_0060) & " ")  ' @0x6baa
                var_seg7_0060.prop_1c = 1  ' @0x6bca
                If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x6bd8
                    local_0418 = (("[" & local_0414) & "] ")  ' @0x6bec
                    var_seg7_0001.prop_07  ' partial @0x6c14；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
                    local_0444 = var_seg7_0001.prop_03  ' @0x6c2a
                Else
                    local_0420 = InStr(UCase$(local_0414), " AS ")  ' @0x6c44
                    If ((local_0420 > (0))) Then  ' @0x6c68
                        local_0418 = (Left$(local_0414, (local_0420 - 1)) & " ")  ' @0x6c78
                    Else
                        local_0418 = (local_0414 & " ")  ' @0x6caa
                    End If
                    local_0444 = 99  ' @0x6cc6
                End If
                If ((local_043c = "Count")) Then  ' @0x6cd6
                    local_0444 = 6  ' @0x6cf2
                End If
                local_044a = seg5_Proc5(local_0438, local_0434, local_0444)  ' @0x6d00；間接呼叫 id2 模板命中 desc=0x808
                If ((local_044a = "error")) Then  ' @0x6d2a
                    var_seg7_0190 = (0)  ' @0x6d46
                    local_0400 = "error"  ' @0x6d50
                    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x6d66
                End If
                If ((((local_0434 <> "") And (local_0438 <> "")) And (local_043c <> ""))) Then  ' @0x6d70
                    If ((local_044e = "")) Then  ' @0x6db0
                        local_044e = ((((Chr$(9) & local_042c) & local_044a) & Chr$(13)) & Chr$(10))  ' @0x6dc8
                    Else
                        local_044e = ((((((local_044e & Chr$(9)) & local_0440) & local_042c) & local_044a) & Chr$(13)) & Chr$(10))  ' @0x6df8
                    End If
                Else
                    local_0452 = ((((((local_0452 & Chr$(9)) & local_0440) & local_0418) & local_044a) & Chr$(13)) & Chr$(10))  ' @0x6e38
                End If
            End If
        Next var_seg7_040c  ' @0x6e76
        For var_seg7_040c = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x6e82
            var_seg7_0060.prop_1b = local_040c  ' @0x6ea0
            var_seg7_0060.prop_1c = 1  ' @0x6eae
            local_0414 = var_seg7_0060  ' @0x6ebc
            If (((var_seg7_00a8(local_040c, 2) = 1) And (local_0414 <> ""))) Then  ' @0x6ec6
                If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x6ef4
                    local_0418 = var_seg7_0060  ' @0x6f08
                    local_0456 = (((((((local_0456 & Chr$(9)) & "[") & local_0418) & "]") & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x6f12
                Else
                    local_0420 = InStr(UCase$(var_seg7_0060), " AS ")  ' @0x6f68
                    If ((local_0420 = (0))) Then  ' @0x6f8c
                        local_0430 = var_seg7_0060  ' @0x6f9c
                    Else
                        local_0430 = Left$(var_seg7_0060, (local_0420 - 1))  ' @0x6fac
                    End If
                    local_0456 = (((((local_0456 & Chr$(9)) & local_0430) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x6fce
                End If
            End If
        Next var_seg7_040c  ' @0x700a
        For var_seg7_040c = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x7016
            var_seg7_0060.prop_1b = local_040c  ' @0x7034
            var_seg7_0060.prop_1c = 6  ' @0x7042
            local_045a = var_seg7_0060  ' @0x7050
            var_seg7_0060.prop_1c = 1  ' @0x705a
            local_0414 = var_seg7_0060  ' @0x7068
            If (((local_045a <> "") And (local_0414 <> ""))) Then  ' @0x7072
                local_0418 = var_seg7_0060  ' @0x709e
                var_seg7_0060.prop_1c = 2  ' @0x70a8
                If ((var_seg7_0060 <> "")) Then  ' @0x70b6
                    local_0428 = var_seg7_0060  ' @0x70ce
                    var_seg7_0060.prop_1c = 1  ' @0x70d8
                    If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x70e6
                        local_045e = (((local_0428 & "([") & local_0418) & "])")  ' @0x70fa
                        local_0462 = (((((((local_0462 & Chr$(9)) & local_045e) & " ") & local_045a) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x712a
                    Else
                        var_seg7_0060.prop_1c = 1  ' @0x7178
                        local_0420 = InStr(UCase$(var_seg7_0060), " AS ")  ' @0x7186
                        If ((local_0420 = (0))) Then  ' @0x71aa
                            local_0430 = var_seg7_0060  ' @0x71ba
                        Else
                            local_0430 = Left$(var_seg7_0060, (local_0420 - 1))  ' @0x71ca
                        End If
                        local_0462 = (((((((((local_0462 & Chr$(9)) & local_0428) & "(") & local_0430) & ") ") & local_045a) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x71ec
                    End If
                Else
                    var_seg7_0060.prop_1c = (0)  ' @0x7254
                    If ((var_seg7_0060.prop_27 <> (0))) Then  ' @0x7262
                        var_seg7_0060.prop_1c = 1  ' @0x7276
                        If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x7284
                            local_0462 = ((((((((local_0462 & Chr$(9)) & "[") & local_0418) & "] ") & local_045a) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x7298
                        Else
                            var_seg7_0060.prop_1c = 1  ' @0x72f6
                            local_0420 = InStr(UCase$(var_seg7_0060), " AS ")  ' @0x7304
                            If ((local_0420 = (0))) Then  ' @0x7328
                                local_0430 = var_seg7_0060  ' @0x7338
                            Else
                                local_0430 = Left$(var_seg7_0060, (local_0420 - 1))  ' @0x7348
                            End If
                            local_0462 = (((((((local_0462 & Chr$(9)) & local_0430) & " ") & local_045a) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x736a
                        End If
                    End If
                End If
            End If
        Next var_seg7_040c  ' @0x73c2
        local_0466 = (("[" & var_seg7_0154) & "],")  ' @0x73ce
        local_0466 = ((Left$(local_0466, (Len(local_0466) - 1)) & Chr$(13)) & Chr$(10))  ' @0x73f6
        If ((local_0404 = 1)) Then  ' @0x742a
            local_046a = local_0410  ' @0x7438
        End If
        local_046a = (((local_046a & "FROM") & Chr$(13)) & Chr$(10))  ' @0x7446
        local_046a = ((local_046a & Chr$(9)) & local_0466)  ' @0x7474
        If ((Len(local_0452) < 3)) Then  ' @0x748c
            If ((InStr(local_0410, ",") = (0))) Then  ' @0x74a0
                local_046e = InStr(local_0410, "[")  ' @0x74be
                local_0472 = InStr(local_0410, "]")  ' @0x74d6
                If (((local_046e > (0)) And (local_0472 > (0)))) Then  ' @0x74ee
                    local_0452 = ((Chr$(9) & Mid$(local_0410, local_046e, ((local_0472 - local_046e) + 1))) & " Is not null")  ' @0x750a
                End If
            End If
        End If
        If ((Len(local_0452) > 2)) Then  ' @0x7562
            local_046a = (((local_046a & "WHERE") & Chr$(13)) & Chr$(10))  ' @0x7576
            If ((LTrim$(local_0452) <> "")) Then  ' @0x75a4
                local_046a = (local_046a & local_0452)  ' @0x75c4
            End If
        End If
        If ((local_0404 = 1)) Then  ' @0x75dc
            local_0476 = ""  ' @0x75ea
            If ((Len(local_0456) > 2)) Then  ' @0x75fc
                local_046a = (((local_046a & "GROUP BY") & Chr$(13)) & Chr$(10))  ' @0x7610
                local_0456 = ((Left$(local_0456, (Len(local_0456) - 3)) & Chr$(13)) & Chr$(10))  ' @0x7642
                local_046a = (local_046a & local_0456)  ' @0x7676
            End If
            If ((Len(local_044e) > 2)) Then  ' @0x768a
                local_046a = (((local_046a & "HAVING") & Chr$(13)) & Chr$(10))  ' @0x769e
                local_044e = ((Left$(local_044e, (Len(local_044e) - 2)) & Chr$(13)) & Chr$(10))  ' @0x76ce
                local_046a = (local_046a & local_044e)  ' @0x7702
            End If
            If ((Len(local_0462) > 2)) Then  ' @0x7716
                local_046a = (((local_046a & "ORDER BY") & Chr$(13)) & Chr$(10))  ' @0x772a
                local_0462 = ((Left$(local_0462, (Len(local_0462) - 3)) & Chr$(13)) & Chr$(10))  ' @0x775c
                local_046a = (local_046a & local_0462)  ' @0x7790
            End If
        End If
        var_seg7_013a = local_046a  ' @0x77a8
        local_0400 = 1  ' @0x77b2
        var_seg7_0190 = (0)  ' @0x77c2
        Err = 0  ' @0x77cc
        If ((Err <> 0)) Then  ' @0x77d2
            local_0400 = "error"  ' @0x77de
            MsgBox (Error$(Err) & " SQLfunction"), 0, -1  ' @0x77f4
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Sub SQLmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((LTrim$(var_seg7_013a) = "")) Then  ' @0x7830
        var_seg7_047c.prop_05 = (0)  ' @0x7850
    Else
        var_seg7_047c.prop_05 = -1  ' @0x7864
    End If
    If ((var_seg7_013a.prop_09 = -1)) Then  ' @0x7876
        var_seg7_0482.prop_05 = -1  ' @0x788a
        var_seg7_0488.prop_05 = (0)  ' @0x7898
    Else
        var_seg7_0482.prop_05 = (0)  ' @0x78ac
        var_seg7_0488.prop_05 = -1  ' @0x78ba
    End If
End Sub

Sub SQLText_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 16）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_013a.prop_09 = (0)  ' @0x78d4
End Sub

Sub SQLForm_Proc76()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_048c = var_seg7_00a0.prop_1c  ' @0x78ea
    local_0490 = var_seg7_00a0.prop_1b  ' @0x78f8
    global_0496.prop_01 = 2  ' @0x7906
    global_0496.method_15()  ' @0x7918；method_15 推定 Show（Tier B 名稱）
    For var_seg7_0498 = (0) To (var_seg7_00a0.prop_18 - 1)  ' @0x793a
        var_seg7_00a0.prop_1b = (0)  ' @0x7958
        var_seg7_00a0.prop_1c = local_0498  ' @0x7966
        local_049c = var_seg7_00a0  ' @0x7974
        var_seg7_00a0.prop_1b = local_0490  ' @0x797e
        global_0496.prop_01.method_2(((local_049c & Chr$(9)) & var_seg7_00a0))  ' @0x798c；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg7_0498  ' @0x79c6
    global_0496.prop_01.method_3(1)  ' @0x79d2；method_3 推定 RemoveItem（Tier B 名稱）
    var_seg7_00a0.prop_1c = local_048c  ' @0x79f6
End Sub

Sub Thegrid_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x98e0  ' @0x7a0c
    If (((var_seg7_0060.prop_23 <> var_seg7_0060.prop_24) Or (var_seg7_0060.prop_25 <> var_seg7_0060.prop_26))) Then  ' @0x7a12
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        global_019e = ""  ' @0x7a48
        If ((var_seg7_0060.prop_1c = (0))) Then  ' @0x7a5e
            var_seg7_0060.prop_2d = (0)  ' @0x7a72
            local_04a0 = Timer()  ' @0x7a80
            If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x7a8a
                var_seg7_0060.prop_27 = var_seg7_0066.prop_02  ' @0x7a9e
            Else
                var_seg7_0060.prop_27 = LoadPicture(frame_space)  ' @0x7ab6
                var_seg7_0060.prop_1c = 2  ' @0x7ad0
                var_seg7_0134.prop_09 = (0)  ' @0x7ade
                var_seg7_005a.prop_09 = (0)  ' @0x7aec
                If ((var_seg7_0060 = "")) Then  ' @0x7afa
                    var_seg7_0060.prop_1c = 6  ' @0x7b12
                    var_seg7_0060 = ""  ' @0x7b20
                    var_seg7_0060.prop_1c = 7  ' @0x7b32
                    var_seg7_0060 = ""  ' @0x7b40
                    var_seg7_0060.prop_1c = 8  ' @0x7b52
                    var_seg7_0060 = ""  ' @0x7b60
                End If
            End If
        Else
            var_seg7_0134.prop_09 = (0)  ' @0x7b84
            var_seg7_0060.prop_2d = -1  ' @0x7b92
            var_seg7_0060.prop_25 = var_seg7_0060.prop_1c  ' @0x7ba0
            var_seg7_0060.prop_26 = var_seg7_0060.prop_1c  ' @0x7bb2
            var_seg7_0060.prop_23 = var_seg7_0060.prop_1b  ' @0x7bc4
            var_seg7_0060.prop_24 = var_seg7_0060.prop_1b  ' @0x7bd6
            If ((var_seg7_0060.prop_1c = 3)) = False Then GoTo @0x7cd6  ' 保留標籤：target_mid_stmt；@0x7be8
            var_seg7_0060.prop_1c = 3  ' @0x7bfc
            global_04a4 = 3  ' @0x7c0a
            var_seg7_0128.method_12()  ' @0x7c12；method_12 推定 Clear（Tier B 名稱）
            var_seg7_0128.prop_09 = -1  ' @0x7c30
            var_seg7_0128.method_2("  And")  ' @0x7c3e；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  Or")  ' @0x7c6e；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  (none)")  ' @0x7c9e；method_2 推定 AddItem（Tier B 名稱）
            GoTo Label_98dc  ' 保留標籤：branch_semantics_unverified；@0x7cd2
            If ((var_seg7_0060.prop_1c = 2)) = False Then GoTo @0x80ae  ' 保留標籤：unreachable_part
            var_seg7_0128.method_12()  ' @0x7cea；method_12 推定 Clear（Tier B 名稱）
            var_seg7_0128.prop_09 = -1  ' @0x7d08
            global_04a4 = 2  ' @0x7d16
            var_seg7_0060.prop_1c = 1  ' @0x7d1e
            local_04a6 = LTrim$(var_seg7_0060)  ' @0x7d2c
            If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x7d3e
                var_seg7_0001.prop_07  ' partial @0x7d52；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
                local_04aa = var_seg7_0001.prop_03  ' @0x7d68
                var_seg7_0060.prop_1c = 2  ' @0x7d7c
                If (((local_04aa > 2) And (local_04aa < 8))) = False Then GoTo @0x7e9c  ' 保留標籤：target_mid_stmt；@0x7d8a
                var_seg7_0128.method_2("  Sum")  ' @0x7da6；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Max")  ' @0x7dd6；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Min")  ' @0x7e06；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Avg")  ' @0x7e36；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Count")  ' @0x7e66；method_2 推定 AddItem（Tier B 名稱）
                GoTo @0x7f78  ' 保留標籤：branch_semantics_unverified；@0x7e98
                If ((local_04aa = 8)) = False Then GoTo Label_7f44  ' 保留標籤：unreachable_part
                var_seg7_0128.method_2("  Max")  ' @0x7eac；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Min")  ' @0x7edc；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Count")  ' @0x7f0c；method_2 推定 AddItem（Tier B 名稱）
                GoTo @0x7f78  ' 保留標籤：user_goto_or_exit_unknown；@0x7f3e
                Label_7f44:  ' 保留標籤（結構化證據不足）
                var_seg7_0128.method_2("  Count")  ' @0x7f44；method_2 推定 AddItem（Tier B 名稱）
            Else
                var_seg7_0128.method_2("  Sum")  ' @0x7f80；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Max")  ' @0x7fb0；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Min")  ' @0x7fe0；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Avg")  ' @0x8010；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Count")  ' @0x8040；method_2 推定 AddItem（Tier B 名稱）
            End If
            var_seg7_0128.method_2("  (none)")  ' @0x8076；method_2 推定 AddItem（Tier B 名稱）
            GoTo Label_98dc  ' 保留標籤：branch_semantics_unverified；@0x80aa
            If ((var_seg7_0060.prop_1c = 1)) = False Then GoTo @0x849c  ' 保留標籤：unreachable_part
            If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x80c2
                var_seg7_0060.prop_1c = 5  ' @0x80d6
                global_04a4 = 4  ' @0x80e4
                var_seg7_0128.method_12()  ' @0x80ec；method_12 推定 Clear（Tier B 名稱）
                var_seg7_0128.prop_09 = -1  ' @0x810a
                var_seg7_0128.method_2("  =   Is")  ' @0x8118；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  >= More than")  ' @0x814c；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  <= Less than")  ' @0x8186；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  LIKE")  ' @0x81c0；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  BETWEEN")  ' @0x81f2；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  IN")  ' @0x8226；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  <> Is not")  ' @0x8256；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  >   More than")  ' @0x828c；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  <   Less than")  ' @0x82c6；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  NOT LIKE")  ' @0x8300；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  NOT BETWEEN")  ' @0x8336；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  NOT IN")  ' @0x836e；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  IS NULL")  ' @0x83a2；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  IS NOT NULL")  ' @0x83d6；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  (none)")  ' @0x840e；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_005a.prop_09 = (0)  ' @0x8442
                var_seg7_0134.prop_09 = -1  ' @0x8450
                var_seg7_0134 = var_seg7_0060  ' @0x845e
                var_seg7_0134.method_19()  ' @0x8468
                var_seg7_0060.prop_1c = 5  ' @0x8486
            End If
            GoTo Label_98dc  ' 保留標籤：branch_semantics_unverified；@0x8498
            If ((var_seg7_0060.prop_1c = 4)) = False Then GoTo @0x8bb8  ' 保留標籤：unreachable_part
            var_seg7_0060.prop_1c = 1  ' @0x84b0
            If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x84be
                var_seg7_0060.prop_1c = 4  ' @0x84d2
                global_04a4 = 4  ' @0x84e0
                var_seg7_0128.method_12()  ' @0x84e8；method_12 推定 Clear（Tier B 名稱）
                var_seg7_0128.prop_09 = -1  ' @0x8506
                var_seg7_0128.method_2("  =   Is")  ' @0x8514；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  >= More than")  ' @0x8548；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  <= Less than")  ' @0x8582；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  LIKE")  ' @0x85bc；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  BETWEEN")  ' @0x85ee；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  IN")  ' @0x8622；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  <> Is not")  ' @0x8652；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  >   More than")  ' @0x8688；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  <   Less than")  ' @0x86c2；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  NOT LIKE")  ' @0x86fc；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  NOT BETWEEN")  ' @0x8732；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  NOT IN")  ' @0x876a；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  IS NULL")  ' @0x879e；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  IS NOT NULL")  ' @0x87d2；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  (none)")  ' @0x880a；method_2 推定 AddItem（Tier B 名稱）
            Else
                var_seg7_0060.prop_1c = 4  ' @0x8844
                global_04a4 = 4  ' @0x8852
                var_seg7_0128.method_12()  ' @0x885a；method_12 推定 Clear（Tier B 名稱）
                var_seg7_0128.prop_09 = -1  ' @0x8878
                var_seg7_0128.method_2("  =   Is")  ' @0x8886；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  >= More than")  ' @0x88ba；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  <= Less than")  ' @0x88f4；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  LIKE")  ' @0x892e；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  BETWEEN")  ' @0x8960；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  IN")  ' @0x8994；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  <> Is not")  ' @0x89c4；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  >   More than")  ' @0x89fa；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  <   Less than")  ' @0x8a34；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  NOT LIKE")  ' @0x8a6e；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  NOT BETWEEN")  ' @0x8aa4；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  NOT IN")  ' @0x8adc；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  IS NULL")  ' @0x8b10；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  IS NOT NULL")  ' @0x8b44；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  (none)")  ' @0x8b7c；method_2 推定 AddItem（Tier B 名稱）
            End If
            GoTo Label_98dc  ' 保留標籤：branch_semantics_unverified；@0x8bb4
            If (((var_seg7_0060.prop_1c = 5) Or (var_seg7_0060.prop_1c = 1))) = False Then GoTo @0x8f9e  ' 保留標籤：unreachable_part
            var_seg7_0060.prop_1c = 5  ' @0x8bdc
            global_04a4 = 4  ' @0x8bea
            var_seg7_0128.method_12()  ' @0x8bf2；method_12 推定 Clear（Tier B 名稱）
            var_seg7_0128.prop_09 = -1  ' @0x8c10
            var_seg7_0128.method_2("  =   Is")  ' @0x8c1e；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  >= More than")  ' @0x8c52；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  <= Less than")  ' @0x8c8c；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  LIKE")  ' @0x8cc6；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  BETWEEN")  ' @0x8cf8；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  IN")  ' @0x8d2c；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  <> Is not")  ' @0x8d5c；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  >   More than")  ' @0x8d92；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  <   Less than")  ' @0x8dcc；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  NOT LIKE")  ' @0x8e06；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  NOT BETWEEN")  ' @0x8e3c；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  NOT IN")  ' @0x8e74；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  IS NULL")  ' @0x8ea8；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  IS NOT NULL")  ' @0x8edc；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  (none)")  ' @0x8f14；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_005a.prop_09 = (0)  ' @0x8f48
            var_seg7_0134.prop_09 = -1  ' @0x8f56
            var_seg7_0134 = var_seg7_0060  ' @0x8f64
            var_seg7_0134.method_19()  ' @0x8f6e
            var_seg7_0060.prop_1c = 5  ' @0x8f8c
            GoTo Label_98dc  ' 保留標籤：branch_semantics_unverified；@0x8f9a
            If ((var_seg7_0060.prop_1c = 6)) = False Then GoTo @0x9080  ' 保留標籤：unreachable_part
            global_04a4 = 6  ' @0x8fb2
            var_seg7_0128.method_12()  ' @0x8fba；method_12 推定 Clear（Tier B 名稱）
            var_seg7_0128.prop_09 = -1  ' @0x8fd8
            var_seg7_0128.method_2("  ASC")  ' @0x8fe6；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  DESC")  ' @0x9016；method_2 推定 AddItem（Tier B 名稱）
            var_seg7_0128.method_2("  (none)")  ' @0x9048；method_2 推定 AddItem（Tier B 名稱）
            GoTo Label_98dc  ' 保留標籤：branch_semantics_unverified；@0x907c
            If ((var_seg7_0060.prop_1c = 7)) = False Then GoTo @0x9628  ' 保留標籤：unreachable_part
            var_seg7_0128.method_12()  ' @0x9094；method_12 推定 Clear（Tier B 名稱）
            var_seg7_0128.prop_09 = -1  ' @0x90b2
            global_04a4 = 7  ' @0x90c0
            var_seg7_0060.prop_1c = 1  ' @0x90c8
            local_04a6 = LTrim$(var_seg7_0060)  ' @0x90d6
            If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x90e8
                var_seg7_0001.prop_07  ' partial @0x90fc；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
                local_04aa = var_seg7_0001.prop_03  ' @0x9112
                If ((local_04aa < 8)) = False Then GoTo @0x92ac  ' 保留標籤：target_mid_stmt；@0x9126
                var_seg7_0128.method_2("  Currency")  ' @0x9136；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Standard")  ' @0x916c；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Fixed")  ' @0x91a2；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  #,##0.0000")  ' @0x91d4；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  #,##0.00")  ' @0x920c；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  #,##0")  ' @0x9242；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Percent")  ' @0x9274；method_2 推定 AddItem（Tier B 名稱）
                GoTo @0x939a  ' 保留標籤：branch_semantics_unverified；@0x92a8
                If ((local_04aa = 8)) = False Then GoTo @0x939a  ' 保留標籤：unreachable_part
                var_seg7_0128.method_2("  Short Date")  ' @0x92bc；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  mm/dd/yy")  ' @0x92f4；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  yy/mm/dd")  ' @0x932a；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  mmm d,yyyy")  ' @0x9360；method_2 推定 AddItem（Tier B 名稱）
            Else
                var_seg7_0128.method_2("  Currency")  ' @0x93a2；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Standard")  ' @0x93d8；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Fixed")  ' @0x940e；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  #,##0.0000")  ' @0x9440；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  #,##0.00")  ' @0x9478；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  #,##0")  ' @0x94ae；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Percent")  ' @0x94e0；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Short Date")  ' @0x9514；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  mm/dd/yy")  ' @0x954c；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  yy/mm/dd")  ' @0x9582；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Yes/No")  ' @0x95b8；method_2 推定 AddItem（Tier B 名稱）
            End If
            var_seg7_0128.method_2("  (none)")  ' @0x95f0；method_2 推定 AddItem（Tier B 名稱）
            GoTo Label_98dc  ' 保留標籤：branch_semantics_unverified；@0x9624
            If ((var_seg7_0060.prop_1c = 8)) = False Then GoTo Label_98dc  ' 保留標籤：unreachable_part
            On Error GoTo @0xfffe  ' @0x963c
            var_seg7_0128.method_12()  ' @0x9642；method_12 推定 Clear（Tier B 名稱）
            var_seg7_0128.prop_09 = -1  ' @0x9660
            global_04a4 = 8  ' @0x966e
            var_seg7_0060.prop_1c = 1  ' @0x9676
            local_04a6 = LTrim$(var_seg7_0060)  ' @0x9684
            var_seg7_0001.prop_07  ' partial @0x9696；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
            local_04aa = var_seg7_0001.prop_03  ' @0x96ac
            var_seg7_0060.prop_1c = 8  ' @0x96c0
            If (((local_04aa < 8) Or (Err > 0))) Then  ' @0x96ce
                var_seg7_0128.method_2("  Sum")  ' @0x96e8；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Max")  ' @0x9718；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Min")  ' @0x9748；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Avg")  ' @0x9778；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  Count")  ' @0x97a8；method_2 推定 AddItem（Tier B 名稱）
                var_seg7_0128.method_2("  All")  ' @0x97da；method_2 推定 AddItem（Tier B 名稱）
            Else
                var_seg7_0128.method_2("  Count")  ' @0x9810；method_2 推定 AddItem（Tier B 名稱）
            End If
            var_seg7_0060.prop_1c = 2  ' @0x9846
            If ((var_seg7_0060 = "Count")) Then  ' @0x9854
                var_seg7_0128.method_2("  Sum")  ' @0x9870；method_2 推定 AddItem（Tier B 名稱）
            End If
            var_seg7_0128.method_2("  (none)")  ' @0x98a4；method_2 推定 AddItem（Tier B 名稱）
            Label_98dc:  ' 保留標籤（結構化證據不足）
            Err = 0  ' @0x98dc
            If ((Err <> 0)) Then  ' @0x98e8
                Beep  ' @0x98f4
            End If
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Thegrid_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (((var_seg7_0060.prop_1c <> 1) And (local_04ae = 46))) Then  ' @0x990a
        If ((var_seg7_0060.prop_1c = (0))) = False Then GoTo @0x99b6  ' 保留標籤：target_mid_stmt；@0x992c
        var_seg7_0060.prop_27 = LoadPicture(frame_space)  ' @0x9940
        var_seg7_0060.prop_1c = 2  ' @0x995a
        If ((var_seg7_0060 = "")) Then  ' @0x9968
            var_seg7_0060.prop_1c = 6  ' @0x9980
            var_seg7_0060 = ""  ' @0x998e
        End If
        var_seg7_0060.prop_1c = (0)  ' @0x99a4
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x99b2
        If ((var_seg7_0060.prop_1c = 5)) = False Then GoTo Label_99e2  ' 保留標籤：unreachable_part
        var_seg7_0134 = ""  ' @0x99ca
        GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x99dc
        Label_99e2:  ' 保留標籤（結構化證據不足）
        If ((var_seg7_0060.prop_25 <> 1)) Then  ' @0x99e2
            var_seg7_0060.prop_22 = ""  ' @0x99f6
            var_seg7_0060.prop_23 = var_seg7_0060.prop_1b  ' @0x9a0c
            var_seg7_0060.prop_24 = var_seg7_0060.prop_1b  ' @0x9a1e
            var_seg7_0060.prop_25 = var_seg7_0060.prop_1c  ' @0x9a30
            var_seg7_0060.prop_26 = var_seg7_0060.prop_1c  ' @0x9a42
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Thegrid_LostFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 8）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x9bf0  ' @0x9a68
    If ((var_seg7_0060.prop_1c = 5)) Then  ' @0x9a6e
        If ((var_seg7_0060 <> "")) Then  ' @0x9a82
            var_seg7_0060.prop_1c = 4  ' @0x9a9a
            If ((var_seg7_0060 = "")) Then  ' @0x9aa8
                var_seg7_0060.prop_1c = 1  ' @0x9ac0
                local_04b2 = InStr(var_seg7_0060, ".")  ' @0x9ace
                If ((local_04b2 = (0))) Then  ' @0x9ae6
                    local_04b6 = var_seg7_0154  ' @0x9af6
                    local_04ba = var_seg7_0060  ' @0x9b00
                Else
                    local_04be = Left$(var_seg7_0060, (local_04b2 - 1))  ' @0x9b10
                    local_04ba = Mid$(var_seg7_0060, (local_04b2 + 1))  ' @0x9b2e
                End If
                var_seg7_0001.prop_07  ' partial @0x9b50；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
                local_04c2 = var_seg7_0001.prop_03  ' @0x9b66
                var_seg7_0060.prop_1c = 4  ' @0x9b7a
                If ((local_04c2 < 8)) = False Then GoTo @0x9bae  ' 保留標籤：target_mid_stmt；@0x9b88
                var_seg7_0060 = "="  ' @0x9b98
                GoTo Label_9bdc  ' 保留標籤：branch_semantics_unverified；@0x9baa
                If ((local_04c2 = 10)) = False Then GoTo Label_9bdc  ' 保留標籤：unreachable_part
                var_seg7_0060 = "LIKE"  ' @0x9bbe
            End If
            Label_9bdc:  ' 保留標籤（結構化證據不足）
            var_seg7_0060.prop_1c = 5  ' @0x9bdc
        End If
    End If
End Sub

Sub Thegrid_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 9）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On local_04ce GoTo @0x9d2e  ' @0x9c06
    If ((var_seg7_0060.prop_1c = 1)) Then  ' @0x9c14
        If ((var_seg7_0060.prop_27 <> (0))) Then  ' @0x9c28
            var_seg7_005a = var_seg7_0060  ' @0x9c3c
            var_seg7_0134.prop_09 = (0)  ' @0x9c46
            var_seg7_005a.prop_09 = -1  ' @0x9c54
            var_seg7_005a.method_19()  ' @0x9c62
            var_seg7_0128.method_12()  ' @0x9c80；method_12 推定 Clear（Tier B 名稱）
            var_seg7_0134.prop_09 = (0)  ' @0x9c9e
            var_seg7_0128.prop_09 = (0)  ' @0x9cac
        Else
            var_seg7_005a.prop_09 = (0)  ' @0x9cc0
        End If
    End If
    If ((var_seg7_0060.prop_1c = (0))) Then  ' @0x9cd6
        var_seg7_0060.prop_2d = (0)  ' @0x9cea
        local_04d2 = Timer()  ' @0x9cf8
        global_04d6 = local_04cc  ' @0x9d02
        var_seg7_0060.prop_1c = 1  ' @0x9d0e
        var_seg7_0060.prop_1c = (0)  ' @0x9d1c
    End If
End Sub

Sub Thelist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_04d8 = var_seg7_0060.prop_1b  ' @0x9d44
    var_seg7_0060.prop_1c = global_04a4  ' @0x9d52
    If ((LTrim$(var_seg7_0128) = "(none)")) Then  ' @0x9d62
        local_04dc = ""  ' @0x9d88
        If ((global_04a4 = 2)) Then  ' @0x9d9a
            var_seg7_0060.prop_1c = (0)  ' @0x9da8
            If ((var_seg7_0060.prop_27 = (0))) Then  ' @0x9db6
                var_seg7_0060.prop_1c = 6  ' @0x9dca
                var_seg7_0060 = ""  ' @0x9dd8
                var_seg7_0060.prop_1c = 7  ' @0x9dea
                var_seg7_0060 = ""  ' @0x9df8
                var_seg7_0060.prop_1c = 8  ' @0x9e0a
                var_seg7_0060 = ""  ' @0x9e18
            End If
            var_seg7_0060.prop_1c = 2  ' @0x9e2e
        End If
    Else
        local_04dc = LTrim$(var_seg7_0128)  ' @0x9e46
    End If
    var_seg7_0060 = local_04dc  ' @0x9e5c
    If ((((global_04a4 = 6) Or (global_04a4 = 7)) Or (global_04a4 = 8))) = False Then GoTo @0x9f06  ' 保留標籤：target_mid_stmt；@0x9e66
    If ((LTrim$(var_seg7_0128) = "(none)")) Then  ' @0x9e88
        GoTo Label_9f02  ' 空 Then 本體（原 GoTo join）
    Else
        var_seg7_0060.prop_1c = 2  ' @0x9eb4
        If ((var_seg7_0060 = "")) Then  ' @0x9ec2
            var_seg7_0060.prop_1c = (0)  ' @0x9eda
            var_seg7_0060.prop_27 = var_seg7_0066.prop_02  ' @0x9ee8
        End If
    End If
    Label_9f02:  ' 保留標籤（結構化證據不足）
    GoTo Label_a01c  ' 保留標籤：branch_semantics_unverified；@0x9f02
    If ((global_04a4 = 2)) = False Then GoTo @0x9fa2  ' 保留標籤：unreachable_part
    If ((LTrim$(var_seg7_0128) <> "(none)")) Then  ' @0x9f14
        var_seg7_0060.prop_1c = (0)  ' @0x9f3a
        For var_seg7_04e0 = 1 To (var_seg7_0060.prop_17 - 1)  ' @0x9f48
            var_seg7_0060.prop_1b = local_04e0  ' @0x9f66
            var_seg7_0060.prop_27 = LoadPicture(frame_space)  ' @0x9f74
        Next var_seg7_04e0  ' @0x9f8e
    End If
    GoTo Label_a01c  ' 保留標籤：branch_semantics_unverified；@0x9f9e
    If ((global_04a4 = 4)) = False Then GoTo Label_a01c  ' 保留標籤：unreachable_part
    var_seg7_0060.prop_1c = 4  ' @0x9fb0
    Call SQLForm_Proc34()  ' @0x9fbe
    var_seg7_005a.prop_09 = (0)  ' @0x9fc6
    var_seg7_0134.prop_09 = -1  ' @0x9fd4
    var_seg7_0060.prop_1c = 5  ' @0x9fe2
    var_seg7_0134 = var_seg7_0060  ' @0x9ff0
    var_seg7_0134.method_19()  ' @0x9ffa
    Label_a01c:  ' 保留標籤（結構化證據不足）
    var_seg7_0060.prop_1c = global_04a4  ' @0xa01c
    var_seg7_0060.prop_1b = local_04d8  ' @0xa02c
End Sub

Sub viewsql_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xa042
    var_seg7_0128.method_12()  ' @0xa048；method_12 推定 Clear（Tier B 名稱）
    var_seg7_012e.prop_09 = (0)  ' @0xa066
    var_seg7_013a.prop_04 = var_seg7_00a0.prop_04  ' @0xa074
    var_seg7_013a.prop_07 = var_seg7_00a0.prop_07  ' @0xa086
    var_seg7_013a.prop_09 = -1  ' @0xa098
    If ((var_seg7_013a = "")) Then  ' @0xa0a6
        var_seg7_013a.method_19()  ' @0xa0be
    End If
End Sub

