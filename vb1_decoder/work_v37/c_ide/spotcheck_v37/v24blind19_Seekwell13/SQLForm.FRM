VERSION 2.00
Begin Form SQLForm
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   1
   Caption         =   "SQL Query"
   ClientHeight    =   6555
   ClientLeft      =   2235
   ClientTop       =   2355
   ClientWidth     =   9555
   ClipControls    =   0   'False
   ControlBox      =   0   'False
   Height          =   6555
   HelpContextID   =   301
   Icon            =   SQLForm.FRX:0000
   KeyPreview      =   -1   'True
   Left            =   2235
   LinkTopic       =   "Form2"
   MDIChild        =   -1   'True
   ScaleMode       =   1
   Tag             =   "SQL"
   Top             =   2355
   Width           =   9555
   Begin ListBox Linklist
      Height          =   2175
      Left            =   5520
      TabIndex        =   10
      Top             =   630
      Visible         =   0   'False
      Width           =   3495
   End
   Begin TextBox Filterbox
      BackColor       =   &H00FFFF00&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   360
      Left            =   5580
      MultiLine       =   -1   'True
      TabIndex        =   3
      Tag             =   "editfield"
      Top             =   4200
      Visible         =   0   'False
      Width           =   2475
   End
   Begin ListBox Thelist
      BackColor       =   &H0000FFFF&
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   2175
      Left            =   3960
      TabIndex        =   2
      Top             =   4200
      Visible         =   0   'False
      Width           =   1635
   End
   Begin ListBox Sortlist
      Height          =   2175
      Left            =   3960
      TabIndex        =   6
      Top             =   0
      Visible         =   0   'False
      Width           =   1875
   End
   Begin TextBox Addl_Sel_Box
      BackColor       =   &H00FFFF00&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   360
      Left            =   600
      MultiLine       =   -1   'True
      TabIndex        =   5
      Tag             =   "editfield"
      Top             =   4230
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
      Top             =   3900
      Visible         =   0   'False   ' [inferred VBX prop name]
      Width           =   11115
   End
   Begin Grid Thegrid
      BackColor       =   &H00FFFFFF&   ' [inferred VBX prop name]
      Cols            =   9   ' [inferred VBX prop name]
      FixedCols       =   0   ' [inferred VBX prop name]
      Height          =   2175
      Left            =   0
      TabIndex        =   1   ' [inferred VBX prop name]
      Top             =   420
      Width           =   9495
   End
   Begin CommonDialog Dialogcontrol
      Height          =   30
      Left            =   4020
      Top             =   900
      Width           =   30
   End
   Begin Label Linkcomment
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   255
      Left            =   9360
      TabIndex        =   9
      Top             =   60
      Width           =   1215
   End
   Begin Image Image8
      Height          =   330
      Left            =   5700
      Picture         =   SQLForm.FRX:0302
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image7
      Height          =   330
      Left            =   5220
      Picture         =   SQLForm.FRX:0484
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image6
      Height          =   330
      Left            =   4740
      Picture         =   SQLForm.FRX:0606
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image5
      Height          =   330
      Left            =   4260
      Picture         =   SQLForm.FRX:0788
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image4
      Height          =   330
      Left            =   3780
      Picture         =   SQLForm.FRX:090A
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image3
      Height          =   330
      Left            =   3300
      Picture         =   SQLForm.FRX:0A8C
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image2
      Height          =   330
      Left            =   2820
      Picture         =   SQLForm.FRX:0C0E
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Image1
      Height          =   330
      Left            =   2340
      Picture         =   SQLForm.FRX:0D90
      Top             =   0
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Checkmarkbutton
      Height          =   330
      Index           =   1
      Left            =   360
      Picture         =   SQLForm.FRX:0F12
      Top             =   15
      Width           =   360
   End
   Begin Image Checkmarkbutton
      Height          =   330
      Index           =   0
      Left            =   0
      Picture         =   SQLForm.FRX:1094
      Top             =   15
      Width           =   360
   End
   Begin Image Clearbutton
      Height          =   330
      Left            =   720
      Picture         =   SQLForm.FRX:1216
      Top             =   15
      Width           =   360
   End
   Begin Image Reportbutton
      Height          =   330
      Left            =   1080
      Picture         =   SQLForm.FRX:1398
      Top             =   15
      Width           =   360
   End
   Begin Image Plusimage
      Height          =   240
      Left            =   2460
      Picture         =   SQLForm.FRX:151A
      Top             =   3540
      Visible         =   0   'False
      Width           =   240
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
      Alignment       =   2
      BackColor       =   &H0080FFFF&
      BorderStyle     =   1
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   1500
      TabIndex        =   7
      Top             =   60
      Width           =   1515
   End
   Begin Image Checkmark
      Height          =   240
      Left            =   2880
      Picture         =   SQLForm.FRX:1A54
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
      Begin Menu printlabels
         Caption         =   "Print &Labels"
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
      Begin Menu dash10
         Caption         =   "-"
      End
      Begin Menu mnuChangedb
         Caption         =   "Select &Database"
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
   End
   Begin Menu mnuLinksMain
      Caption         =   "&Links"
      Begin Menu mnuSelectLinks
         Caption         =   "&Links"
      End
      Begin Menu mnulinks
         Caption         =   "&Clear Links"
         Index           =   0
      End
      Begin Menu mnulinks
         Caption         =   "&Insert Link"
         Index           =   1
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
      Begin Menu crosstabsubmenu
         Caption         =   "&Crosstab"
      End
      Begin Menu graphsubmenu
         Caption         =   "&Graph"
      End
      Begin Menu dash41
         Caption         =   "-"
      End
      Begin Menu mnuReportEnlarged
         Caption         =   "&Large Report Size"
         Visible         =   0   'False
      End
      Begin Menu mnuReportRegular
         Caption         =   "&Normal Report Size"
         Visible         =   0   'False
      End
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
' [SQLForm] [event-tail] ff23 000000000000000000000000f92a00000000000039290000892a00000000c12a0000000000000000312b00000000 (raw, not a design property)
' [SQLForm] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Linklist] [event-tail] ff12 0000000000000000000000000000000000000000492c0000 (raw, not a design property)
' [Filterbox] [event-tail] ff17 a929000000000000e129192a00000000000000000000000000000000000000000000 (raw, not a design property)
' [Thelist] [event-tail] ff12 093500000000000000000000000000000000000000000000 (raw, not a design property)
' [Sortlist] [event-tail] ff12 d93200000000000000000000000000000000000000000000 (raw, not a design property)
' [Addl_Sel_Box] [event-tail] ff17 39220000000000007122a92200000000000000000000000000000000000000000000 (raw, not a design property)
' [SQLText] [event-tail] ff17 0000000000000000000000000000000000000000000000000000000000000000b933 (raw, not a design property)
' [Reportgrid] [VBX class Grid: requires the original .VBX; class name inferred from stream]
' [Reportgrid] [event-tail] ff14 c131f931000000000000000000003132000000000000693200000000 (raw, not a design property)
' [Thegrid] [VBX class Grid: requires the original .VBX; class name inferred from stream]
' [Thegrid] [event-tail] ff14 f133000000000000000029340000000061349934d134000000000000 (raw, not a design property)
' [Dialogcontrol] [VBX class CommonDialog: requires the original .VBX; class name inferred from stream]
' [Dialogcontrol] [event-tail] ff0  (raw, not a design property)
' [Linkcomment] [event-tail] ff0  (raw, not a design property)
' [Image8] [event-tail] ff0  (raw, not a design property)
' [Image7] [event-tail] ff0  (raw, not a design property)
' [Image6] [event-tail] ff0  (raw, not a design property)
' [Image5] [event-tail] ff0  (raw, not a design property)
' [Image4] [event-tail] ff0  (raw, not a design property)
' [Image3] [event-tail] ff0  (raw, not a design property)
' [Image2] [event-tail] ff0  (raw, not a design property)
' [Image1] [event-tail] ff0  (raw, not a design property)
' [Checkmarkbutton] [event-tail] ff7 51230000000000008923c1230000 (raw, not a design property)
' [Checkmarkbutton] [event-tail] ff7 51230000000000008923c1230000 (raw, not a design property)
' [Clearbutton] [event-tail] ff7 f9230000000000006924a1240000 (raw, not a design property)
' [Reportbutton] [event-tail] ff7 792e000000000000513189310000 (raw, not a design property)
' [Plusimage] [event-tail] ff0  (raw, not a design property)
' [SQLLabel] [event-tail] ff0  (raw, not a design property)
' [Actionbox] [event-tail] ff12 000000000000000000000000000000000000012200000000 (raw, not a design property)
' [Checkmark] [event-tail] ff0  (raw, not a design property)
' [Filemenu] [event-tail] ff1 c928 (raw, not a design property)
' [Filemenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [Fileopen] [event-tail] ff1 0129 (raw, not a design property)
' [filesave] [event-tail] ff1 7129 (raw, not a design property)
' [dash7] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [printreportmenu] [event-tail] ff1 3930 (raw, not a design property)
' [printverticalmenu] [event-tail] ff1 e130 (raw, not a design property)
' [printlabels] [event-tail] ff1 0130 (raw, not a design property)
' [dash8] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [exportmenu] [event-tail] ff1 5928 (raw, not a design property)
' [exportclip] [event-tail] ff1 2128 (raw, not a design property)
' [dash10] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuChangedb] [event-tail] ff1 f12c (raw, not a design property)
' [Fileexit] [event-tail] ff1 9128 (raw, not a design property)
' [Editmenu] [event-tail] ff1 4127 (raw, not a design property)
' [Editmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [Editundo] [event-tail] ff1 e927 (raw, not a design property)
' [clearmenu] [event-tail] ff1 d924 (raw, not a design property)
' [clearmenu] [structural] prop_8 = 78 (Shortcut code, encoded as Shortcut line below)
' [clearmenu] [unresolved] Shortcut code 78 (no FRM token)
' [dash1] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [Editcut] [event-tail] ff1 0927 (raw, not a design property)
' [Editcut] [structural] prop_8 = 24 (Shortcut code, encoded as Shortcut line below)
' [Editcopy] [event-tail] ff1 d126 (raw, not a design property)
' [Editcopy] [structural] prop_8 = 3 (Shortcut code, encoded as Shortcut line below)
' [Editpaste] [event-tail] ff1 7927 (raw, not a design property)
' [Editpaste] [structural] prop_8 = 22 (Shortcut code, encoded as Shortcut line below)
' [dash12] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [edittag] [event-tail] ff1 b127 (raw, not a design property)
' [menumenu] [event-tail] ff0  (raw, not a design property)
' [menumenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mastermenu] [event-tail] ff1 b92c (raw, not a design property)
' [mastermenu] [structural] prop_8 = 35 (Shortcut code, encoded as Shortcut line below)
' [mnuLinksMain] [event-tail] ff0  (raw, not a design property)
' [mnuLinksMain] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuSelectLinks] [event-tail] ff1 b12e (raw, not a design property)
' [mnulinks] [event-tail] ff1 292d (raw, not a design property)
' [mnulinks] [event-tail] ff1 292d (raw, not a design property)
' [SQLmenu] [event-tail] ff1 8133 (raw, not a design property)
' [SQLmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuRunReport] [event-tail] ff1 412e (raw, not a design property)
' [mnuRunReport] [structural] prop_8 = 34 (Shortcut code, encoded as Shortcut line below)
' [viewsql] [event-tail] ff1 4135 (raw, not a design property)
' [hideSQL] [event-tail] ff1 112c (raw, not a design property)
' [dash5] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [runSQL] [event-tail] ff1 8125 (raw, not a design property)
' [dash30] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuRefine] [event-tail] ff1 612d (raw, not a design property)
' [mnuRefine] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [filtermenu] [event-tail] ff1 512a (raw, not a design property)
' [sortmenu] [event-tail] ff1 1133 (raw, not a design property)
' [dash31] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuSequence] [event-tail] ff1 e92e (raw, not a design property)
' [mnuSequence] [structural] prop_8 = 19 (Shortcut code, encoded as Shortcut line below)
' [mnuSummary] [event-tail] ff1 212f (raw, not a design property)
' [mnuSummary] [structural] prop_8 = 25 (Shortcut code, encoded as Shortcut line below)
' [crosstabsubmenu] [event-tail] ff1 4925 (raw, not a design property)
' [graphsubmenu] [event-tail] ff1 692b (raw, not a design property)
' [dash41] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuReportEnlarged] [event-tail] ff1 d12d (raw, not a design property)
' [mnuReportRegular] [event-tail] ff1 092e (raw, not a design property)
' [mnuAbout] [event-tail] ff0  (raw, not a design property)
' [mnuAbout] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuRegistration] [event-tail] ff1 992d (raw, not a design property)
' [helpmenu] [event-tail] ff0  (raw, not a design property)
' [helpmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [helpsubmenu] [event-tail] ff1 d92b (raw, not a design property)
' [mnuTechInfo] [event-tail] ff1 c92f (raw, not a design property)
' [mnuSupport] [event-tail] ff1 912f (raw, not a design property)

Sub Actionbox_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Label（推定），index 9）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg16_0064.prop_0a = (0)  ' @0x2
End Sub

Sub Addl_Sel_Box_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_0070 = var_seg16_006a  ' @0x18
    var_seg16_0070.prop_1c = (0)  ' @0x22
    If ((LTrim$(var_seg16_006a) <> "")) Then  ' @0x30
        If ((var_seg16_0070.prop_27 = (0))) Then  ' @0x50
            var_seg16_0070.prop_27 = var_seg16_0076.prop_02  ' @0x64
        End If
        If ((var_seg16_0070.prop_1b = (var_seg16_0070.prop_17 - 1))) Then  ' @0x7a
            var_seg16_0070.method_2("")  ' @0x98；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_0070.prop_1b = (var_seg16_0070.prop_17 - 1)  ' @0xc4
            var_seg16_0070.prop_1c = 1  ' @0xdc
            var_seg16_0070.prop_27 = var_seg16_007c.prop_02  ' @0xea
            var_seg16_0070.prop_1b = (var_seg16_0070.prop_17 - 2)  ' @0xfc
        End If
    Else
        var_seg16_0070.prop_27 = LoadPicture("")  ' @0x11e
    End If
    var_seg16_0070.prop_1c = 1  ' @0x142
End Sub

Sub Addl_Sel_Box_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (((var_seg16_006a.prop_19 = Len(var_seg16_006a)) And (local_0080 = 46))) Then  ' @0x158
        var_seg16_006a = ""  ' @0x180
    End If
End Sub

Sub Addl_Sel_Box_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0084 = 13)) Then  ' @0x19e
        local_0084 = 0  ' @0x1ae
    End If
End Sub

Function SQLForm_Proc4(ByVal arg1 As Integer) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x644  ' @0x1c2
    local_008c = var_seg16_0070.prop_1b  ' @0x1c8
    local_0090 = var_seg16_0070.prop_1c  ' @0x1d6
    If ((local_008a < 0)) = False Then GoTo @0x416  ' 保留標籤：target_mid_stmt；@0x1e4
    var_seg16_0070.method_2("", (local_008c + local_008a))  ' @0x1f2；method_2 推定 AddItem（Tier B 名稱）
    For var_seg16_0094 = (0) To 8  ' @0x228
        var_seg16_0070.prop_1b = (local_008c + 1)  ' @0x23c
        var_seg16_0070.prop_1c = local_0094  ' @0x250
        If ((local_0094 = (0))) = False Then GoTo @0x294  ' 保留標籤：target_mid_stmt；@0x25e
        If ((var_seg16_0070.prop_27 <> (0))) Then  ' @0x26e
            local_0098 = 1  ' @0x282
        End If
        GoTo Label_02ca  ' 保留標籤：branch_semantics_unverified；@0x290
        If ((local_0094 = 1)) = False Then GoTo Label_02ca  ' 保留標籤：unreachable_part
        If ((var_seg16_0070.prop_27 <> (0))) Then  ' @0x2a4
            local_009c = 1  ' @0x2b8
        End If
        Label_02ca:  ' 保留標籤（結構化證據不足）
        local_00a0 = var_seg16_0070  ' @0x2ca
        var_seg16_0070.prop_1b = (local_008c + local_008a)  ' @0x2d4
        var_seg16_0070 = local_00a0  ' @0x2ea
        If ((local_0094 = (0))) = False Then GoTo @0x32e  ' 保留標籤：target_mid_stmt；@0x2f4
        If ((local_0098 = 1)) Then  ' @0x304
            var_seg16_0070.prop_27 = var_seg16_0076.prop_02  ' @0x314
        End If
        GoTo Label_0368  ' 保留標籤：branch_semantics_unverified；@0x32a
        If ((local_0094 = 1)) = False Then GoTo Label_0368  ' 保留標籤：unreachable_part
        If ((local_009c = 1)) Then  ' @0x33e
            var_seg16_0070.prop_27 = var_seg16_007c.prop_02  ' @0x34e
        End If
    Next var_seg16_0094  ' @0x368
    var_seg16_0070.method_3((local_008c + 1))  ' @0x374；method_3 推定 RemoveItem（Tier B 名稱）
    var_seg16_0070.prop_1c = (0)  ' @0x39e
    For var_seg16_0094 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x3ac
        var_seg16_0070.prop_1b = local_0094  ' @0x3ca
        var_seg16_0070 = local_0094  ' @0x3d8
    Next var_seg16_0094  ' @0x3e2
    var_seg16_0070.prop_1b = (local_008c + local_008a)  ' @0x3ee
    var_seg16_0070.prop_1c = local_0090  ' @0x404
    GoTo @0x644  ' 保留標籤：branch_semantics_unverified；@0x412
    If ((local_008a > 0)) = False Then GoTo @0x644  ' 保留標籤：unreachable_part
    var_seg16_0070.method_2("", ((local_008c + local_008a) + 1))  ' @0x424；method_2 推定 AddItem（Tier B 名稱）
    For var_seg16_0094 = (0) To 8  ' @0x460
        var_seg16_0070.prop_1b = local_008c  ' @0x474
        var_seg16_0070.prop_1c = local_0094  ' @0x482
        If ((local_0094 = (0))) = False Then GoTo @0x4c6  ' 保留標籤：target_mid_stmt；@0x490
        If ((var_seg16_0070.prop_27 <> (0))) Then  ' @0x4a0
            local_0098 = 1  ' @0x4b4
        End If
        GoTo Label_04fc  ' 保留標籤：branch_semantics_unverified；@0x4c2
        If ((local_0094 = 1)) = False Then GoTo Label_04fc  ' 保留標籤：unreachable_part
        If ((var_seg16_0070.prop_27 <> (0))) Then  ' @0x4d6
            local_009c = 1  ' @0x4ea
        End If
        Label_04fc:  ' 保留標籤（結構化證據不足）
        local_00a0 = var_seg16_0070  ' @0x4fc
        var_seg16_0070.prop_1b = ((local_008c + local_008a) + 1)  ' @0x506
        var_seg16_0070 = local_00a0  ' @0x522
        If ((local_0094 = (0))) = False Then GoTo @0x566  ' 保留標籤：target_mid_stmt；@0x52c
        If ((local_0098 = 1)) Then  ' @0x53c
            var_seg16_0070.prop_27 = var_seg16_0076.prop_02  ' @0x54c
        End If
        GoTo Label_05a0  ' 保留標籤：branch_semantics_unverified；@0x562
        If ((local_0094 = 1)) = False Then GoTo Label_05a0  ' 保留標籤：unreachable_part
        If ((local_009c = 1)) Then  ' @0x576
            var_seg16_0070.prop_27 = var_seg16_007c.prop_02  ' @0x586
        End If
    Next var_seg16_0094  ' @0x5a0
    var_seg16_0070.method_3(local_008c)  ' @0x5ac；method_3 推定 RemoveItem（Tier B 名稱）
    var_seg16_0070.prop_1c = (0)  ' @0x5d0
    For var_seg16_0094 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x5de
        var_seg16_0070.prop_1b = local_0094  ' @0x5fc
        var_seg16_0070 = local_0094  ' @0x60a
    Next var_seg16_0094  ' @0x614
    var_seg16_0070.prop_1b = (local_008c + 1)  ' @0x620
    var_seg16_0070.prop_1c = local_0090  ' @0x634
End Function

Function SQLForm_Proc5() As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error Resume Next  ' @0x65a
    var_seg16_00b0.method_2("")  ' @0x660；method_2 推定 AddItem（Tier B 名稱）
    var_seg16_00b0.method_2("")  ' @0x68c；method_2 推定 AddItem（Tier B 名稱）
    var_seg16_00b0.method_2("")  ' @0x6b8；method_2 推定 AddItem（Tier B 名稱）
    var_seg16_00b0.method_2("")  ' @0x6e4；method_2 推定 AddItem（Tier B 名稱）
    var_seg16_00b0.method_2("")  ' @0x710；method_2 推定 AddItem（Tier B 名稱）
    For var_seg16_00b4 = 1 To UBound(var_seg16_00b8)  ' @0x73c
        local_00be = var_seg16_00b8(local_00b4, 4)  ' @0x756
        If ((local_00be <> "")) Then  ' @0x76a
            var_seg16_00b0.prop_1c = (var_seg16_00b8(local_00b4, 1) - 1)  ' @0x782
            local_00a8 = 0#  ' @0x7a0
            local_00aa = 0#  ' @0x7a8
            local_00ac = 999999999999.0#  ' @0x7b0
            local_00c2 = (0)  ' @0x7c0
            local_00c6 = var_seg16_00b8(local_00b4, 3)  ' @0x7ca
            If ((local_00c6 = "")) Then  ' @0x7de
                local_00c6 = "#,##0.##"  ' @0x7f6
            End If
            If ((local_00be = "Sum")) = False Then GoTo @0x8ce  ' 保留標籤：target_mid_stmt；@0x814
            For var_seg16_00ca = 1 To (var_seg16_00b0.prop_17 - 7)  ' @0x82e
                var_seg16_00b0.prop_1b = local_00ca  ' @0x84c
                If ((var_seg16_00b0 <> 0)) Then  ' @0x85a
                    local_00a8 = (var_seg16_00a8 + var_seg16_00b0)  ' @0x866
                End If
            Next var_seg16_00ca  ' @0x87e
            var_seg16_00b0.prop_1b = (var_seg16_00b0.prop_17 - 5)  ' @0x88a
            var_seg16_00b0 = ("Sum " & Format$(var_seg16_00a8, local_00c6))  ' @0x8a2
            GoTo Label_0e50  ' 保留標籤：branch_semantics_unverified；@0x8ca
            If ((local_00be = "Max")) = False Then GoTo @0x996  ' 保留標籤：unreachable_part
            For var_seg16_00ca = 1 To (var_seg16_00b0.prop_17 - 7)  ' @0x8e8
                var_seg16_00b0.prop_1b = local_00ca  ' @0x906
                If ((var_seg16_00b0 <> 0)) Then  ' @0x914
                    If ((var_seg16_00b0 > var_seg16_00aa)) Then  ' @0x920
                        local_00aa = var_seg16_00b0  ' @0x932
                    End If
                End If
            Next var_seg16_00ca  ' @0x946
            var_seg16_00b0.prop_1b = (var_seg16_00b0.prop_17 - 5)  ' @0x952
            var_seg16_00b0 = ("Max " & Format$(var_seg16_00aa, local_00c6))  ' @0x96a
            GoTo Label_0e50  ' 保留標籤：branch_semantics_unverified；@0x992
            If ((local_00be = "Min")) = False Then GoTo @0xa60  ' 保留標籤：unreachable_part
            For var_seg16_00ca = 1 To (var_seg16_00b0.prop_17 - 7)  ' @0x9b0
                var_seg16_00b0.prop_1b = local_00ca  ' @0x9ce
                If ((var_seg16_00b0 <> 0)) Then  ' @0x9dc
                    If ((var_seg16_00b0 < var_seg16_00ac)) Then  ' @0x9e8
                        local_00ac = var_seg16_00b0  ' @0x9fc
                    End If
                End If
            Next var_seg16_00ca  ' @0xa10
            var_seg16_00b0.prop_1b = (var_seg16_00b0.prop_17 - 5)  ' @0xa1c
            var_seg16_00b0 = ("Min " & Format$(var_seg16_00ac, local_00c6))  ' @0xa34
            GoTo Label_0e50  ' 保留標籤：branch_semantics_unverified；@0xa5c
            If ((local_00be = "Avg")) = False Then GoTo @0xb30  ' 保留標籤：unreachable_part
            For var_seg16_00ca = 1 To (var_seg16_00b0.prop_17 - 7)  ' @0xa7a
                var_seg16_00b0.prop_1b = local_00ca  ' @0xa98
                If ((var_seg16_00b0 <> 0)) Then  ' @0xaa6
                    local_00a8 = (var_seg16_00a8 + var_seg16_00b0)  ' @0xab2
                    local_00c2 = (local_00c2 + 1)  ' @0xac6
                End If
            Next var_seg16_00ca  ' @0xada
            var_seg16_00b0.prop_1b = (var_seg16_00b0.prop_17 - 5)  ' @0xae6
            var_seg16_00b0 = ("Avg " & Format$((var_seg16_00a8 / local_00c2), local_00c6))  ' @0xafe
            GoTo Label_0e50  ' 保留標籤：branch_semantics_unverified；@0xb2c
            If ((local_00be = "Count")) = False Then GoTo @0xbfc  ' 保留標籤：unreachable_part
            For var_seg16_00ca = 1 To (var_seg16_00b0.prop_17 - 7)  ' @0xb4c
                var_seg16_00b0.prop_1b = local_00ca  ' @0xb6a
                If ((var_seg16_00b0 <> "")) Then  ' @0xb78
                    local_00c2 = (local_00c2 + 1)  ' @0xb90
                End If
            Next var_seg16_00ca  ' @0xba4
            var_seg16_00b0.prop_1b = (var_seg16_00b0.prop_17 - 5)  ' @0xbb0
            var_seg16_00b0 = ("Count " & Format$(local_00c2, "#,##0"))  ' @0xbc8
            GoTo Label_0e50  ' 保留標籤：branch_semantics_unverified；@0xbf8
            If ((local_00be = "All")) = False Then GoTo Label_0e50  ' 保留標籤：unreachable_part
            For var_seg16_00ca = 1 To (var_seg16_00b0.prop_17 - 7)  ' @0xc16
                var_seg16_00b0.prop_1b = local_00ca  ' @0xc34
                If ((var_seg16_00b0 <> 0)) = False Then GoTo @0xcbc  ' 保留標籤：target_mid_stmt；@0xc42
                local_00a8 = (var_seg16_00a8 + var_seg16_00b0)  ' @0xc4e
                local_00c2 = (local_00c2 + 1)  ' @0xc62
                If ((var_seg16_00b0 < var_seg16_00ac)) Then  ' @0xc72
                    local_00ac = var_seg16_00b0  ' @0xc86
                End If
                If ((var_seg16_00b0 > var_seg16_00aa)) Then  ' @0xc96
                    local_00aa = var_seg16_00b0  ' @0xca8
                End If
                GoTo Label_0ce8  ' 保留標籤：branch_semantics_unverified；@0xcb8
                If ((var_seg16_0070 <> "")) = False Then GoTo Label_0ce8  ' 保留標籤：unreachable_part
                local_00ce = (local_00ce + 1)  ' @0xcd4
            Next var_seg16_00ca  ' @0xce8
            var_seg16_00b0.prop_1b = (var_seg16_00b0.prop_17 - 5)  ' @0xcf4
            var_seg16_00b0 = ("Sum " & Format$(var_seg16_00a8, local_00c6))  ' @0xd0c
            var_seg16_00b0.prop_1b = (var_seg16_00b0.prop_17 - 4)  ' @0xd34
            var_seg16_00b0 = ("Max " & Format$(var_seg16_00aa, local_00c6))  ' @0xd4c
            var_seg16_00b0.prop_1b = (var_seg16_00b0.prop_17 - 3)  ' @0xd74
            var_seg16_00b0 = ("Min " & Format$(var_seg16_00ac, local_00c6))  ' @0xd8c
            var_seg16_00b0.prop_1b = (var_seg16_00b0.prop_17 - 2)  ' @0xdb4
            var_seg16_00b0 = ("Avg " & Format$((var_seg16_00a8 / local_00c2), local_00c6))  ' @0xdcc
            var_seg16_00b0.prop_1b = (var_seg16_00b0.prop_17 - 1)  ' @0xdfa
            var_seg16_00b0 = ("Count " & Format$((local_00c2 + local_00ce), "#,##0"))  ' @0xe12
        End If
    Next var_seg16_00b4  ' @0xe50
    Err = 0  ' @0xe5c
    If ((Err <> 0)) Then  ' @0xe68
        MsgBox (Error$(Err) & "Error in summary calculation"), 0, -1  ' @0xe74
    End If
End Function

Sub Checkmarkbutton_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_00d2 = 0)) Then  ' @0xec0
        var_seg16_00dc((0)).prop_02 = var_seg16_00d6.prop_02  ' @0xece
        For var_seg16_00e0 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0xee6
            var_seg16_0070.prop_1c = 1  ' @0xf04
            var_seg16_0070.prop_1b = local_00e0  ' @0xf12
            If ((LTrim$(var_seg16_0070) <> "")) Then  ' @0xf20
                var_seg16_0070.prop_1c = (0)  ' @0xf40
                var_seg16_0070.prop_27 = var_seg16_0076.prop_02  ' @0xf4e
            End If
        Next var_seg16_00e0  ' @0xf64
    Else
        var_seg16_00dc(1).prop_02 = var_seg16_00e6.prop_02  ' @0xf76
        For var_seg16_00e0 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0xf8e
            var_seg16_0070.prop_1b = local_00e0  ' @0xfac
            var_seg16_0070.prop_1c = (0)  ' @0xfba
            var_seg16_0070.prop_27 = LoadPicture(frame_space)  ' @0xfc8
            var_seg16_0070.prop_1c = 2  ' @0xfe2
            If ((var_seg16_0070 = "")) Then  ' @0xff0
                var_seg16_0070.prop_1c = 6  ' @0x1008
                var_seg16_0070 = ""  ' @0x1016
                var_seg16_0070.prop_1c = 7  ' @0x1028
                var_seg16_0070 = ""  ' @0x1036
                var_seg16_0070.prop_1c = 8  ' @0x1048
                var_seg16_0070 = ""  ' @0x1056
            End If
        Next var_seg16_00e0  ' @0x106c
    End If
End Sub

Sub Checkmarkbutton_MouseDown(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_00ea = 0)) Then  ' @0x1084
        var_seg16_00dc((0)).prop_02 = var_seg16_00f6.prop_02  ' @0x1092
    Else
        var_seg16_00dc(1).prop_02 = var_seg16_00fc.prop_02  ' @0x10b0
    End If
End Sub

Sub Checkmarkbutton_MouseMove(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0100 = 0)) Then  ' @0x10d4
        var_seg16_0064 = "All checked"  ' @0x10e2
    Else
        var_seg16_0064 = "All un-checked"  ' @0x1104
    End If
    var_seg16_0064.prop_0a = -1  ' @0x1128
End Sub

Sub Clearbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_0112.prop_02 = var_seg16_010c.prop_02  ' @0x113e
    Call SQLForm_Proc14()  ' @0x1150
End Sub

Sub Clearbutton_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg16_0112.prop_02 = var_seg16_0120.prop_02  ' @0x1160
End Sub

Sub Clearbutton_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg16_0064 = "Clear screen"  ' @0x117a
    var_seg16_0064.prop_0a = -1  ' @0x1198
End Sub

Sub clearmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call SQLForm_Proc14()  ' @0x11ae
End Sub

Sub SQLForm_Proc13()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x11be
    var_seg16_012e.method_12()  ' @0x11c4；method_12 推定 Clear（Tier B 名稱）
    var_seg16_0134 = ""  ' @0x11e2
    var_seg16_012e.prop_09 = (0)  ' @0x11f4
    var_seg16_013a.method_12()  ' @0x1202；method_12 推定 Clear（Tier B 名稱）
    var_seg16_0140.prop_09 = (0)  ' @0x1220
    var_seg16_006a = ""  ' @0x122e
    var_seg16_006a.prop_09 = (0)  ' @0x1240
    var_seg16_0146 = ""  ' @0x124e
    var_seg16_0146.prop_09 = (0)  ' @0x1260
    var_seg16_00b0.prop_17 = 2  ' @0x126e
    var_seg16_00b0.prop_18 = 1  ' @0x127c
    var_seg16_00b0.prop_1b = (0)  ' @0x128a
    var_seg16_00b0.prop_1c = (0)  ' @0x1298
    var_seg16_00b0 = ""  ' @0x12a6
    var_seg16_00b0.prop_1b = 1  ' @0x12b8
    var_seg16_00b0 = ""  ' @0x12c6
    var_seg16_014c = ""  ' @0x12d8
    var_seg16_0152.prop_0a = (0)  ' @0x12ea
    var_seg16_00b0.prop_09 = (0)  ' @0x12f8
    var_seg16_014c.prop_09 = (0)  ' @0x1306
    var_seg16_0158.prop_05 = (0)  ' @0x1314
    var_seg16_015e.prop_05 = (0)  ' @0x1322
End Sub

Sub SQLForm_Proc14()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0x1748  ' @0x1338
    Call SQLForm_Proc13()  ' @0x133e
    var_seg16_0070.prop_17 = 2  ' @0x1346
    If ((Left$(var_seg16_0166, 6) = "access")) Then  ' @0x1354
        Call dispatch_46(-1, frame_space, frame_space)  ' @0x137e；堆疊殘留 2 個運算式（跨敘述延續或遺失未區分）
    Else
        Call dispatch_46(var_seg16_016e, 0, -1, var_seg16_0166)  ' @0x13a4
    End If
    local_0172 = (("Select * from [" & var_seg16_0170) & "]")  ' @0x13ca
    dispatch_46(var_seg16_016e, 0, -1, var_seg16_0166).method_26(global_016c)  ' @0x13fe；method id 原始編碼 0xc01a
    global_016c.prop_06  ' @0x142c
    var_seg16_0001.prop_07  ' partial @0x143c；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    If ((global_017c.prop_00 < 13)) Then  ' @0x1452
        var_seg16_0070.prop_07 = ((global_017c.prop_00 + 1) * 240)  ' @0x1468
    Else
        var_seg16_0070.prop_07 = (13 * 240)  ' @0x1490
    End If
    var_seg16_00b0.prop_05 = ((var_seg16_0070.prop_05 + var_seg16_0070.prop_07) + 252)  ' @0x14aa
    var_seg16_014c.prop_05 = ((var_seg16_0070.prop_05 + var_seg16_0070.prop_07) + 252)  ' @0x14ce
    var_seg16_0152.prop_06 = (var_seg16_0070.prop_05 + var_seg16_0070.prop_07)  ' @0x14f2
    var_seg16_006a.prop_05 = (var_seg16_0070.prop_05 + var_seg16_0070.prop_07)  ' @0x150e
    var_seg16_0146.prop_05 = (var_seg16_0070.prop_05 + var_seg16_0070.prop_07)  ' @0x152a
    var_seg16_013a.prop_05 = (var_seg16_0070.prop_05 + var_seg16_0070.prop_07)  ' @0x1546
    var_seg16_006a.prop_04 = 615  ' @0x1562
    var_seg16_0146.prop_04 = 5640  ' @0x1572
    var_seg16_013a.prop_04 = 3960  ' @0x1582
    var_seg16_00b0.prop_07 = ((global_0180.prop_08 - var_seg16_00b0.prop_05) - 360)  ' @0x1592
    For var_seg16_0182 = 1 To global_017c.prop_00  ' @0x15b6
        local_0186 = var_seg16_0001.prop_04  ' @0x15ce
        var_seg16_0070.method_2("")  ' @0x15e8；method_2 推定 AddItem（Tier B 名稱）
        var_seg16_0070.prop_1b = (local_0182 + 1)  ' @0x1614
        var_seg16_0070.prop_1c = 1  ' @0x1628
        var_seg16_0070 = local_0186  ' @0x1636
        var_seg16_0070.prop_1c = (0)  ' @0x1640
        var_seg16_0070.prop_27 = var_seg16_0076.prop_02  ' @0x164e
    Next var_seg16_0182  ' @0x1660
    var_seg16_0070.method_2("")  ' @0x166c；method_2 推定 AddItem（Tier B 名稱）
    var_seg16_0070.prop_1b = (var_seg16_0070.prop_17 - 1)  ' @0x1698
    var_seg16_0070.prop_1c = 1  ' @0x16b0
    var_seg16_0070.prop_27 = var_seg16_007c.prop_02  ' @0x16be
    var_seg16_0070.method_3(1)  ' @0x16d0；method_3 推定 RemoveItem（Tier B 名稱）
    var_seg16_0070.prop_1c = (0)  ' @0x16f0
    For var_seg16_0182 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x16fe
        var_seg16_0070.prop_1b = local_0182  ' @0x171c
        var_seg16_0070 = local_0182  ' @0x172a
    Next var_seg16_0182  ' @0x1734
    global_018a = 0  ' @0x1740
    If ((Err <> 0)) Then  ' @0x1750
        MsgBox ((((((((Error$(Err) & " ") & var_seg16_0166) & Chr$(13)) & Chr$(10)) & "(creategrid)") & Chr$(13)) & Chr$(10)) & "Please read the README.TXT file"), 0, -1  ' @0x175c
    End If
    var_seg16_0070.method_2("")  ' @0x17f4
End Sub

Sub crosstabsubmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1800
    global_018c = 1  ' @0x1806
    global_0190.method_15(1)  ' @0x180e；method_15 推定 Show（Tier B 名稱）
    If ((local_0192 = "error")) Then  ' @0x182e
        var_seg16_0198 = (0)  ' @0x184a
    Else
        local_019c = SQLForm_Proc78(2)  ' @0x185e；間接呼叫 id2 模板命中 desc=0x3348
        Call runSQL_Click()  ' partial @0x186e；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留至程序尾未消費，降 partial（第十一輪 D）
    End If
End Sub

Function SQLForm_Proc16() As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x18bc
    For var_seg16_01a8 = 1 To (var_seg16_00b0.prop_18 - 1)  ' @0x18c2
        var_seg16_00b0.prop_1c = local_01a8  ' @0x18e0
        For var_seg16_01ac = 1 To (var_seg16_00b0.prop_17 - 2)  ' @0x18ee
            var_seg16_00b0.prop_1b = local_01ac  ' @0x190c
            var_seg16_00b0 = Format$(var_seg16_00b0, var_seg16_01b0)  ' @0x191a
        Next var_seg16_01ac  ' @0x192e
    Next var_seg16_01a8  ' @0x193a
End Function

Sub SQLForm_Proc17()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg16_0070.prop_1c = 4  ' @0x194e
    If ((var_seg16_0070 = "")) Then  ' @0x195c
        var_seg16_0070.prop_1c = 1  ' @0x1974
        local_01b2 = InStr(var_seg16_0070, ".")  ' @0x1982
        If ((local_01b2 = (0))) Then  ' @0x199a
            local_01b6 = var_seg16_0170  ' @0x19aa
            local_01ba = var_seg16_0070  ' @0x19b4
        Else
            local_01b6 = Left$(var_seg16_0070, (local_01b2 - 1))  ' @0x19c4
            local_01ba = Mid$(var_seg16_0070, (local_01b2 + 1))  ' @0x19e2
        End If
        var_seg16_0001.prop_07  ' partial @0x1a04；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
        local_01be = var_seg16_0001.prop_03  ' @0x1a1a
        var_seg16_0070.prop_1c = 4  ' @0x1a2e
        If ((local_01be < 9)) = False Then GoTo @0x1a68  ' 保留標籤：target_mid_stmt；@0x1a3c
        var_seg16_0070 = "=   Is"  ' @0x1a4c
        GoTo Label_1aa0  ' 保留標籤：branch_semantics_unverified；@0x1a64
        If (((local_01be = 10) Or (local_01be = 12))) = False Then GoTo Label_1aa0  ' 保留標籤：unreachable_part
        var_seg16_0070 = "LIKE"  ' @0x1a86
        Label_1aa0:  ' 保留標籤（結構化證據不足）
        Call SQLForm_Proc35()  ' @0x1aa0
    End If
End Sub

Sub SQLForm_Proc18()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0x2124  ' @0x1ab4
    global_01c2 = 0  ' @0x1aba
    local_01c4 = (0)  ' @0x1ac2
    var_seg16_0198 = 11  ' @0x1acc
    var_seg16_006a.prop_09 = (0)  ' @0x1ad8
    var_seg16_0146.prop_09 = (0)  ' @0x1ae6
    var_seg16_013a.prop_09 = (0)  ' @0x1af4
    var_seg16_00b0.method_2("")  ' @0x1b02；method_2 推定 AddItem（Tier B 名稱）
    var_seg16_00b0.prop_1b = 1  ' @0x1b2e
    For var_seg16_01c8 = 1 To (var_seg16_00b0.prop_17 - 2)  ' @0x1b3c
        var_seg16_00b0.method_3(1)  ' @0x1b5a；method_3 推定 RemoveItem（Tier B 名稱）
    Next var_seg16_01c8  ' @0x1b7a
    local_01d0 = global_01ce.prop_10.prop_00  ' @0x1b86
    var_seg16_00b0.prop_18 = local_01d0  ' @0x1b98
    var_seg16_00b0.prop_1b = (0)  ' @0x1ba6
    For var_seg16_01c8 = (0) To (local_01d0 - 1)  ' @0x1bb4
        var_seg16_00b0.prop_1c = local_01c8  ' @0x1bce
        var_seg16_00b0 = global_01ce.prop_10(local_01c8).prop_04  ' @0x1bdc
        var_seg16_00b0.prop_1f = 1200  ' @0x1bf4
        local_01d4 = (local_01d4 + 1200)  ' @0x1c0a
        If ((global_01ce.prop_10(local_01c8).prop_06 > 12)) Then  ' @0x1c1c
            var_seg16_00b0.prop_1f = 2400  ' @0x1c3c
            local_01d4 = (local_01d4 + 1200)  ' @0x1c52
        End If
        If ((global_01ce.prop_10(local_01c8).prop_03 <= 7)) Then  ' @0x1c68
            var_seg16_00b0.prop_20 = 1  ' @0x1c86
        Else
            var_seg16_00b0.prop_20 = (0)  ' @0x1ca0
        End If
    Next var_seg16_01c8  ' @0x1cb8
    Do Until (global_01ce.prop_09)  ' @0x1cc4；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
        local_01c4 = (local_01c4 + 1)  ' @0x1cd2
        local_01d8 = (local_01d8 + 1)  ' @0x1ce2
        If ((local_01d8 = 50)) Then  ' @0x1cf2
            var_seg16_013a.method_12()  ' @0x1d04；method_12 推定 Clear（Tier B 名稱）
            global_01de = (local_01c4 & " records found.  Stop anytime by pressing the Esc key.")  ' @0x1d22
            local_01d8 = (0)  ' @0x1d74
            local_01e0 = Timer()  ' @0x1d7e
            If ((var_seg16_0058 = 1)) Then  ' @0x1d88
                global_01c2 = 1  ' @0x1d96
                Exit Do ' kind3c 落點迴圈出口  ' @0x1d9e；Exit kind 0x3c（Exit For/Do 依目標推定）
            End If
        End If
        For var_seg16_01c8 = (0) To (local_01d0 - 1)  ' @0x1dac
            If ((local_01c8 = (0))) Then  ' @0x1dc6
                If ((global_01ce.prop_10(local_01c8).prop_03 = 5)) Then  ' @0x1dd6
                    local_01e4 = Format$(var_seg16_01ce(local_01c8), "Standard")  ' @0x1df4
                Else
                    local_01e4 = var_seg16_01ce(local_01c8)  ' @0x1e20
                End If
            ElseIf ((global_01ce.prop_10(local_01c8).prop_03 = 5)) Then  ' @0x1e3a
                local_01e4 = ((local_01e4 & Chr$(9)) & Format$(var_seg16_01ce(local_01c8), "Standard"))  ' @0x1e58
            Else
                local_01e4 = ((local_01e4 & Chr$(9)) & var_seg16_01ce(local_01c8))  ' @0x1e92
            End If
        Next var_seg16_01c8  ' @0x1eb8
        var_seg16_00b0.method_2(local_01e4)  ' @0x1ec4；method_2 推定 AddItem（Tier B 名稱）
        global_01ce.method_33()  ' @0x1eec
    Loop  ' @0x1f0a
    If ((var_seg16_00b0.prop_17 > 2)) Then  ' @0x1f10
        var_seg16_00b0.method_2("")  ' @0x1f24；method_2 推定 AddItem（Tier B 名稱）
        var_seg16_00b0.method_3(1)  ' @0x1f50；method_3 推定 RemoveItem（Tier B 名稱）
    End If
    For var_seg16_01c8 = (0) To UBound(var_seg16_00b8)  ' @0x1f74
        If ((var_seg16_00b8(local_01c8, 4) <> "")) Then  ' @0x1f8e
            local_01e0 = SQLForm_Proc5()  ' @0x1fb0；間接呼叫 id2 模板命中 desc=0x2318
            GoTo Label_1fd4  ' 保留標籤：user_goto_or_exit_unknown；@0x1fbe
        End If
    Next var_seg16_01c8  ' @0x1fc8
    Label_1fd4:  ' 保留標籤（結構化證據不足）
    For var_seg16_01c8 = (0) To UBound(var_seg16_00b8)  ' @0x1fd4
        If ((var_seg16_00b8(local_01c8, 3) <> "")) Then  ' @0x1fee
            local_01e0 = SQLForm_Proc65()  ' @0x2010；間接呼叫 id2 模板命中 desc=0x3118
            GoTo Label_2034  ' 保留標籤：user_goto_or_exit_unknown；@0x201e
        End If
    Next var_seg16_01c8  ' @0x2028
    Label_2034:  ' 保留標籤（結構化證據不足）
    If (((var_seg16_01b0 = "") Or (var_seg16_01b0 = "(none)"))) Then  ' @0x2034
        GoTo Label_207e  ' 空 Then 本體（原 GoTo join）
    Else
        local_01e0 = SQLForm_Proc16()  ' @0x206c；間接呼叫 id2 模板命中 desc=0x25b8
    End If
    Label_207e:  ' 保留標籤（結構化證據不足）
    Call SQLForm_Proc73()  ' @0x207e
    var_seg16_0070.prop_1b = 1  ' @0x2086
    var_seg16_0070.prop_1c = (0)  ' @0x2094
    var_seg16_0070.prop_23 = 1  ' @0x20a2
    var_seg16_0070.prop_24 = 1  ' @0x20b0
    var_seg16_0070.prop_25 = (0)  ' @0x20be
    var_seg16_0070.prop_26 = (0)  ' @0x20cc
    var_seg16_0198 = (0)  ' @0x20da
    var_seg16_0152.prop_0a = -1  ' @0x20e4
    var_seg16_00b0.prop_09 = -1  ' @0x20f2
    var_seg16_0198 = (0)  ' @0x2100
    global_01de = ""  ' @0x210a
    Err = 0  ' @0x2120
    If ((Err <> 0)) Then  ' @0x212c
        If ((Err = 30009)) Then  ' @0x2138
            MsgBox "Capacity exceeded", 0, -1  ' @0x2146
        Else
            MsgBox (((Error$(Err) & Chr$(13)) & Chr$(13)) & " Error in SQL"), 0, -1  ' @0x216e
        End If
        var_seg16_0198 = (0)  ' @0x21b0
        global_01de = ""  ' @0x21ba
    End If
End Sub

Sub Editcopy_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x21e2
    global_01ea.method_12()  ' @0x21e8；method_12 推定 Clear（Tier B 名稱）
    If (var_seg16_01ee.prop_48) Then  ' @0x2206
        global_01ea.method_10(var_seg16_01ee)  ' @0x2214
    Else
        global_01ea.method_10(var_seg16_01ee.prop_01)  ' @0x2244
    End If
End Sub

Sub Editcut_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x227e
    global_01ea.method_12()  ' @0x2284；method_12 推定 Clear（Tier B 名稱）
    global_01ea.method_10(var_seg16_01ee.prop_01)  ' @0x22a2
    var_seg16_01ee = ""  ' @0x22d0
End Sub

Sub Editmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x22ee
    If ((global_01ea.method_8() <> "")) Then  ' @0x22f4；method id 原始編碼 0xc008
        If ((var_seg16_01ee.prop_03 = "editfield")) Then  ' @0x2326
            var_seg16_01f4.prop_05 = -1  ' @0x234a
        Else
            var_seg16_01f4.prop_05 = (0)  ' @0x235e
        End If
    Else
        var_seg16_01f4.prop_05 = (0)  ' @0x2376
    End If
    If ((var_seg16_01ee.prop_01 = "")) Then  ' @0x2388
        var_seg16_01fa.prop_05 = (0)  ' @0x23a4
        var_seg16_0200.prop_05 = (0)  ' @0x23b2
    Else
        var_seg16_01fa.prop_05 = -1  ' @0x23c6
        var_seg16_0200.prop_05 = -1  ' @0x23d4
    End If
    If ((sendmessage(var_seg16_01ee.prop_02, var_seg16_0204, 0, 0) <> 0)) Then  ' @0x23e6；間接呼叫 id2 模板命中 desc=0x108
        var_seg16_020a.prop_05 = -1  ' @0x2414
    Else
        var_seg16_020a.prop_05 = (0)  ' @0x2428
    End If
End Sub

Sub Editpaste_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x2442
    var_seg16_01ee = global_01ea.method_8()  ' @0x2448；method id 原始編碼 0xc008
    If ((var_seg16_01ee.prop_04 = 5)) Then  ' @0x2474
        Call SQLForm_Proc17()  ' @0x2488
    End If
End Sub

Sub edittag_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x249c
    var_seg16_00b0.prop_1c = (0)  ' @0x24a2
    For var_seg16_020e = var_seg16_00b0.prop_23 To var_seg16_00b0.prop_24  ' @0x24b0
        var_seg16_00b0.prop_1b = local_020e  ' @0x24cc
        var_seg16_00b0.prop_27 = var_seg16_0076.prop_02  ' @0x24da
    Next var_seg16_020e  ' @0x24ec
End Sub

Sub Editundo_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0214 = sendmessage(var_seg16_01ee.prop_02, var_seg16_0212, 0, 0)  ' @0x2500；間接呼叫 id2 模板命中 desc=0x108
End Sub

Sub exportclip_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x2532
    If ((((var_seg16_00b0.prop_24 - var_seg16_00b0.prop_23) < 1) And ((var_seg16_00b0.prop_26 - var_seg16_00b0.prop_25) < 1))) Then  ' @0x2538
        MsgBox "You must highlight the area of cells to be exported to the clipboard.", 0, -1  ' @0x2570
    Else
        For var_seg16_0218 = var_seg16_00b0.prop_23 To var_seg16_00b0.prop_24  ' @0x25d0
            var_seg16_00b0.prop_1b = local_0218  ' @0x25ec
            local_021c = ""  ' @0x25fa
            For var_seg16_0220 = var_seg16_00b0.prop_25 To var_seg16_00b0.prop_26  ' @0x260c
                var_seg16_00b0.prop_1c = local_0220  ' @0x2628
                local_0224 = global_01ce.prop_10(local_0220).prop_03  ' @0x2636
                If ((local_0224 < 8)) = False Then GoTo @0x267a  ' 保留標籤：target_mid_stmt；@0x264e
                local_021c = ((local_021c & var_seg16_00b0) & Chr$(9))  ' @0x265e
                GoTo Label_26cc  ' 保留標籤：branch_semantics_unverified；@0x2676
                If ((local_0224 = 8)) = False Then GoTo Label_26b0  ' 保留標籤：unreachable_part
                local_021c = ((local_021c & date_convert_id52(var_seg16_00b0)) & Chr$(9))  ' @0x268a
                GoTo Label_26cc  ' 保留標籤：user_goto_or_exit_unknown；@0x26aa
                Label_26b0:  ' 保留標籤（結構化證據不足）
                local_021c = ((local_021c & var_seg16_00b0) & Chr$(9))  ' @0x26b0
            Next var_seg16_0220  ' @0x26cc
            local_0228 = (((local_0228 & Left$(local_021c, (Len(local_021c) - 1))) & Chr$(13)) & Chr$(10))  ' @0x26d8
        Next var_seg16_0218  ' @0x2712
        global_01ea.method_12()  ' @0x271e；method_12 推定 Clear（Tier B 名稱）
        global_01ea.method_10(Left$(local_0228, (Len(local_0228) - 2)))  ' @0x273c
        Close  ' @0x277e
    End If
End Sub

Sub exportmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_022e.prop_1a = -1  ' @0x278c
    On Error GoTo @0x2c94  ' @0x279a
    var_seg16_022e.prop_06 = "Text Files (*.txt)|*.txt"  ' @0x27a0
    var_seg16_022e.prop_0d = 1  ' @0x27ce
    var_seg16_022e.prop_09 = global_0234.prop_02  ' @0x27dc
    var_seg16_022e.prop_07 = 2  ' @0x27ee
    On Error GoTo @0xfffe  ' @0x27fc
    If ((InStr(var_seg16_022e.prop_03, ".") = (0))) Then  ' @0x2802
        var_seg16_022e.prop_03 = (var_seg16_022e.prop_03 & ".txt")  ' @0x2824
    End If
    var_seg16_00b0.prop_1c = (0)  ' @0x284c
    local_0236 = (0)  ' @0x285a
    For var_seg16_023a = 1 To (var_seg16_00b0.prop_17 - 1)  ' @0x2864
        var_seg16_00b0.prop_1b = local_023a  ' @0x2882
        If ((var_seg16_00b0.prop_27 <> (0))) Then  ' @0x2890
            local_0236 = 1  ' @0x28a4
            GoTo Label_28c4  ' 保留標籤：user_goto_or_exit_unknown；@0x28ae
        End If
    Next var_seg16_023a  ' @0x28b8
    Label_28c4:  ' 保留標籤（結構化證據不足）
    If ((Dir$(var_seg16_022e.prop_03) > 0)) Then  ' @0x28c4
        If ((Err = 0)) Then  ' @0x28dc
            local_023e = (("File already exists.  OK to overwrite?" & Chr$(13)) & Chr$(10))  ' @0x28e8
            local_023e = (((local_023e & "Choose YES to OVERWRITE the existing file.") & Chr$(13)) & Chr$(10))  ' @0x2932
            local_023e = (((local_023e & "Choose NO to APPEND the data to the exiting file.") & Chr$(13)) & Chr$(10))  ' @0x2986
            local_023e = (local_023e & "Choose CANCEL to abort.")  ' @0x29e0
            local_023e = MsgBox(local_023e, 51, "Save")  ' @0x2a0e
            If ((local_023e = 2)) = False Then GoTo @0x2a4c  ' 保留標籤：target_mid_stmt；@0x2a32
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2a42
            GoTo @0x2ab2  ' 保留標籤：branch_semantics_unverified；@0x2a48
            If ((local_023e = 7)) = False Then GoTo @0x2a80  ' 保留標籤：unreachable_part
            local_0242 = FreeFile()  ' @0x2a5c
            Open var_seg16_022e.prop_03 For mode_8 As #local_0242  ' @0x2a66
            GoTo @0x2ab2  ' 保留標籤：branch_semantics_unverified；@0x2a7c
            If ((local_023e = 6)) = False Then GoTo @0x2ab2  ' 保留標籤：unreachable_part
            local_0242 = FreeFile()  ' @0x2a90
            Open var_seg16_022e.prop_03 For mode_2 As #local_0242  ' @0x2a9a
        Else
            local_0242 = FreeFile()  ' @0x2aba
            Open var_seg16_022e.prop_03 For mode_2 As #local_0242  ' @0x2ac4
        End If
    End If
    On Error GoTo @0xfffe  ' @0x2ae2
    For var_seg16_023a = 1 To (var_seg16_00b0.prop_17 - 2)  ' @0x2ae8
        var_seg16_00b0.prop_1b = local_023a  ' @0x2b06
        var_seg16_00b0.prop_1c = (0)  ' @0x2b14
        If (((local_0236 = 1) And (var_seg16_00b0.prop_27 = (0)))) Then  ' @0x2b22
            GoTo Label_2c7e  ' 空 Then 本體（原 GoTo join）
        Else
            local_0246 = ""  ' @0x2b48
            For var_seg16_024a = (0) To (var_seg16_00b0.prop_18 - 1)  ' @0x2b5a
                var_seg16_00b0.prop_1c = local_024a  ' @0x2b78
                local_024e = global_01ce.prop_10(local_024a).prop_03  ' @0x2b86
                If ((local_024e < 8)) = False Then GoTo @0x2bcc  ' 保留標籤：target_mid_stmt；@0x2b9e
                local_0246 = ((local_0246 & var_seg16_00b0) & Chr$(44))  ' @0x2bae
                GoTo Label_2c36  ' 保留標籤：branch_semantics_unverified；@0x2bc8
                If ((local_024e = 8)) = False Then GoTo Label_2c04  ' 保留標籤：unreachable_part
                local_0246 = ((local_0246 & date_convert_id52(var_seg16_00b0)) & Chr$(44))  ' @0x2bdc
                GoTo Label_2c36  ' 保留標籤：user_goto_or_exit_unknown；@0x2bfe
                Label_2c04:  ' 保留標籤（結構化證據不足）
                local_0246 = ((((local_0246 & Chr$(34)) & var_seg16_00b0) & Chr$(34)) & Chr$(44))  ' @0x2c04
            Next var_seg16_024a  ' @0x2c36
            local_0246 = Left$(local_0246, (Len(local_0246) - 1))  ' @0x2c42
            print_file.Print local_0246  ' @0x2c64
        End If
    Next var_seg16_023a  ' @0x2c7e
    Close  ' @0x2c8a
    Err = 0  ' @0x2c90
    If ((Err <> 0)) Then  ' @0x2c9c
        If ((Err <> 32755)) Then  ' @0x2ca8
            MsgBox Error$(Err), 0, -1  ' @0x2cb6
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Fileexit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
End Sub

Sub Filemenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg16_00b0.prop_17 > 2)) Then  ' @0x2ce8
        var_seg16_0254.prop_05 = -1  ' @0x2cfc
        var_seg16_025a.prop_05 = -1  ' @0x2d0a
        var_seg16_0260.prop_05 = -1  ' @0x2d18
        var_seg16_0266.prop_05 = -1  ' @0x2d26
    Else
        var_seg16_0254.prop_05 = (0)  ' @0x2d3a
        var_seg16_025a.prop_05 = (0)  ' @0x2d48
        var_seg16_0260.prop_05 = (0)  ' @0x2d56
        var_seg16_0266.prop_05 = (0)  ' @0x2d64
    End If
    If ((((var_seg16_00b0.prop_24 - var_seg16_00b0.prop_23) < 1) And ((var_seg16_00b0.prop_26 - var_seg16_00b0.prop_25) < 1))) Then  ' @0x2d76
        var_seg16_026c.prop_05 = (0)  ' @0x2dae
    Else
        var_seg16_026c.prop_05 = -1  ' @0x2dc2
    End If
    If ((LTrim$(var_seg16_014c) = "")) Then  ' @0x2dd4
        var_seg16_0272.prop_05 = (0)  ' @0x2df4
    Else
        var_seg16_0272.prop_05 = -1  ' @0x2e08
    End If
End Sub

Sub Fileopen_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x3162  ' @0x2e22
    var_seg16_022e.prop_1a = -1  ' @0x2e28
    var_seg16_022e.prop_09 = global_0234.prop_02  ' @0x2e36
    var_seg16_022e.prop_06 = "SQL Files(*.SQL)|*.SQL"  ' @0x2e48
    var_seg16_022e.prop_0d = 1  ' @0x2e74
    var_seg16_022e.prop_0b = (0)  ' @0x2e82
    var_seg16_022e.prop_07 = 1  ' @0x2e90
    local_0276 = FreeFile()  ' @0x2e9e
    Open var_seg16_022e.prop_03 For mode_1 As #local_0276  ' @0x2ea8
    Input #file, var_seg16_027a  ' @0x2ebe
    Input #file, var_seg16_027e  ' @0x2ed2
    Input #file, var_seg16_0282  ' @0x2ee6
    Input #file, var_seg16_0286  ' @0x2efa
    Input #file, var_seg16_028a  ' @0x2f0e
    var_seg16_00b8(current_flag, local_028a, current_flag, 4)  ' partial @0x2f22；bare_array_fragment，降 partial（第十三輪 E）；bare 殘留未出現在下句渲染，降 partial（第十二輪 E）
    Do
        For var_seg16_028e = (0) To 4  ' @0x2f3c
            Input #file, var_seg16_0292  ' @0x2f50
            If ((local_0292 = "SQLTEXT")) Then  ' @0x2f64
                Exit Do ' kind3c 落點迴圈出口  ' @0x2f82；Exit kind 0x3c（Exit For/Do 依目標推定）
            End If
            var_seg16_00b8(local_0296, local_028e) = local_0292  ' @0x2f8c
        Next var_seg16_028e  ' @0x2fa4
        local_0296 = (local_0296 + 1)  ' @0x2fb0
    Loop  ' @0x2fc0
    Do Until (file_eof_id91(local_0276))  ' @0x2fc6；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
        Input #file, var_seg16_0292  ' @0x2fd4
        local_029a = (((local_029a & local_0292) & Chr$(13)) & Chr$(10))  ' @0x2fe8
    Loop  ' @0x300a
    Close  ' @0x3010
    If ((local_027a <> var_seg16_016e)) Then  ' @0x3016
        local_029e = "yes"  ' @0x3026
        global_016e = local_027a  ' @0x303a
    End If
    If ((local_027e <> var_seg16_0168)) Then  ' @0x3048
        local_029e = "yes"  ' @0x3058
        global_0168 = local_027e  ' @0x306c
    End If
    If ((local_0282 <> var_seg16_0170)) Then  ' @0x307a
        local_029e = "yes"  ' @0x308a
        global_0170 = local_0282  ' @0x309e
    End If
    global_0166 = local_0286  ' @0x30ac
    If ((local_029e = "yes")) Then  ' @0x30b6
        global_02a2 = 1  ' @0x30d0
        Call Form_Activate()  ' @0x30d8
    End If
    var_seg16_014c = local_029a  ' @0x30e4
    var_seg16_0140.prop_09 = (0)  ' @0x30ee
    var_seg16_013a.method_12()  ' @0x30fc；method_12 推定 Clear（Tier B 名稱）
    var_seg16_014c.prop_09 = (0)  ' @0x311a
    var_seg16_013a.method_12().method_26(global_016c)  ' @0x3128；method id 原始編碼 0xc01a
    Call SQLForm_Proc18()  ' @0x315a
    If (((Err <> 0) And (Err <> 32755))) Then  ' @0x316a
        MsgBox Error$(Err), 0, -1  ' @0x3180
    End If
End Sub

Sub filesave_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x34b0  ' @0x31a2
    var_seg16_022e.prop_1a = -1  ' @0x31a8
    var_seg16_022e.prop_09 = global_0234.prop_02  ' @0x31b6
    var_seg16_022e.prop_06 = "SQL Files|*.SQL"  ' @0x31c8
    var_seg16_022e.prop_0d = 1  ' @0x31ec
    var_seg16_022e.prop_0b = (0)  ' @0x31fa
    var_seg16_022e.prop_07 = 2  ' @0x3208
    local_02a4 = InStr(var_seg16_022e.prop_03, ".")  ' @0x3216
    If ((local_02a4 = (0))) Then  ' @0x3232
        var_seg16_022e.prop_03 = (var_seg16_022e.prop_03 & ".sql")  ' @0x3242
    End If
    On Error GoTo @0xfffe  ' @0x326a
    local_02a8 = Dir$(var_seg16_022e.prop_03)  ' @0x3270
    If ((local_02a8 > (0))) = False Then GoTo Label_3302  ' 保留標籤：crossing_then_to_else；@0x3284
    If ((MsgBox((var_seg16_022e.prop_03 & " file already exists.  OK to over-write?"), 49, "Save") = 2)) = False Then GoTo Label_3302  ' 保留標籤：external_entry_into_body；@0x3294
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x32f4
    Label_3302:  ' 保留標籤（結構化證據不足）
    On Error GoTo @0x34b0  ' @0x3302
    local_02ac = FreeFile()  ' @0x3308
    Open var_seg16_022e.prop_03 For mode_2 As #local_02ac  ' @0x3312
    local_02b0 = ((var_seg16_016e & Chr$(13)) & Chr$(10))  ' @0x3328
    local_02b0 = (((local_02b0 & var_seg16_0168) & Chr$(13)) & Chr$(10))  ' @0x3344
    local_02b0 = (((local_02b0 & var_seg16_0170) & Chr$(13)) & Chr$(10))  ' @0x3366
    local_02b0 = (((local_02b0 & var_seg16_0166) & Chr$(13)) & Chr$(10))  ' @0x3388
    local_02b0 = (((local_02b0 & UBound(var_seg16_00b8)) & Chr$(13)) & Chr$(10))  ' @0x33aa
    For var_seg16_02b4 = (0) To UBound(var_seg16_00b8)  ' @0x33d2
        For var_seg16_02b8 = (0) To 4  ' @0x33ec
            local_02b0 = (((local_02b0 & var_seg16_00b8(local_02b4, local_02b8)) & Chr$(13)) & Chr$(10))  ' @0x3400
        Next var_seg16_02b8  ' @0x3430
    Next var_seg16_02b4  ' @0x343c
    local_02b0 = (((local_02b0 & "SQLTEXT") & Chr$(13)) & Chr$(10))  ' @0x3448
    local_02b0 = (local_02b0 & var_seg16_014c)  ' @0x3478
    print_file.Print local_02b0  ' @0x3488
    Close  ' @0x349e
    var_seg16_014c.prop_09 = (0)  ' @0x34a4
    If ((Err <> 0)) Then  ' @0x34b8
        MsgBox Error$(Err), 0, -1  ' @0x34c4
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Filterbox_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_0070.prop_1c = 5  ' @0x34e6
    var_seg16_0070 = var_seg16_0146  ' @0x34f4
End Sub

Sub Filterbox_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (((var_seg16_0146.prop_19 = Len(var_seg16_0146)) And (local_02bc = 46))) Then  ' @0x3506
        var_seg16_0146 = ""  ' @0x352e
    End If
    If ((local_02bc = 40)) = False Then GoTo @0x35c0  ' 保留標籤：target_mid_stmt；@0x3544
    If ((var_seg16_0070.prop_1b < (var_seg16_0070.prop_17 - 2))) Then  ' @0x3554
        var_seg16_0070.prop_1b = (var_seg16_0070.prop_1b + 1)  ' @0x3572
        var_seg16_0070.prop_23 = var_seg16_0070.prop_1b  ' @0x358a
        var_seg16_0070.prop_24 = var_seg16_0070.prop_1b  ' @0x359c
        var_seg16_0146 = var_seg16_0070  ' @0x35ae
    End If
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x35bc
    If ((local_02bc = 38)) = False Then GoTo @0x3632  ' 保留標籤：unreachable_part
    If ((var_seg16_0070.prop_1b > 1)) Then  ' @0x35d0
        var_seg16_0070.prop_1b = (var_seg16_0070.prop_1b - 1)  ' @0x35e4
        var_seg16_0070.prop_23 = var_seg16_0070.prop_1b  ' @0x35fc
        var_seg16_0070.prop_24 = var_seg16_0070.prop_1b  ' @0x360e
        var_seg16_0146 = var_seg16_0070  ' @0x3620
    End If
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x362e
    If ((local_02bc <> 46)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    Call SQLForm_Proc17()  ' @0x3642
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Filterbox_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_02c0 = 13)) Then  ' @0x3656
        local_02c0 = 0  ' @0x3666
    End If
End Sub

Sub filtermenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_0056 = 1  ' @0x367a
    global_018c = 1  ' @0x3682
    global_02c4.method_15(1)  ' @0x368a；method_15 推定 Show（Tier B 名稱）
    global_01ce.prop_0b = global_02c4.prop_03  ' @0x36aa
    global_01ce.method_26()  ' @0x36bc；method id 原始編碼 0xc01a
    Call SQLForm_Proc18()  ' @0x36e4
End Sub

Sub SQLForm_Proc35()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_02c6 = var_seg16_0070.prop_1b  ' @0x36f4
    local_02ca = var_seg16_0070.prop_1c  ' @0x3702
    local_02ce = (0)  ' @0x3710
    For var_seg16_02d2 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x371a
        var_seg16_0070.prop_1c = 4  ' @0x3738
        var_seg16_0070.prop_1b = local_02d2  ' @0x3746
        If ((var_seg16_0070 <> "")) Then  ' @0x3754
            If ((local_02ce = 1)) Then  ' @0x376c
                var_seg16_0070.prop_1c = 3  ' @0x377c
                If ((var_seg16_0070 = "")) Then  ' @0x378a
                    var_seg16_0070 = "And"  ' @0x37a2
                End If
            Else
                local_02ce = 1  ' @0x37c0
                var_seg16_0070.prop_1c = 3  ' @0x37ca
                var_seg16_0070 = ""  ' @0x37d8
            End If
        End If
    Next var_seg16_02d2  ' @0x37f2
    var_seg16_0070.prop_1b = local_02c6  ' @0x37fe
    var_seg16_0070.prop_1c = local_02ca  ' @0x380c
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg16_0056 = 1)) Then  ' @0x3822
        var_seg16_0056 = 0  ' @0x3830
    ElseIf (((var_seg16_0168 = "") Or (var_seg16_0170 = ""))) Then  ' @0x3842
        MsgBox "Please select database and table.", 0, -1  ' @0x386e
        global_0180.method_vt30()  ' @0x38a0；vtable offset 0x30 method，名稱未定
        global_02d8.method_15()  ' @0x38a8；method_15 推定 Show（Tier B 名稱）
    Else
        If ((global_02a2 = 1)) Then  ' @0x38d4
            global_02a2 = 0  ' @0x38e2
            Call SQLForm_Proc14()  ' @0x38ea
            var_seg16_0070.prop_1b = 1  ' @0x38f2
            var_seg16_0070.prop_1c = (0)  ' @0x3900
            If ((var_seg16_0170 <> "")) Then  ' @0x390e
                var_seg16_02dc = ("Query    Table: " & UCase$(var_seg16_0170))  ' @0x3926
            Else
                var_seg16_02dc = "Query"  ' @0x395c
            End If
            global_018a = 0  ' @0x3976
        End If
        var_seg16_00b0.method_4()  ' @0x3982
        Err = 0  ' @0x39a0
        If ((Err <> 0)) Then  ' @0x39ac
            MsgBox Error$(Err), 0, -1  ' @0x39b8
        End If
    End If
End Sub

Sub Form_Click()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_006a.prop_09 = (0)  ' @0x39da
    var_seg16_0146.prop_09 = (0)  ' @0x39e8
    var_seg16_013a.prop_09 = (0)  ' @0x39f6
    var_seg16_014c.prop_09 = (0)  ' @0x3a04
End Sub

Sub Form_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_02e0 = 27)) Then  ' @0x3a1a
        var_seg16_0058 = 1  ' @0x3a2a
    End If
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x3a3e
    local_02e4 = 8454143  ' @0x3a44
    var_seg16_02ee = (global_02ea.prop_03 - 1320)  ' @0x3a52
    var_seg16_02f4 = (global_02ea.prop_02 - 60)  ' @0x3a68
    var_seg16_02fa = (0)  ' @0x3a7e
    var_seg16_0300 = ((global_02ea.prop_02 - var_seg16_02f4) / 2)  ' @0x3a88
    var_seg16_00b0.prop_06 = (var_seg16_02f4 - 48)  ' @0x3aa4
    var_seg16_0070.prop_1b = (0)  ' @0x3aba
    var_seg16_0070.prop_1c = (0)  ' @0x3ac8
    var_seg16_0070 = "Select"  ' @0x3ad6
    var_seg16_0070.prop_1f = 600  ' @0x3aee
    var_seg16_0070.prop_20 = 1  ' @0x3b04
    var_seg16_0070.prop_1c = 1  ' @0x3b18
    var_seg16_0070 = "Source Expression"  ' @0x3b26
    var_seg16_0070.prop_1f = 2000  ' @0x3b48
    var_seg16_0070.prop_1c = 2  ' @0x3b5e
    var_seg16_0070 = "Summary"  ' @0x3b6c
    var_seg16_0070.prop_1f = 810  ' @0x3b84
    var_seg16_0070.prop_1c = 3  ' @0x3b9a
    var_seg16_0070 = "And/Or"  ' @0x3ba8
    var_seg16_0070.prop_1f = 660  ' @0x3bc0
    var_seg16_0070.prop_1c = 4  ' @0x3bd6
    var_seg16_0070 = "Filter Operator"  ' @0x3be4
    var_seg16_0070.prop_1f = 1440  ' @0x3c04
    var_seg16_0070.prop_1c = 5  ' @0x3c1a
    var_seg16_0070 = "Filter Expression"  ' @0x3c28
    var_seg16_0070.prop_1f = 1800  ' @0x3c4a
    var_seg16_0070.prop_1c = 6  ' @0x3c60
    var_seg16_0070 = "Sort"  ' @0x3c6e
    var_seg16_0070.prop_1f = 510  ' @0x3c84
    var_seg16_0070.prop_1c = 7  ' @0x3c9a
    var_seg16_0070 = "Format"  ' @0x3ca8
    var_seg16_0070.prop_1f = 720  ' @0x3cc0
    var_seg16_0070.prop_1c = 8  ' @0x3cd6
    var_seg16_0070 = "Total"  ' @0x3ce4
    var_seg16_0070.prop_1f = 510  ' @0x3cfa
    var_seg16_00dc(1).prop_03 = (var_seg16_00dc((0)).prop_03 + var_seg16_00dc((0)).prop_05)  ' @0x3d10
    var_seg16_0112.prop_03 = (var_seg16_00dc(1).prop_03 + var_seg16_00dc(1).prop_05)  ' @0x3d3e
    var_seg16_0306.prop_03 = (var_seg16_0112.prop_03 + var_seg16_0112.prop_05)  ' @0x3d66
    global_01de = "Specify query criteria and press F8 or green button."  ' @0x3d82
    local_030a = FreeFile()  ' @0x3dcc
    Err = 0  ' @0x3dd6
    local_030e = global_0234.prop_02  ' @0x3ddc
    If ((Right$(local_030e, 1) <> "\")) Then  ' @0x3dea
        local_030e = (local_030e & "\")  ' @0x3e0e
    End If
    Open (local_030e & "Links.txt") For mode_1 As #local_030a  ' @0x3e2a
    If ((Err = 0)) Then  ' @0x3e52
        local_0312 = 1  ' @0x3e5e
        Do Until (file_eof_id91(local_030a))  ' @0x3e68；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
            local_0312 = (local_0312 + 1)  ' @0x3e76
            Input #file, var_seg16_0316  ' @0x3e86
            var_seg16_031c(local_0312).method_vt2c()  ' @0x3e9a
            var_seg16_031c(local_0312).prop_03 = local_0316  ' @0x3ea8
        Loop  ' @0x3ebc
        Close  ' @0x3ec2
    End If
End Sub

Sub Form_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg16_0064 = ""  ' @0x3ed4
    var_seg16_0064.prop_0a = (0)  ' @0x3ee6
    var_seg16_0198 = (0)  ' @0x3ef4
End Sub

Sub graphsubmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (((var_seg16_00b0.prop_24 - var_seg16_00b0.prop_23) < 1)) Then  ' @0x3f06
        MsgBox "Please highligth the rows to be included in the graph.  A minimum of two rows are required.", 0, -1  ' @0x3f24
    Else
        global_032a.method_15()  ' @0x3f9a；method_15 推定 Show（Tier B 名稱）
    End If
End Sub

Sub SQLForm_Proc42()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0x43d6  ' @0x3fc4
    For var_seg16_032c = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x3fca
        var_seg16_0070.prop_1b = local_032c  ' @0x3fe8
        var_seg16_0070.prop_1c = 2  ' @0x3ff6
        If ((LTrim$(var_seg16_0070) <> "")) Then  ' @0x4004
            For var_seg16_0330 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x4024
                var_seg16_0070.prop_1c = (0)  ' @0x4042
                var_seg16_0070.prop_1b = local_0330  ' @0x4050
                If ((var_seg16_0070.prop_27 <> (0))) Then  ' @0x405e
                    var_seg16_00b8(local_0330, 2) = 1  ' @0x4072
                End If
            Next var_seg16_0330  ' @0x408a
            var_seg16_0070.prop_1b = local_032c  ' @0x4096
            var_seg16_0070.prop_1c = 5  ' @0x40a4
            If ((LTrim$(var_seg16_0070) <> "")) Then  ' @0x40b2
                local_0334 = var_seg16_0070  ' @0x40d2
                var_seg16_0070.prop_1c = 1  ' @0x40dc
                For var_seg16_0330 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x40ea
                    var_seg16_0070.prop_1b = local_0330  ' @0x4108
                    If ((InStr(UCase$(local_0334), UCase$(var_seg16_0070)) <> (0))) Then  ' @0x4116
                        var_seg16_00b8(local_0330, 2) = 1  ' @0x413c
                    End If
                Next var_seg16_0330  ' @0x4154
            End If
            GoTo Label_417a  ' 保留標籤：user_goto_or_exit_unknown；@0x4164
        End If
    Next var_seg16_032c  ' @0x416e
    Label_417a:  ' 保留標籤（結構化證據不足）
    local_0338 = (0)  ' @0x417a
    local_033c = (0)  ' @0x4184
    For var_seg16_032c = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x418e
        var_seg16_0070.prop_1b = local_032c  ' @0x41ac
        var_seg16_0070.prop_1c = 7  ' @0x41ba
        If ((LTrim$(var_seg16_0070) <> "")) Then  ' @0x41c8
            var_seg16_0070.prop_1c = 1  ' @0x41e8
            If ((LTrim$(var_seg16_0070) <> "")) Then  ' @0x41f6
                var_seg16_0070.prop_1c = (0)  ' @0x4216
                If ((var_seg16_0070.prop_27 <> (0))) Then  ' @0x4224
                    local_0338 = 1  ' @0x4238
                End If
                var_seg16_0070.prop_1c = 2  ' @0x4246
                If ((var_seg16_0070 <> "")) Then  ' @0x4254
                    local_033c = 1  ' @0x426c
                End If
                If (((local_0338 = 1) Or (local_033c = 1))) Then  ' @0x427a
                    var_seg16_0070.prop_1c = 7  ' @0x4296
                    var_seg16_00b8(local_032c, 3) = var_seg16_0070  ' @0x42a4
                End If
            End If
        End If
        var_seg16_0070.prop_1c = 8  ' @0x42c4
        If ((var_seg16_0070 <> "")) Then  ' @0x42d2
            var_seg16_0070.prop_1c = 1  ' @0x42ea
            If ((LTrim$(var_seg16_0070) <> "")) Then  ' @0x42f8
                var_seg16_0070.prop_1c = (0)  ' @0x4318
                If ((var_seg16_0070.prop_27 <> (0))) Then  ' @0x4326
                    local_0338 = 1  ' @0x433a
                End If
                var_seg16_0070.prop_1c = 2  ' @0x4348
                If ((var_seg16_0070 <> "")) Then  ' @0x4356
                    local_033c = 1  ' @0x436e
                End If
                If (((local_0338 = 1) Or (local_033c = 1))) Then  ' @0x437c
                    var_seg16_0070.prop_1c = 8  ' @0x4398
                    var_seg16_00b8(local_032c, 4) = var_seg16_0070  ' @0x43a6
                End If
            End If
        End If
    Next var_seg16_032c  ' @0x43c6
    Err = 0  ' @0x43d2
    If ((Err <> 0)) Then  ' @0x43de
        MsgBox (Error$(Err) & " groupby"), 0, -1  ' @0x43ea
    End If
End Sub

Sub helpsubmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{F1}", 0  ' @0x4422
End Sub

Sub hideSQL_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_014c.prop_09 = (0)  ' @0x443e
End Sub

Sub Linklist_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg16_012e.prop_09 = (0)  ' @0x4454
End Sub

Function SQLForm_Proc46() As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    For var_seg16_034c = (0) To (var_seg16_012e.prop_12 - 1)  ' @0x446a
        local_0350 = LTrim$(var_seg16_012e.prop_14(local_034c))  ' @0x4488
        local_0354 = InStr(local_0350, "]")  ' @0x44a4
        local_0358 = Left$(local_0350, local_0354)  ' @0x44bc
        local_0354 = InStr(2, local_0350, "=")  ' @0x44d4
        local_0350 = LTrim$(Mid$(local_0350, (local_0354 + 1)))  ' @0x44f0
        local_035c = Left$(local_0350, InStr(local_0350, "]"))  ' @0x4516
        local_0364 = InStr(UCase$(local_0360), UCase$(local_0358))  ' @0x453c
        If ((local_0364 = (0))) Then  ' @0x455c
            local_0360 = ((local_0360 & local_0358) & ",")  ' @0x456c
        End If
        local_0364 = InStr(UCase$(local_0360), UCase$(local_035c))  ' @0x458e
        If ((local_0364 = (0))) Then  ' @0x45ae
            local_0360 = ((local_0360 & local_035c) & ",")  ' @0x45be
        End If
    Next var_seg16_034c  ' @0x45e0
    local_0348 = local_0360  ' @0x45ec
End Function

Sub mastermenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_02d8.method_15()  ' @0x45fe；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuChangedb_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_02d8.method_15()  ' @0x4628；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnulinks_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0368 = 0)) = False Then GoTo @0x4690  ' 保留標籤：target_mid_stmt；@0x4652
    var_seg16_012e.method_12()  ' @0x4660；method_12 推定 Clear（Tier B 名稱）
    var_seg16_012e.prop_09 = (0)  ' @0x467e
    GoTo Label_486e  ' 保留標籤：branch_semantics_unverified；@0x468c
    If ((local_0368 = 1)) = False Then GoTo Label_46d8  ' 保留標籤：unreachable_part
    global_036a = ""  ' @0x469e
    global_036e.method_15()  ' @0x46b0；method_15 推定 Show（Tier B 名稱）
    GoTo Label_486e  ' 保留標籤：user_goto_or_exit_unknown；@0x46d2
    Label_46d8:  ' 保留標籤（結構化證據不足）
    local_0370 = var_seg16_031c(local_0368).prop_03  ' @0x46d8
    If ((Left$(local_0370, 1) <> "[")) = False Then GoTo Label_4760  ' 保留標籤：external_entry_into_body；@0x46ee
    MsgBox "Error in linked table format.  Bracket is missing.", 0, -1  ' @0x4712
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x4756
    Label_4760:  ' 保留標籤（結構化證據不足）
    If ((InStr(local_0370, ".") = (0))) = False Then GoTo Label_47d0  ' 保留標籤：external_entry_into_body；@0x4760
    MsgBox "Error in linked table format.  Period sign is missing.", 0, -1  ' @0x477e
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x47c6
    Label_47d0:  ' 保留標籤（結構化證據不足）
    If ((InStr(local_0370, "=") = (0))) = False Then GoTo Label_4842  ' 保留標籤：external_entry_into_body；@0x47d0
    MsgBox "Error in linked table format. Equal sign (=) is missing.", 0, -1  ' @0x47ee
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x4838
    Label_4842:  ' 保留標籤（結構化證據不足）
    var_seg16_012e.method_2(local_0370)  ' @0x4842；method_2 推定 AddItem（Tier B 名稱）
    Label_486e:  ' 保留標籤（結構化證據不足）
    local_0374 = var_seg16_012e.prop_12  ' @0x486e
    If ((local_0374 = (0))) = False Then GoTo @0x48aa  ' 保留標籤：target_mid_stmt；@0x487c
    var_seg16_0134 = "No links"  ' @0x488c
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x48a6
    If ((local_0374 = 1)) = False Then GoTo @0x48d6  ' 保留標籤：unreachable_part
    var_seg16_0134 = "1 link"  ' @0x48ba
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x48d2
    If ((local_0374 > 1)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    var_seg16_0134 = (local_0374 & " links")  ' @0x48e6
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub mnuRefine_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_01c2 = 1)) Then  ' @0x4910
        MsgBox "Refine is not available when the query is 'cut short'.", 0, -1  ' @0x491e
    End If
End Sub

Sub mnuRegistration_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_037a.method_15()  ' @0x4978；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuReportEnlarged_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_00b0.prop_05 = (0)  ' @0x49a2
    var_seg16_00b0.prop_07 = (global_02ea.prop_03 - 1640)  ' @0x49b0
End Sub

Sub mnuReportRegular_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_00b0.prop_05 = ((var_seg16_0070.prop_05 + var_seg16_0070.prop_07) + 252)  ' @0x49d2
    var_seg16_00b0.prop_07 = ((global_0180.prop_08 - var_seg16_00b0.prop_05) - 360)  ' @0x49f6
End Sub

Sub mnuRunReport_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call Reportbutton_Click()  ' @0x4a22
End Sub

Sub mnuSelectLinks_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_012e.prop_09 = -1  ' @0x4a32
End Sub

Sub mnuSequence_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x4b06  ' @0x4a48
    var_seg16_0070.prop_1c = 1  ' @0x4a4e
    global_037e.method_15(1)  ' @0x4a5c；method_15 推定 Show（Tier B 名稱）
    If ((global_0380 = (-1))) Then  ' @0x4a7c
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        global_018a = 0  ' @0x4a96
        local_0382 = SQLForm_Proc4((global_0380 - var_seg16_0070.prop_1b))  ' @0x4a9e；間接呼叫 id2 模板命中 desc=0x22e0
        Call SQLForm_Proc35()  ' @0x4abe
        var_seg16_006a.prop_09 = (0)  ' @0x4ac6
        var_seg16_0146.prop_09 = (0)  ' @0x4ad4
        var_seg16_0070.prop_23 = var_seg16_0070.prop_1b  ' @0x4ae2
        var_seg16_0070.prop_24 = var_seg16_0070.prop_1b  ' @0x4af4
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x4b0e
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub mnuSummary_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call SQLForm_Proc81()  ' @0x4b22
End Sub

Sub mnuSupport_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0388.method_15()  ' @0x4b32；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuTechInfo_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0390 = ((((((("Application " & var_seg16_038a) & " ") & var_seg16_038c) & Chr$(13)) & Chr$(10)) & "Registration ") & var_seg16_038e)  ' @0x4b5c
    MsgBox local_0390, 64, "TechInfo"  ' @0x4bc6
End Sub

Sub printlabels_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0396.method_15()  ' @0x4bee；method_15 推定 Show（Tier B 名稱）
End Sub

Sub printreportmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x4cf0  ' @0x4c18
    var_seg16_022e.prop_1a = -1  ' @0x4c1e
    global_0398 = InputBox("Enter optional report title", "Report", var_seg16_0170)  ' @0x4c2c
    var_seg16_022e.prop_0b = (((8 Or 0) Or 4) Or 1048576)  ' @0x4c72
    var_seg16_022e.prop_07 = 5  ' @0x4c9c
    global_039c.prop_05 = "Arial"  ' @0x4caa
    For var_seg16_039e = 1 To var_seg16_022e.prop_18  ' @0x4cc4
        Call SQLForm_Proc62()  ' @0x4cdc
    Next var_seg16_039e  ' @0x4ce4
End Sub

Sub SQLForm_Proc62()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_039c.prop_06 = 9.6#  ' @0x4d06
    global_039c.prop_07 = (0)  ' @0x4d1c
    global_039c.prop_0f = (-720)  ' @0x4d2a
    global_039c.prop_0d = (0)  ' @0x4d3c
    global_039c.prop_0e = (-720)  ' @0x4d4a
    global_039c.prop_0c = (0)  ' @0x4d5c
    global_039c.Print var_seg16_0398  ' @0x4d6a
    global_039c.Print ("Printed: " & Format$(Date(), "short date"))  ' @0x4d7a；dispatch id75 Date 推定
    global_039c.Print ""  ' @0x4db6
    global_039c.Print ""  ' @0x4dcc
    var_seg16_00b0.prop_1c = (0)  ' @0x4de2
    local_03a2 = (0)  ' @0x4df0
    For var_seg16_03a6 = 1 To (var_seg16_00b0.prop_17 - 1)  ' @0x4dfa
        var_seg16_00b0.prop_1b = local_03a6  ' @0x4e18
        If ((var_seg16_00b0.prop_27 <> (0))) Then  ' @0x4e26
            local_03a2 = 1  ' @0x4e3a
            GoTo Label_4e5a  ' 保留標籤：user_goto_or_exit_unknown；@0x4e44
        End If
    Next var_seg16_03a6  ' @0x4e4e
    Label_4e5a:  ' 保留標籤（結構化證據不足）
    array_free_desc(var_seg16_0026)  ' @0x4e5a
    var_seg16_00b0.prop_1b = (0)  ' @0x4e64
    For var_seg16_03a6 = (0) To (var_seg16_00b0.prop_18 - 1)  ' @0x4e72
        var_seg16_00b0.prop_1c = local_03a6  ' @0x4e90
        If ((local_03a6 = (0))) Then  ' @0x4e9e
            var_seg16_0026(local_03a6, 0) = (0)  ' @0x4eae
        Else
            var_seg16_0026(local_03a6, 0) = ((var_seg16_0026((local_03a6 - 1), 0) + var_seg16_00b0.prop_1f((local_03a6 - 1))) + 120)  ' @0x4ec8
        End If
        var_seg16_0026(local_03a6, 1) = Left$(var_seg16_00b0, 12)  ' @0x4f0e
        var_seg16_0026(local_03a6, 2) = var_seg16_00b0.prop_1f(local_03a6)  ' @0x4f30
        If ((var_seg16_0026(local_03a6, 0) > (global_039c.prop_03 - 1800))) Then  ' @0x4f4e
            local_03a6 = (local_03a6 + 1)  ' @0x4f76
            GoTo Label_4f9c  ' 保留標籤：user_goto_or_exit_unknown；@0x4f86
        End If
    Next var_seg16_03a6  ' @0x4f90
    Label_4f9c:  ' 保留標籤（結構化證據不足）
    local_03aa = (local_03a6 - 1)  ' @0x4f9c
    var_seg16_00b0.prop_1b = (0)  ' @0x4fac
    For var_seg16_03a6 = (0) To local_03aa  ' @0x4fba
        var_seg16_00b0.prop_1c = local_03a6  ' @0x4fce
        If ((local_03a6 > (0))) Then  ' @0x4fdc
            If ((var_seg16_00b0.prop_20(local_03a6) = 1)) Then  ' @0x4fec
                If ((Val(var_seg16_0026((local_03a6 + 1), 0)) > 0#)) Then  ' @0x5006
                    global_039c.prop_0c = ((var_seg16_0026((local_03a6 + 1), 0) - global_039c.TextWidth(var_seg16_0026(local_03a6, 1))) - 120)  ' @0x502a
                Else
                    global_039c.prop_0c = (((var_seg16_0026(local_03a6, 0) + var_seg16_0026(local_03a6, 2)) + 120) - global_039c.TextWidth(var_seg16_0026(local_03a6, 1)))  ' @0x5076
                End If
            Else
                global_039c.prop_0c = var_seg16_0026(local_03a6, 0)  ' @0x50d0
            End If
        End If
        global_039c.Print var_seg16_0026(local_03a6, 1)  ' @0x50f0
        global_039c.Print
    Next var_seg16_03a6  ' @0x510c
    global_039c.Print ""  ' @0x5118
    global_039c.Line ((global_039c.prop_03 - 1800), 0#)  ' @0x512e
    global_039c.Print ""  ' @0x5152
    For var_seg16_03a6 = 1 To (var_seg16_00b0.prop_17 - 1)  ' @0x5168
        var_seg16_00b0.prop_1b = local_03a6  ' @0x5186
        var_seg16_00b0.prop_1c = (0)  ' @0x5194
        If (((local_03a2 = 1) And (var_seg16_00b0.prop_27 = (0)))) Then  ' @0x51a2
            GoTo Label_53ac  ' 空 Then 本體（原 GoTo join）
        Else
            For var_seg16_03ae = (0) To local_03aa  ' @0x51c8
                var_seg16_00b0.prop_1c = local_03ae  ' @0x51dc
                If ((var_seg16_00b0.prop_20(local_03ae) = 1)) Then  ' @0x51ea
                    If ((Val(var_seg16_0026((local_03ae + 1), 0)) > 0#)) Then  ' @0x5204
                        global_039c.prop_0c = ((var_seg16_0026((local_03ae + 1), 0) - global_039c.TextWidth(var_seg16_00b0)) - 120)  ' @0x5228
                    Else
                        global_039c.prop_0c = (((var_seg16_0026(local_03ae, 0) + var_seg16_0026(local_03ae, 2)) + 120) - global_039c.TextWidth(var_seg16_00b0))  ' @0x526a
                    End If
                Else
                    global_039c.prop_0c = var_seg16_0026(local_03ae, 0)  ' @0x52ba
                End If
                local_03b2 = var_seg16_00b0  ' @0x52d6
                If ((global_039c.TextWidth(local_03b2) >= (var_seg16_0026(local_03ae, 2) - 12))) Then  ' @0x52e0
                    Do Until ((global_039c.TextWidth(local_03b2) < (var_seg16_0026(local_03ae, 2) - 12)))  ' @0x5314；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
                        local_03b2 = Left$(local_03b2, (Len(local_03b2) - 1))  ' @0x5348
                    Loop  ' @0x536a
                End If
                global_039c.Print local_03b2  ' @0x5374
                global_039c.Print
            Next var_seg16_03ae  ' @0x5386
            global_039c.Print ""  ' @0x5392
        End If
        Label_53ac:  ' 保留標籤（結構化證據不足）
        If ((global_039c.prop_0d > (global_039c.prop_04 - 2160))) Then  ' @0x53ac
            global_039c.method_18()  ' @0x53ce
            global_039c.prop_0f = (-720)  ' @0x53ec
            global_039c.prop_0d = (0)  ' @0x53fe
            global_039c.Print ("Page " & global_039c.prop_19)  ' @0x540c
            For var_seg16_03ae = (0) To local_03aa  ' @0x5432
                If ((local_03ae > (0))) Then  ' @0x5446
                    If ((var_seg16_00b0.prop_20(local_03ae) = 1)) Then  ' @0x5456
                        global_039c.prop_0c = (var_seg16_0026((local_03ae + 1), 0) - global_039c.TextWidth(var_seg16_0026(local_03ae, 1)))  ' @0x5470
                    Else
                        global_039c.prop_0c = var_seg16_0026(local_03ae, 0)  ' @0x54b4
                    End If
                End If
                global_039c.Print var_seg16_0026(local_03ae, 1)  ' @0x54d4
                global_039c.Print
            Next var_seg16_03ae  ' @0x54f0
            global_039c.Print ""  ' @0x54fc
            global_039c.Line ((global_039c.prop_03 - 1800), 0#)  ' @0x5512
            global_039c.Print ""  ' @0x5536
        End If
    Next var_seg16_03a6  ' @0x5550
    global_039c.method_17()  ' @0x555c；method_17 推定 PrintForm（Tier B 名稱）
End Sub

Sub SQLForm_Proc63()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_039c.prop_06 = 9.6#  ' @0x5582
    global_039c.prop_07 = (0)  ' @0x5598
    global_039c.prop_0f = (-720)  ' @0x55a6
    global_039c.prop_0d = (0)  ' @0x55b8
    global_039c.prop_0e = (-1200)  ' @0x55c6
    global_039c.prop_0c = (0)  ' @0x55d8
    global_039c.Print var_seg16_0398  ' @0x55e6
    global_039c.Print ("Printed: " & Format$(Date(), "short date"))  ' @0x55f6；dispatch id75 Date 推定
    global_039c.Print ""  ' @0x5632
    global_039c.Print ""  ' @0x5648
    var_seg16_00b0.prop_1c = (0)  ' @0x565e
    local_03b6 = (0)  ' @0x566c
    For var_seg16_03ba = 1 To (var_seg16_00b0.prop_17 - 1)  ' @0x5676
        var_seg16_00b0.prop_1b = local_03ba  ' @0x5694
        If ((var_seg16_00b0.prop_27 <> (0))) Then  ' @0x56a2
            local_03b6 = 1  ' @0x56b6
            GoTo Label_56d6  ' 保留標籤：user_goto_or_exit_unknown；@0x56c0
        End If
    Next var_seg16_03ba  ' @0x56ca
    Label_56d6:  ' 保留標籤（結構化證據不足）
    array_free_desc(var_seg16_0026)  ' @0x56d6
    var_seg16_00b0.prop_1b = (0)  ' @0x56e0
    For var_seg16_03ba = (0) To (var_seg16_00b0.prop_18 - 1)  ' @0x56ee
        var_seg16_00b0.prop_1c = local_03ba  ' @0x570c
        var_seg16_0026(local_03ba, 1) = Left$(var_seg16_00b0, 18)  ' @0x571a
    Next var_seg16_03ba  ' @0x573c
    global_039c.Print ""  ' @0x5748
    global_039c.Line ((global_039c.prop_03 - 1800), 0#)  ' @0x575e
    global_039c.Print ""  ' @0x5782
    global_039c.Print ""  ' @0x5798
    For var_seg16_03ba = 1 To (var_seg16_00b0.prop_17 - 2)  ' @0x57ae
        var_seg16_00b0.prop_1c = (0)  ' @0x57cc
        var_seg16_00b0.prop_1b = local_03ba  ' @0x57da
        If (((local_03b6 = 1) And (var_seg16_00b0.prop_27 = (0)))) Then  ' @0x57e8
            GoTo Label_59ec  ' 空 Then 本體（原 GoTo join）
        Else
            For var_seg16_03be = (0) To (var_seg16_00b0.prop_18 - 1)  ' @0x580e
                global_039c.prop_0e = (-1440)  ' @0x582c
                global_039c.prop_0c = (0)  ' @0x583e
                var_seg16_00b0.prop_1c = local_03be  ' @0x584c
                global_039c.Print var_seg16_0026(local_03be, 1)  ' @0x585a
                global_039c.Print
                global_039c.prop_0e = (-3600)  ' @0x5876
                global_039c.prop_0c = (0)  ' @0x5888
                var_seg16_00b0.prop_1c = local_03be  ' @0x5896
                local_03c2 = var_seg16_00b0  ' @0x58a4
                Do Until ((local_03c2 = ""))  ' @0x58ae；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
                    local_03c6 = InStr(local_03c2, Chr$(32))  ' @0x58c6
                    If ((local_03c6 = (0))) Then  ' @0x58da
                        local_03ca = local_03c2  ' @0x58ea
                        local_03c2 = ""  ' @0x58f4
                    Else
                        local_03ca = Left$(local_03c2, local_03c6)  ' @0x590c
                        local_03c2 = Mid$(local_03c2, (local_03c6 + 1))  ' @0x5924
                    End If
                    If (((global_039c.prop_0c + global_039c.TextWidth(local_03ca)) > (global_039c.prop_03 - 4500))) Then  ' @0x5946
                        global_039c.Print ""  ' @0x597e
                    End If
                    global_039c.Print local_03ca  ' @0x5998
                    global_039c.Print
                Loop  ' @0x59aa
                global_039c.Print ""  ' @0x59b0
            Next var_seg16_03be  ' @0x59c6
            global_039c.Print ""  ' @0x59d2
        End If
        Label_59ec:  ' 保留標籤（結構化證據不足）
        If ((global_039c.prop_0d > (global_039c.prop_04 - 1800))) Then  ' @0x59ec
            global_039c.method_18()  ' @0x5a0e
            global_039c.prop_0f = (-720)  ' @0x5a2c
            global_039c.prop_0d = (0)  ' @0x5a3e
            global_039c.Print ("Page " & global_039c.prop_19)  ' @0x5a4c
            global_039c.Line ((global_039c.prop_03 - 1800), 0#)  ' @0x5a72
            global_039c.Print ""  ' @0x5a96
            global_039c.Print ""  ' @0x5aac
        End If
    Next var_seg16_03ba  ' @0x5ac6
    global_039c.method_17()  ' @0x5ad2；method_17 推定 PrintForm（Tier B 名稱）
End Sub

Sub printverticalmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x5bd0  ' @0x5af8
    var_seg16_022e.prop_1a = -1  ' @0x5afe
    global_0398 = InputBox("Enter optional report title", "Report", var_seg16_0170)  ' @0x5b0c
    var_seg16_022e.prop_0b = (((8 Or 0) Or 4) Or 1048576)  ' @0x5b52
    var_seg16_022e.prop_07 = 5  ' @0x5b7c
    global_039c.prop_05 = "Arial"  ' @0x5b8a
    For var_seg16_03ce = 1 To var_seg16_022e.prop_18  ' @0x5ba4
        Call SQLForm_Proc63()  ' @0x5bbc
    Next var_seg16_03ce  ' @0x5bc4
End Sub

Function SQLForm_Proc65() As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x5be6
    For var_seg16_03d6 = (0) To UBound(var_seg16_00b8)  ' @0x5bec
        If ((var_seg16_00b8(local_03d6, 3) <> "")) Then  ' @0x5c06
            var_seg16_00b0.prop_1c = (var_seg16_00b8(local_03d6, 1) - 1)  ' @0x5c28
            For var_seg16_03da = 1 To (var_seg16_00b0.prop_17 - 2)  ' @0x5c46
                var_seg16_00b0.prop_1b = local_03da  ' @0x5c64
                var_seg16_00b0 = Format$(var_seg16_00b0, var_seg16_00b8(local_03d6, 3))  ' @0x5c72
            Next var_seg16_03da  ' @0x5c90
        End If
    Next var_seg16_03d6  ' @0x5ca0
End Function

Sub Reportbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x5da8  ' @0x5cb4
    global_01de = ""  ' @0x5cba
    local_03de = Timer()  ' @0x5cd0
    var_seg16_0306.prop_02 = var_seg16_03e4.prop_02  ' @0x5cda
    var_seg16_013a.method_12()  ' @0x5cec；method_12 推定 Clear（Tier B 名稱）
    var_seg16_0140.prop_09 = (0)  ' @0x5d0a
    If ((SQLForm_Proc78(1) = "error")) Then  ' @0x5d18；間接呼叫 id2 模板命中 desc=0x3348
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        var_seg16_014c.prop_09 = (0)  ' @0x5d44
        global_016c.method_26(global_0180.ctl_6)  ' @0x5d52；method id 原始編碼 0xc01a
        Call SQLForm_Proc18()  ' @0x5d84
        var_seg16_0158.prop_05 = -1  ' @0x5d8c
        var_seg16_015e.prop_05 = -1  ' @0x5d9a
        If ((Err <> 0)) Then  ' @0x5db0
            If ((Err <> 30010)) Then  ' @0x5dbc
                If ((Err = 3096)) Then  ' @0x5dca
                    MsgBox "Summary (aggregate) functions not permitted in the Filter expression", 0, -1  ' @0x5dd8
                Else
                    MsgBox ((("SQL Statment not complete.  Review all fields." & Chr$(13)) & Chr$(10)) & Error$(Err)), 0, -1  ' @0x5e34
                End If
            End If
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Reportbutton_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg16_0306.prop_02 = var_seg16_03f2.prop_02  ' @0x5eac
End Sub

Sub Reportbutton_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg16_0064 = "Run report"  ' @0x5ec6
    var_seg16_0064.prop_0a = -1  ' @0x5ee2
End Sub

Sub Reportgrid_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_03fe = var_seg16_00b0.prop_1b  ' @0x5ef8
    local_0400 = global_01ce.prop_10(var_seg16_00b0.prop_1c).prop_03  ' @0x5f08
    If ((local_0400 = 12)) = False Then GoTo @0x5f48  ' 保留標籤：target_mid_stmt；@0x5f24
    MsgBox var_seg16_00b0, 0, -1  ' @0x5f36
    GoTo Label_5fa6  ' 保留標籤：branch_semantics_unverified；@0x5f44
    If ((local_0400 = 10)) = False Then GoTo Label_5fa6  ' 保留標籤：unreachable_part
    If ((((Len(var_seg16_00b0) / 18) * 1440) > var_seg16_00b0.prop_1f(var_seg16_00b0.prop_1c))) Then  ' @0x5f58
        MsgBox var_seg16_00b0, 0, -1  ' @0x5f90
    End If
    Label_5fa6:  ' 保留標籤（結構化證據不足）
    var_seg16_006a.prop_09 = (0)  ' @0x5fa6
    var_seg16_0146.prop_09 = (0)  ' @0x5fb4
    var_seg16_013a.prop_09 = (0)  ' @0x5fc2
    var_seg16_014c.prop_09 = (0)  ' @0x5fd0
End Sub

Sub Reportgrid_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_00b0.prop_1c = (0)  ' @0x5fe6
    If ((var_seg16_00b0.prop_27 = (0))) Then  ' @0x5ff4
        var_seg16_00b0.prop_27 = var_seg16_0076.prop_02  ' @0x6008
    Else
        var_seg16_00b0.prop_27 = LoadPicture(frame_space)  ' @0x6020
    End If
End Sub

Sub Reportgrid_KeyUp(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 7）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0404 = 46)) Then  ' @0x6046
        var_seg16_00b0.prop_1c = (0)  ' @0x6056
        var_seg16_00b0.prop_27 = LoadPicture(frame_space)  ' @0x6064
    End If
End Sub

Sub Reportgrid_MouseUp(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 11）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0408 = 2)) Then  ' @0x608a
        Call SQLForm_Proc81()  ' @0x6098
    End If
End Sub

Sub SQLForm_Proc73()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x60ac
    If ((var_seg16_00b0.prop_17 < 10)) Then  ' @0x60b2
        local_0410 = (var_seg16_00b0.prop_17 - 1)  ' @0x60c6
    Else
        local_0410 = 10  ' @0x60e2
    End If
    For var_seg16_0412 = (0) To (var_seg16_00b0.prop_18 - 1)  ' @0x60ee
        var_seg16_00b0.prop_1c = local_0412  ' @0x610c
        local_0416 = (0)  ' @0x611a
        For var_seg16_041a = (0) To local_0410  ' @0x6124
            var_seg16_00b0.prop_1b = local_041a  ' @0x613a
            local_041e = global_0180.TextWidth(var_seg16_00b0)  ' @0x6148
            If ((local_041e > local_0416)) Then  ' @0x6162
                local_0416 = local_041e  ' @0x6172
            End If
        Next var_seg16_041a  ' @0x6180
        var_seg16_00b0.prop_1f = (local_0416 + 180)  ' @0x618c
    Next var_seg16_0412  ' @0x61a8
End Sub

Sub SQLForm_Proc74()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x61bc
    var_seg16_0146 = ""  ' @0x61c2
    var_seg16_0146.prop_09 = (0)  ' @0x61d4
    var_seg16_006a = ""  ' @0x61e2
    var_seg16_006a.prop_09 = (0)  ' @0x61f4
    var_seg16_0070.prop_17 = 2  ' @0x6202
    LoadPicture(frame_space)  ' partial @0x6210；堆疊殘留 4 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    global_016c.prop_06  ' @0x622c
    var_seg16_0001.prop_07  ' partial @0x623c；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    For var_seg16_0422 = 1 To global_017c.prop_00  ' @0x6252
        var_seg16_0070.prop_1c = 1  ' @0x626a
        local_0426 = UCase$(var_seg16_0001.prop_04)  ' @0x6278
        var_seg16_0070.method_2((("" & Chr$(9)) & local_0426))  ' @0x629a；method_2 推定 AddItem（Tier B 名稱）
        var_seg16_0070.prop_1c = (0)  ' @0x62d8
        var_seg16_0070.prop_1b = (local_0422 + 1)  ' @0x62e6
        var_seg16_0070.prop_27 = var_seg16_0076.prop_02  ' @0x62fa
    Next var_seg16_0422  ' @0x630c
    local_042a = local_0422  ' @0x6318
    var_seg16_0070.method_2("")  ' @0x6322；method_2 推定 AddItem（Tier B 名稱）
    var_seg16_0070.prop_1b = (var_seg16_0070.prop_17 - 1)  ' @0x634e
    var_seg16_0070.prop_1c = 1  ' @0x6366
    var_seg16_0070.prop_27 = var_seg16_007c.prop_02  ' @0x6374
    var_seg16_0070.method_3(1)  ' @0x6386；method_3 推定 RemoveItem（Tier B 名稱）
    global_018a = 0  ' @0x63a6
End Sub

Sub runSQL_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x643e  ' @0x63b6
    var_seg16_0140.prop_09 = (0)  ' @0x63bc
    var_seg16_013a.method_12()  ' @0x63ca；method_12 推定 Clear（Tier B 名稱）
    var_seg16_014c.prop_09 = (0)  ' @0x63e8
    global_016c.method_26(global_0180.ctl_6)  ' @0x63f6；method id 原始編碼 0xc01a
    Call SQLForm_Proc18()  ' @0x6428
    var_seg16_014c.prop_09 = (0)  ' @0x6430
    If ((Err <> 0)) Then  ' @0x6446
        MsgBox Error$(Err), 0, -1  ' @0x6452
    End If
End Sub

Sub Sortlist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg16_0140 = "(none)")) Then  ' @0x6474
        var_seg16_0140.prop_09 = (0)  ' @0x6492
    ElseIf ((Left$(var_seg16_0140, 4) = "Dupl")) Then  ' @0x64aa
        MsgBox "Duplicate field names cannot be processed.  Exclude the duplicate field and rerun the SQL.", 0, -1  ' @0x64d2
    Else
        local_042e = ((("[" & LTrim$(Left$(var_seg16_0140, (Len(var_seg16_0140) - 4)))) & "] ") & Right$(var_seg16_0140, 4))  ' @0x6548
        global_01ce.prop_0c = local_042e  ' @0x65a4
        global_01ce.method_26()  ' @0x65b2；method id 原始編碼 0xc01a
        var_seg16_0140.prop_09 = (0)  ' @0x65da
        Call SQLForm_Proc18()  ' @0x65e8
    End If
End Sub

Sub sortmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_013a.method_12()  ' @0x65f8；method_12 推定 Clear（Tier B 名稱）
    var_seg16_0140.method_12()  ' @0x6616；method_12 推定 Clear（Tier B 名稱）
    For var_seg16_0432 = (0) To (var_seg16_00b0.prop_18 - 1)  ' @0x6634
        local_0436 = var_seg16_0001.prop_04  ' @0x6652
        local_043a = InStr(local_0436, ".")  ' @0x6666
        If ((local_043a = (0))) Then  ' @0x667e
            var_seg16_0140.method_2((local_0436 & " ASC "))  ' @0x668e；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_0140.method_2((local_0436 & " DESC"))  ' @0x66c8；method_2 推定 AddItem（Tier B 名稱）
        Else
            var_seg16_0140.method_2(("Dupl " & local_0436))  ' @0x6708；method_2 推定 AddItem（Tier B 名稱）
        End If
    Next var_seg16_0432  ' @0x6746
    var_seg16_0140.method_2("(none)")  ' @0x6752；method_2 推定 AddItem（Tier B 名稱）
    var_seg16_0140.prop_09 = -1  ' @0x6784
End Sub

Function SQLForm_Proc78(ByVal arg1 As Integer) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x7f36  ' @0x679a
    global_01c2 = 0  ' @0x67a0
    var_seg16_0146.prop_09 = (0)  ' @0x67a8
    var_seg16_013a.prop_09 = (0)  ' @0x67b6
    var_seg16_006a.prop_09 = (0)  ' @0x67c4
    var_seg16_0070.prop_25 = (0)  ' @0x67d2
    var_seg16_0070.prop_26 = (0)  ' @0x67e0
    var_seg16_00b8(current_flag, var_seg16_0070.prop_17, current_flag, 4)  ' @0x67ee
    var_seg16_0198 = 11  ' @0x6808
    Call SQLForm_Proc42()  ' @0x6814
    If ((global_0446 = 1)) Then  ' @0x681c
        local_043e = "error"  ' @0x682a
        global_0446 = 0  ' @0x6840
        var_seg16_0198 = (0)  ' @0x6848
    Else
        For var_seg16_0448 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x685c
            var_seg16_0070.prop_1b = local_0448  ' @0x687a
            var_seg16_0070.prop_1c = 5  ' @0x6888
            If ((var_seg16_0070 = "")) Then  ' @0x6896
                var_seg16_0070.prop_1c = 4  ' @0x68ae
                If (((var_seg16_0070 = "IS NULL") Or (var_seg16_0070 = "IS NOT NULL"))) Then  ' @0x68bc
                    GoTo Label_6938  ' 空 Then 本體（原 GoTo join）
                Else
                    var_seg16_0070 = ""  ' @0x68fe
                    var_seg16_0070.prop_1c = 3  ' @0x6910
                    var_seg16_0070 = ""  ' @0x691e
                End If
            End If
        Next var_seg16_0448  ' @0x6938
        Call SQLForm_Proc35()  ' @0x6944
        var_seg16_014c = ""  ' @0x694c
        If ((local_0442 = 1)) = False Then GoTo Label_710e  ' 保留標籤：crossing_then_to_else；@0x695e
        local_044c = "SELECT "  ' @0x696c
        For var_seg16_0448 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x6984
            local_0450 = ""  ' @0x69a2
            var_seg16_0070.prop_1b = local_0448  ' @0x69b4
            var_seg16_0070.prop_1c = 7  ' @0x69c2
            If ((var_seg16_0070 <> "")) Then  ' @0x69d0
                local_0450 = ((Chr$(34) & var_seg16_0070) & Chr$(34))  ' @0x69e8
            End If
            var_seg16_0070.prop_1c = 1  ' @0x6a0a
            local_0454 = LTrim$(var_seg16_0070)  ' @0x6a18
            If ((InStr(UCase$(local_0454), "FORMAT") <> (0))) Then  ' @0x6a2a
                local_0450 = ""  ' @0x6a56
            End If
            var_seg16_0070.prop_1c = (0)  ' @0x6a6c
            local_0458 = local_0454  ' @0x6a7a
            If (((var_seg16_0070.prop_27 <> (0)) And (local_0454 <> ""))) Then  ' @0x6a84
                var_seg16_0070.prop_1c = 1  ' @0x6aac
                If ((var_seg16_0070.prop_27 = (0))) Then  ' @0x6aba
                    local_045c = ((((("[" & var_seg16_0170) & "].") & "[") & local_0458) & "]")  ' @0x6ace
                    local_044c = (((((local_044c & Chr$(9)) & local_045c) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x6b18
                    local_0444 = (local_0444 + 1)  ' @0x6b4c
                    var_seg16_00b8(local_0448, 1) = local_0444  ' @0x6b5a
                ElseIf ((LTrim$(local_0454) <> "")) Then  ' @0x6b76
                    local_0460 = InStr(UCase$(local_0454), " AS ")  ' @0x6b96
                    If ((local_0460 <> (0))) Then  ' @0x6bba
                        local_0464 = Mid$(local_0454, (local_0460 + 4))  ' @0x6bcc
                        local_0454 = Left$(local_0454, (local_0460 - 1))  ' @0x6bec
                    Else
                        local_0464 = (Left$(local_0454, 12) & "_")  ' @0x6c12
                    End If
                    local_044c = (((((((local_044c & Chr$(9)) & local_0454) & " AS ") & local_0464) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x6c3c
                    local_0444 = (local_0444 + 1)  ' @0x6c88
                    var_seg16_00b8(local_0448, 1) = local_0444  ' @0x6c96
                End If
            End If
            var_seg16_0070.prop_1c = 2  ' @0x6cb8
            If (((var_seg16_0070 <> "") And (local_0454 <> ""))) Then  ' @0x6cc6
                If ((var_seg16_0070 = "Sum")) = False Then GoTo @0x6d26  ' 保留標籤：target_mid_stmt；@0x6cf2
                local_0468 = "Sum_"  ' @0x6d0c
                GoTo Label_6df8  ' 保留標籤：branch_semantics_unverified；@0x6d22
                If ((var_seg16_0070 = "Max")) = False Then GoTo @0x6d5a  ' 保留標籤：unreachable_part
                local_0468 = "Max_"  ' @0x6d40
                GoTo Label_6df8  ' 保留標籤：branch_semantics_unverified；@0x6d56
                If ((var_seg16_0070 = "Min")) = False Then GoTo @0x6d8e  ' 保留標籤：unreachable_part
                local_0468 = "Min_"  ' @0x6d74
                GoTo Label_6df8  ' 保留標籤：branch_semantics_unverified；@0x6d8a
                If ((var_seg16_0070 = "Count")) = False Then GoTo @0x6dc4  ' 保留標籤：unreachable_part
                local_0468 = "Cnt_"  ' @0x6daa
                GoTo Label_6df8  ' 保留標籤：branch_semantics_unverified；@0x6dc0
                If ((var_seg16_0070 = "Avg")) = False Then GoTo Label_6df8  ' 保留標籤：unreachable_part
                local_0468 = "Avg_"  ' @0x6dde
                Label_6df8:  ' 保留標籤（結構化證據不足）
                var_seg16_0070.prop_1c = 1  ' @0x6df8
                If ((var_seg16_0070.prop_27 = (0))) Then  ' @0x6e06
                    var_seg16_0070.prop_1c = 2  ' @0x6e1a
                    local_046c = (((var_seg16_0070 & "([") & local_0458) & "])")  ' @0x6e28
                    local_044c = ((((((((local_044c & Chr$(9)) & local_046c) & " AS ") & local_0468) & Left$(local_0458, 6)) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x6e58
                    local_0444 = (local_0444 + 1)  ' @0x6eb6
                    var_seg16_00b8(local_0448, 1) = local_0444  ' @0x6ec4
                Else
                    var_seg16_0070.prop_1c = 1  ' @0x6ee0
                    local_0460 = InStr(UCase$(var_seg16_0070), " AS ")  ' @0x6eee
                    If ((local_0460 = (0))) Then  ' @0x6f12
                        local_0470 = var_seg16_0070  ' @0x6f22
                        local_0464 = (Left$(var_seg16_0070, 12) & "_")  ' @0x6f2c
                    Else
                        local_0470 = Left$(var_seg16_0070, (local_0460 - 1))  ' @0x6f58
                        local_0464 = (local_0468 & LTrim$(Mid$(var_seg16_0070, (local_0460 + 4))))  ' @0x6f76
                    End If
                    var_seg16_0070.prop_1c = 2  ' @0x6fa6
                    local_046c = (((var_seg16_0070 & "(") & local_0470) & ")")  ' @0x6fb4
                    local_044c = (((((((local_044c & Chr$(9)) & local_046c) & " AS ") & local_0464) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x6fe0
                    local_0444 = (local_0444 + 1)  ' @0x702c
                    var_seg16_00b8(local_0448, 1) = local_0444  ' @0x703a
                End If
            End If
        Next var_seg16_0448  ' @0x7058
        local_044c = ((Left$(local_044c, (Len(local_044c) - 3)) & Chr$(13)) & Chr$(10))  ' @0x7064
        If ((Len(local_044c) < 8)) = False Then GoTo Label_710e  ' 保留標籤：external_entry_into_body；@0x7098
        MsgBox "You must select at least ONE field.", 0, -1  ' @0x70ac
        var_seg16_0198 = (0)  ' @0x70e0
        local_043e = "error"  ' @0x70ea
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x7100
        Label_710e:  ' 保留標籤（結構化證據不足）
        If ((var_seg16_012e.prop_12 > (0))) Then  ' @0x710e
            For var_seg16_0474 = (0) To (var_seg16_012e.prop_12 - 1)  ' @0x7122
                If ((local_0474 = (0))) Then  ' @0x7140
                    local_0478 = ((((local_0478 & Chr$(9)) & var_seg16_012e.prop_14(local_0474)) & Chr$(13)) & Chr$(10))  ' @0x7150
                Else
                    local_0478 = (((((local_0478 & Chr$(9)) & "AND ") & var_seg16_012e.prop_14(local_0474)) & Chr$(13)) & Chr$(10))  ' @0x718a
                End If
            Next var_seg16_0474  ' @0x71d4
        End If
        For var_seg16_0448 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x71e4
            var_seg16_0070.prop_1b = local_0448  ' @0x7202
            var_seg16_0070.prop_1c = 4  ' @0x7210
            local_047c = var_seg16_0070  ' @0x721e
            var_seg16_0070.prop_1c = 5  ' @0x7228
            local_0480 = LTrim$(var_seg16_0070)  ' @0x7236
            var_seg16_0070.prop_1c = 2  ' @0x7248
            local_0484 = var_seg16_0070  ' @0x7256
            var_seg16_0070.prop_1c = 1  ' @0x7260
            local_0454 = var_seg16_0070  ' @0x726e
            If (((local_047c <> "") And (local_0454 <> ""))) Then  ' @0x7278
                var_seg16_0070.prop_1c = 3  ' @0x72a4
                local_0488 = (UCase$(var_seg16_0070) & " ")  ' @0x72b2
                var_seg16_0070.prop_1c = 1  ' @0x72d2
                If ((var_seg16_0070.prop_27 = (0))) Then  ' @0x72e0
                    local_0458 = (("[" & local_0454) & "] ")  ' @0x72f4
                    var_seg16_0001.prop_07  ' partial @0x731c；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
                    local_048c = var_seg16_0001.prop_03  ' @0x7332
                Else
                    local_0460 = InStr(UCase$(local_0454), " AS ")  ' @0x734c
                    If ((local_0460 > (0))) Then  ' @0x7370
                        local_0458 = (Left$(local_0454, (local_0460 - 1)) & " ")  ' @0x7380
                    Else
                        local_0458 = (local_0454 & " ")  ' @0x73b2
                    End If
                    local_048c = 99  ' @0x73ce
                End If
                If ((local_0484 = "Count")) Then  ' @0x73de
                    local_048c = 6  ' @0x73fa
                End If
                local_0492 = seg4_Proc2(local_0480, local_047c, local_048c)  ' @0x7408；間接呼叫 id2 模板命中 desc=0x1b0
                If ((local_0492 = "error")) Then  ' @0x7432
                    var_seg16_0198 = (0)  ' @0x744e
                    local_043e = "error"  ' @0x7458
                    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x746e
                End If
                If ((((local_047c <> "") And (local_0480 <> "")) And (local_0484 <> ""))) Then  ' @0x7478
                    If ((local_0496 = "")) Then  ' @0x74b8
                        local_0496 = ((((Chr$(9) & local_046c) & local_0492) & Chr$(13)) & Chr$(10))  ' @0x74d0
                    Else
                        local_0496 = ((((((local_0496 & Chr$(9)) & local_0488) & local_046c) & local_0492) & Chr$(13)) & Chr$(10))  ' @0x7500
                    End If
                Else
                    local_049a = ((((((local_049a & Chr$(9)) & local_0488) & local_0458) & local_0492) & Chr$(13)) & Chr$(10))  ' @0x7540
                End If
            End If
        Next var_seg16_0448  ' @0x757e
        For var_seg16_0448 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x758a
            var_seg16_0070.prop_1b = local_0448  ' @0x75a8
            var_seg16_0070.prop_1c = 1  ' @0x75b6
            local_0454 = var_seg16_0070  ' @0x75c4
            If (((var_seg16_00b8(local_0448, 2) = 1) And (local_0454 <> ""))) Then  ' @0x75ce
                If ((var_seg16_0070.prop_27 = (0))) Then  ' @0x75fc
                    local_0458 = var_seg16_0070  ' @0x7610
                    local_049e = (((((((local_049e & Chr$(9)) & "[") & local_0458) & "]") & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x761a
                Else
                    local_0460 = InStr(UCase$(var_seg16_0070), " AS ")  ' @0x7670
                    If ((local_0460 = (0))) Then  ' @0x7694
                        local_0470 = var_seg16_0070  ' @0x76a4
                    Else
                        local_0470 = Left$(var_seg16_0070, (local_0460 - 1))  ' @0x76b4
                    End If
                    local_049e = (((((local_049e & Chr$(9)) & local_0470) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x76d6
                End If
            End If
        Next var_seg16_0448  ' @0x7712
        For var_seg16_0448 = 1 To (var_seg16_0070.prop_17 - 1)  ' @0x771e
            var_seg16_0070.prop_1b = local_0448  ' @0x773c
            var_seg16_0070.prop_1c = 6  ' @0x774a
            local_04a2 = var_seg16_0070  ' @0x7758
            var_seg16_0070.prop_1c = 1  ' @0x7762
            local_0454 = var_seg16_0070  ' @0x7770
            If (((local_04a2 <> "") And (local_0454 <> ""))) Then  ' @0x777a
                local_0458 = var_seg16_0070  ' @0x77a6
                var_seg16_0070.prop_1c = 2  ' @0x77b0
                If ((var_seg16_0070 <> "")) Then  ' @0x77be
                    local_0468 = var_seg16_0070  ' @0x77d6
                    var_seg16_0070.prop_1c = 1  ' @0x77e0
                    If ((var_seg16_0070.prop_27 = (0))) Then  ' @0x77ee
                        local_04a6 = (((local_0468 & "([") & local_0458) & "])")  ' @0x7802
                        local_04aa = (((((((local_04aa & Chr$(9)) & local_04a6) & " ") & local_04a2) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x7832
                    Else
                        var_seg16_0070.prop_1c = 1  ' @0x7880
                        local_0460 = InStr(UCase$(var_seg16_0070), " AS ")  ' @0x788e
                        If ((local_0460 = (0))) Then  ' @0x78b2
                            local_0470 = var_seg16_0070  ' @0x78c2
                        Else
                            local_0470 = Left$(var_seg16_0070, (local_0460 - 1))  ' @0x78d2
                        End If
                        local_04aa = (((((((((local_04aa & Chr$(9)) & local_0468) & "(") & local_0470) & ") ") & local_04a2) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x78f4
                    End If
                Else
                    var_seg16_0070.prop_1c = (0)  ' @0x795c
                    If ((var_seg16_0070.prop_27 <> (0))) Then  ' @0x796a
                        var_seg16_0070.prop_1c = 1  ' @0x797e
                        If ((var_seg16_0070.prop_27 = (0))) Then  ' @0x798c
                            local_04aa = ((((((((local_04aa & Chr$(9)) & "[") & local_0458) & "] ") & local_04a2) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x79a0
                        Else
                            var_seg16_0070.prop_1c = 1  ' @0x79fe
                            local_0460 = InStr(UCase$(var_seg16_0070), " AS ")  ' @0x7a0c
                            If ((local_0460 = (0))) Then  ' @0x7a30
                                local_0470 = var_seg16_0070  ' @0x7a40
                            Else
                                local_0470 = Left$(var_seg16_0070, (local_0460 - 1))  ' @0x7a50
                            End If
                            local_04aa = (((((((local_04aa & Chr$(9)) & local_0470) & " ") & local_04a2) & Chr$(44)) & Chr$(13)) & Chr$(10))  ' @0x7a72
                        End If
                    End If
                End If
            End If
        Next var_seg16_0448  ' @0x7aca
        If ((var_seg16_012e.prop_12 > (0))) Then  ' @0x7ad6
            local_04ae = SQLForm_Proc46()  ' @0x7aea；間接呼叫 id2 模板命中 desc=0x2c80
        Else
            local_04ae = (("[" & var_seg16_0170) & "],")  ' @0x7afe
        End If
        local_04ae = ((Left$(local_04ae, (Len(local_04ae) - 1)) & Chr$(13)) & Chr$(10))  ' @0x7b2a
        If ((local_0442 = 1)) Then  ' @0x7b5e
            local_04b2 = local_044c  ' @0x7b6c
        End If
        local_04b2 = (local_04b2 & "FROM")  ' @0x7b7a
        local_04b2 = ((local_04b2 & Chr$(9)) & local_04ae)  ' @0x7b96
        If ((Len(local_049a) < 3)) Then  ' @0x7bae
            If ((InStr(local_044c, ",") = (0))) Then  ' @0x7bc2
                local_04b6 = InStr(local_044c, "[")  ' @0x7be0
                local_04ba = InStr(local_044c, "]")  ' @0x7bf8
                If (((local_04b6 > (0)) And (local_04ba > (0)))) Then  ' @0x7c10
                    local_049a = ((Chr$(9) & Mid$(local_044c, local_04b6)) & " Is not null")  ' @0x7c2c
                End If
            End If
        End If
        If ((local_0478 <> "")) Then  ' @0x7c72
            If ((Left$(local_049a, 1) = Chr$(9))) Then  ' @0x7c8a
                local_049a = ((Chr$(9) & "AND ") & Mid$(local_049a, 2))  ' @0x7ca8
            End If
            local_049a = (local_0478 & local_049a)  ' @0x7cdc
        End If
        If ((Len(local_049a) > 2)) Then  ' @0x7cf0
            local_04b2 = (local_04b2 & "WHERE")  ' @0x7d04
            If ((LTrim$(local_049a) <> "")) Then  ' @0x7d20
                local_04b2 = (local_04b2 & local_049a)  ' @0x7d40
            End If
        End If
        If ((local_0442 = 1)) Then  ' @0x7d58
            global_01b0 = ""  ' @0x7d66
            If ((Len(local_049e) > 2)) Then  ' @0x7d78
                local_04b2 = (((local_04b2 & "GROUP BY") & Chr$(13)) & Chr$(10))  ' @0x7d8c
                local_049e = ((Left$(local_049e, (Len(local_049e) - 3)) & Chr$(13)) & Chr$(10))  ' @0x7dbe
                local_04b2 = (local_04b2 & local_049e)  ' @0x7df2
            End If
            If ((Len(local_0496) > 2)) Then  ' @0x7e06
                local_04b2 = (((local_04b2 & "HAVING") & Chr$(13)) & Chr$(10))  ' @0x7e1a
                local_0496 = ((Left$(local_0496, (Len(local_0496) - 2)) & Chr$(13)) & Chr$(10))  ' @0x7e4a
                local_04b2 = (local_04b2 & local_0496)  ' @0x7e7e
            End If
            If ((Len(local_04aa) > 2)) Then  ' @0x7e92
                local_04b2 = (((local_04b2 & "ORDER BY") & Chr$(13)) & Chr$(10))  ' @0x7ea6
                local_04aa = ((Left$(local_04aa, (Len(local_04aa) - 3)) & Chr$(13)) & Chr$(10))  ' @0x7ed8
                local_04b2 = (local_04b2 & local_04aa)  ' @0x7f0c
            End If
        End If
        var_seg16_014c = local_04b2  ' @0x7f24
        local_043e = 1  ' @0x7f2e
        var_seg16_0198 = (0)  ' @0x7f3e
        Err = 0  ' @0x7f48
        If ((Err <> 0)) Then  ' @0x7f4e
            local_043e = "error"  ' @0x7f5a
            MsgBox (Error$(Err) & " SQLfunction"), 0, -1  ' @0x7f70
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Sub SQLmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((LTrim$(var_seg16_014c) = "")) Then  ' @0x7fac
        var_seg16_04c0.prop_05 = (0)  ' @0x7fcc
    Else
        var_seg16_04c0.prop_05 = -1  ' @0x7fe0
    End If
    If ((var_seg16_014c.prop_09 = -1)) Then  ' @0x7ff2
        var_seg16_04c6.prop_05 = -1  ' @0x8006
        var_seg16_04cc.prop_05 = (0)  ' @0x8014
    Else
        var_seg16_04c6.prop_05 = (0)  ' @0x8028
        var_seg16_04cc.prop_05 = -1  ' @0x8036
    End If
    If ((var_seg16_00b0.prop_09 = -1)) Then  ' @0x8048
        var_seg16_04d2.prop_05 = -1  ' @0x805c
        var_seg16_04d8.prop_05 = -1  ' @0x806a
        var_seg16_04de.prop_05 = -1  ' @0x8078
    Else
        var_seg16_04d2.prop_05 = (0)  ' @0x808c
        var_seg16_04d8.prop_05 = (0)  ' @0x809a
        var_seg16_04de.prop_05 = (0)  ' @0x80a8
    End If
End Sub

Sub SQLText_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 16）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_014c.prop_09 = (0)  ' @0x80c2
End Sub

Sub SQLForm_Proc81()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_04e2 = var_seg16_00b0.prop_1c  ' @0x80d8
    local_04e6 = var_seg16_00b0.prop_1b  ' @0x80e6
    global_04ec.prop_01 = 2  ' @0x80f4
    global_04ec.method_15()  ' @0x8106；method_15 推定 Show（Tier B 名稱）
    For var_seg16_04ee = (0) To (var_seg16_00b0.prop_18 - 1)  ' @0x8128
        var_seg16_00b0.prop_1b = (0)  ' @0x8146
        var_seg16_00b0.prop_1c = local_04ee  ' @0x8154
        local_04f2 = var_seg16_00b0  ' @0x8162
        var_seg16_00b0.prop_1b = local_04e6  ' @0x816c
        global_04ec.prop_01.method_2(((local_04f2 & Chr$(9)) & var_seg16_00b0))  ' @0x817a；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg16_04ee  ' @0x81b4
    global_04ec.prop_01.method_3(1)  ' @0x81c0；method_3 推定 RemoveItem（Tier B 名稱）
    var_seg16_00b0.prop_1c = local_04e2  ' @0x81e4
End Sub

Sub Thegrid_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xa0ce  ' @0x81fa
    If (((var_seg16_0070.prop_23 <> var_seg16_0070.prop_24) Or (var_seg16_0070.prop_25 <> var_seg16_0070.prop_26))) Then  ' @0x8200
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        global_01de = ""  ' @0x8236
        If ((var_seg16_0070.prop_1c = (0))) Then  ' @0x824c
            var_seg16_0070.prop_2d = (0)  ' @0x8260
            local_04f6 = Timer()  ' @0x826e
            If ((var_seg16_0070.prop_27 = (0))) Then  ' @0x8278
                var_seg16_0070.prop_27 = var_seg16_0076.prop_02  ' @0x828c
            Else
                var_seg16_0070.prop_27 = LoadPicture(frame_space)  ' @0x82a4
                var_seg16_0070.prop_1c = 2  ' @0x82be
                var_seg16_0146.prop_09 = (0)  ' @0x82cc
                var_seg16_006a.prop_09 = (0)  ' @0x82da
                If ((var_seg16_0070 = "")) Then  ' @0x82e8
                    var_seg16_0070.prop_1c = 6  ' @0x8300
                    var_seg16_0070 = ""  ' @0x830e
                    var_seg16_0070.prop_1c = 7  ' @0x8320
                    var_seg16_0070 = ""  ' @0x832e
                    var_seg16_0070.prop_1c = 8  ' @0x8340
                    var_seg16_0070 = ""  ' @0x834e
                End If
            End If
        Else
            var_seg16_0146.prop_09 = (0)  ' @0x8372
            var_seg16_0070.prop_2d = -1  ' @0x8380
            var_seg16_0070.prop_25 = var_seg16_0070.prop_1c  ' @0x838e
            var_seg16_0070.prop_26 = var_seg16_0070.prop_1c  ' @0x83a0
            var_seg16_0070.prop_23 = var_seg16_0070.prop_1b  ' @0x83b2
            var_seg16_0070.prop_24 = var_seg16_0070.prop_1b  ' @0x83c4
            If ((var_seg16_0070.prop_1c = 3)) = False Then GoTo @0x84c4  ' 保留標籤：target_mid_stmt；@0x83d6
            var_seg16_0070.prop_1c = 3  ' @0x83ea
            global_04fa = 3  ' @0x83f8
            var_seg16_013a.method_12()  ' @0x8400；method_12 推定 Clear（Tier B 名稱）
            var_seg16_013a.prop_09 = -1  ' @0x841e
            var_seg16_013a.method_2("  And")  ' @0x842c；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  Or")  ' @0x845c；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  (none)")  ' @0x848c；method_2 推定 AddItem（Tier B 名稱）
            GoTo Label_a0ca  ' 保留標籤：branch_semantics_unverified；@0x84c0
            If ((var_seg16_0070.prop_1c = 2)) = False Then GoTo @0x889c  ' 保留標籤：unreachable_part
            var_seg16_013a.method_12()  ' @0x84d8；method_12 推定 Clear（Tier B 名稱）
            var_seg16_013a.prop_09 = -1  ' @0x84f6
            global_04fa = 2  ' @0x8504
            var_seg16_0070.prop_1c = 1  ' @0x850c
            local_04fc = LTrim$(var_seg16_0070)  ' @0x851a
            If ((var_seg16_0070.prop_27 = (0))) Then  ' @0x852c
                var_seg16_0001.prop_07  ' partial @0x8540；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
                local_0500 = var_seg16_0001.prop_03  ' @0x8556
                var_seg16_0070.prop_1c = 2  ' @0x856a
                If (((local_0500 > 2) And (local_0500 < 8))) = False Then GoTo @0x868a  ' 保留標籤：target_mid_stmt；@0x8578
                var_seg16_013a.method_2("  Sum")  ' @0x8594；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Max")  ' @0x85c4；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Min")  ' @0x85f4；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Avg")  ' @0x8624；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Count")  ' @0x8654；method_2 推定 AddItem（Tier B 名稱）
                GoTo @0x8766  ' 保留標籤：branch_semantics_unverified；@0x8686
                If ((local_0500 = 8)) = False Then GoTo Label_8732  ' 保留標籤：unreachable_part
                var_seg16_013a.method_2("  Max")  ' @0x869a；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Min")  ' @0x86ca；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Count")  ' @0x86fa；method_2 推定 AddItem（Tier B 名稱）
                GoTo @0x8766  ' 保留標籤：user_goto_or_exit_unknown；@0x872c
                Label_8732:  ' 保留標籤（結構化證據不足）
                var_seg16_013a.method_2("  Count")  ' @0x8732；method_2 推定 AddItem（Tier B 名稱）
            Else
                var_seg16_013a.method_2("  Sum")  ' @0x876e；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Max")  ' @0x879e；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Min")  ' @0x87ce；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Avg")  ' @0x87fe；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Count")  ' @0x882e；method_2 推定 AddItem（Tier B 名稱）
            End If
            var_seg16_013a.method_2("  (none)")  ' @0x8864；method_2 推定 AddItem（Tier B 名稱）
            GoTo Label_a0ca  ' 保留標籤：branch_semantics_unverified；@0x8898
            If ((var_seg16_0070.prop_1c = 1)) = False Then GoTo @0x8c8a  ' 保留標籤：unreachable_part
            If ((var_seg16_0070.prop_27 = (0))) Then  ' @0x88b0
                var_seg16_0070.prop_1c = 5  ' @0x88c4
                global_04fa = 4  ' @0x88d2
                var_seg16_013a.method_12()  ' @0x88da；method_12 推定 Clear（Tier B 名稱）
                var_seg16_013a.prop_09 = -1  ' @0x88f8
                var_seg16_013a.method_2("  =   Is")  ' @0x8906；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  >= More than")  ' @0x893a；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  <= Less than")  ' @0x8974；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  LIKE")  ' @0x89ae；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  BETWEEN")  ' @0x89e0；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  IN")  ' @0x8a14；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  <> Is not")  ' @0x8a44；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  >   More than")  ' @0x8a7a；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  <   Less than")  ' @0x8ab4；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  NOT LIKE")  ' @0x8aee；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  NOT BETWEEN")  ' @0x8b24；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  NOT IN")  ' @0x8b5c；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  IS NULL")  ' @0x8b90；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  IS NOT NULL")  ' @0x8bc4；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  (none)")  ' @0x8bfc；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_006a.prop_09 = (0)  ' @0x8c30
                var_seg16_0146.prop_09 = -1  ' @0x8c3e
                var_seg16_0146 = var_seg16_0070  ' @0x8c4c
                var_seg16_0146.method_19()  ' @0x8c56
                var_seg16_0070.prop_1c = 5  ' @0x8c74
            End If
            GoTo Label_a0ca  ' 保留標籤：branch_semantics_unverified；@0x8c86
            If ((var_seg16_0070.prop_1c = 4)) = False Then GoTo @0x93a6  ' 保留標籤：unreachable_part
            var_seg16_0070.prop_1c = 1  ' @0x8c9e
            If ((var_seg16_0070.prop_27 = (0))) Then  ' @0x8cac
                var_seg16_0070.prop_1c = 4  ' @0x8cc0
                global_04fa = 4  ' @0x8cce
                var_seg16_013a.method_12()  ' @0x8cd6；method_12 推定 Clear（Tier B 名稱）
                var_seg16_013a.prop_09 = -1  ' @0x8cf4
                var_seg16_013a.method_2("  =   Is")  ' @0x8d02；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  >= More than")  ' @0x8d36；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  <= Less than")  ' @0x8d70；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  LIKE")  ' @0x8daa；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  BETWEEN")  ' @0x8ddc；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  IN")  ' @0x8e10；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  <> Is not")  ' @0x8e40；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  >   More than")  ' @0x8e76；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  <   Less than")  ' @0x8eb0；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  NOT LIKE")  ' @0x8eea；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  NOT BETWEEN")  ' @0x8f20；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  NOT IN")  ' @0x8f58；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  IS NULL")  ' @0x8f8c；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  IS NOT NULL")  ' @0x8fc0；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  (none)")  ' @0x8ff8；method_2 推定 AddItem（Tier B 名稱）
            Else
                var_seg16_0070.prop_1c = 4  ' @0x9032
                global_04fa = 4  ' @0x9040
                var_seg16_013a.method_12()  ' @0x9048；method_12 推定 Clear（Tier B 名稱）
                var_seg16_013a.prop_09 = -1  ' @0x9066
                var_seg16_013a.method_2("  =   Is")  ' @0x9074；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  >= More than")  ' @0x90a8；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  <= Less than")  ' @0x90e2；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  LIKE")  ' @0x911c；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  BETWEEN")  ' @0x914e；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  IN")  ' @0x9182；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  <> Is not")  ' @0x91b2；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  >   More than")  ' @0x91e8；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  <   Less than")  ' @0x9222；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  NOT LIKE")  ' @0x925c；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  NOT BETWEEN")  ' @0x9292；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  NOT IN")  ' @0x92ca；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  IS NULL")  ' @0x92fe；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  IS NOT NULL")  ' @0x9332；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  (none)")  ' @0x936a；method_2 推定 AddItem（Tier B 名稱）
            End If
            GoTo Label_a0ca  ' 保留標籤：branch_semantics_unverified；@0x93a2
            If (((var_seg16_0070.prop_1c = 5) Or (var_seg16_0070.prop_1c = 1))) = False Then GoTo @0x978c  ' 保留標籤：unreachable_part
            var_seg16_0070.prop_1c = 5  ' @0x93ca
            global_04fa = 4  ' @0x93d8
            var_seg16_013a.method_12()  ' @0x93e0；method_12 推定 Clear（Tier B 名稱）
            var_seg16_013a.prop_09 = -1  ' @0x93fe
            var_seg16_013a.method_2("  =   Is")  ' @0x940c；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  >= More than")  ' @0x9440；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  <= Less than")  ' @0x947a；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  LIKE")  ' @0x94b4；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  BETWEEN")  ' @0x94e6；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  IN")  ' @0x951a；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  <> Is not")  ' @0x954a；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  >   More than")  ' @0x9580；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  <   Less than")  ' @0x95ba；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  NOT LIKE")  ' @0x95f4；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  NOT BETWEEN")  ' @0x962a；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  NOT IN")  ' @0x9662；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  IS NULL")  ' @0x9696；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  IS NOT NULL")  ' @0x96ca；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  (none)")  ' @0x9702；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_006a.prop_09 = (0)  ' @0x9736
            var_seg16_0146.prop_09 = -1  ' @0x9744
            var_seg16_0146 = var_seg16_0070  ' @0x9752
            var_seg16_0146.method_19()  ' @0x975c
            var_seg16_0070.prop_1c = 5  ' @0x977a
            GoTo Label_a0ca  ' 保留標籤：branch_semantics_unverified；@0x9788
            If ((var_seg16_0070.prop_1c = 6)) = False Then GoTo @0x986e  ' 保留標籤：unreachable_part
            global_04fa = 6  ' @0x97a0
            var_seg16_013a.method_12()  ' @0x97a8；method_12 推定 Clear（Tier B 名稱）
            var_seg16_013a.prop_09 = -1  ' @0x97c6
            var_seg16_013a.method_2("  ASC")  ' @0x97d4；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  DESC")  ' @0x9804；method_2 推定 AddItem（Tier B 名稱）
            var_seg16_013a.method_2("  (none)")  ' @0x9836；method_2 推定 AddItem（Tier B 名稱）
            GoTo Label_a0ca  ' 保留標籤：branch_semantics_unverified；@0x986a
            If ((var_seg16_0070.prop_1c = 7)) = False Then GoTo @0x9e16  ' 保留標籤：unreachable_part
            var_seg16_013a.method_12()  ' @0x9882；method_12 推定 Clear（Tier B 名稱）
            var_seg16_013a.prop_09 = -1  ' @0x98a0
            global_04fa = 7  ' @0x98ae
            var_seg16_0070.prop_1c = 1  ' @0x98b6
            local_04fc = LTrim$(var_seg16_0070)  ' @0x98c4
            If ((var_seg16_0070.prop_27 = (0))) Then  ' @0x98d6
                var_seg16_0001.prop_07  ' partial @0x98ea；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
                local_0500 = var_seg16_0001.prop_03  ' @0x9900
                If ((local_0500 < 8)) = False Then GoTo @0x9a9a  ' 保留標籤：target_mid_stmt；@0x9914
                var_seg16_013a.method_2("  Currency")  ' @0x9924；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Standard")  ' @0x995a；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Fixed")  ' @0x9990；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  #,##0.0000")  ' @0x99c2；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  #,##0.00")  ' @0x99fa；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  #,##0")  ' @0x9a30；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Percent")  ' @0x9a62；method_2 推定 AddItem（Tier B 名稱）
                GoTo @0x9b88  ' 保留標籤：branch_semantics_unverified；@0x9a96
                If ((local_0500 = 8)) = False Then GoTo @0x9b88  ' 保留標籤：unreachable_part
                var_seg16_013a.method_2("  Short Date")  ' @0x9aaa；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  mm/dd/yy")  ' @0x9ae2；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  yy/mm/dd")  ' @0x9b18；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  mmm d,yyyy")  ' @0x9b4e；method_2 推定 AddItem（Tier B 名稱）
            Else
                var_seg16_013a.method_2("  Currency")  ' @0x9b90；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Standard")  ' @0x9bc6；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Fixed")  ' @0x9bfc；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  #,##0.0000")  ' @0x9c2e；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  #,##0.00")  ' @0x9c66；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  #,##0")  ' @0x9c9c；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Percent")  ' @0x9cce；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Short Date")  ' @0x9d02；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  mm/dd/yy")  ' @0x9d3a；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  yy/mm/dd")  ' @0x9d70；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Yes/No")  ' @0x9da6；method_2 推定 AddItem（Tier B 名稱）
            End If
            var_seg16_013a.method_2("  (none)")  ' @0x9dde；method_2 推定 AddItem（Tier B 名稱）
            GoTo Label_a0ca  ' 保留標籤：branch_semantics_unverified；@0x9e12
            If ((var_seg16_0070.prop_1c = 8)) = False Then GoTo Label_a0ca  ' 保留標籤：unreachable_part
            On Error GoTo @0xfffe  ' @0x9e2a
            var_seg16_013a.method_12()  ' @0x9e30；method_12 推定 Clear（Tier B 名稱）
            var_seg16_013a.prop_09 = -1  ' @0x9e4e
            global_04fa = 8  ' @0x9e5c
            var_seg16_0070.prop_1c = 1  ' @0x9e64
            local_04fc = LTrim$(var_seg16_0070)  ' @0x9e72
            var_seg16_0001.prop_07  ' partial @0x9e84；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
            local_0500 = var_seg16_0001.prop_03  ' @0x9e9a
            var_seg16_0070.prop_1c = 8  ' @0x9eae
            If (((local_0500 < 8) Or (Err > 0))) Then  ' @0x9ebc
                var_seg16_013a.method_2("  Sum")  ' @0x9ed6；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Max")  ' @0x9f06；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Min")  ' @0x9f36；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Avg")  ' @0x9f66；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  Count")  ' @0x9f96；method_2 推定 AddItem（Tier B 名稱）
                var_seg16_013a.method_2("  All")  ' @0x9fc8；method_2 推定 AddItem（Tier B 名稱）
            Else
                var_seg16_013a.method_2("  Count")  ' @0x9ffe；method_2 推定 AddItem（Tier B 名稱）
            End If
            var_seg16_0070.prop_1c = 2  ' @0xa034
            If ((var_seg16_0070 = "Count")) Then  ' @0xa042
                var_seg16_013a.method_2("  Sum")  ' @0xa05e；method_2 推定 AddItem（Tier B 名稱）
            End If
            var_seg16_013a.method_2("  (none)")  ' @0xa092；method_2 推定 AddItem（Tier B 名稱）
            Label_a0ca:  ' 保留標籤（結構化證據不足）
            Err = 0  ' @0xa0ca
            If ((Err <> 0)) Then  ' @0xa0d6
                Beep  ' @0xa0e2
            End If
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Thegrid_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (((var_seg16_0070.prop_1c <> 1) And (local_0504 = 46))) Then  ' @0xa0f8
        If ((var_seg16_0070.prop_1c = (0))) = False Then GoTo @0xa1a4  ' 保留標籤：target_mid_stmt；@0xa11a
        var_seg16_0070.prop_27 = LoadPicture(frame_space)  ' @0xa12e
        var_seg16_0070.prop_1c = 2  ' @0xa148
        If ((var_seg16_0070 = "")) Then  ' @0xa156
            var_seg16_0070.prop_1c = 6  ' @0xa16e
            var_seg16_0070 = ""  ' @0xa17c
        End If
        var_seg16_0070.prop_1c = (0)  ' @0xa192
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xa1a0
        If ((var_seg16_0070.prop_1c = 5)) = False Then GoTo Label_a1d0  ' 保留標籤：unreachable_part
        var_seg16_0146 = ""  ' @0xa1b8
        GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0xa1ca
        Label_a1d0:  ' 保留標籤（結構化證據不足）
        If ((var_seg16_0070.prop_25 <> 1)) Then  ' @0xa1d0
            var_seg16_0070.prop_22 = ""  ' @0xa1e4
            var_seg16_0070.prop_23 = var_seg16_0070.prop_1b  ' @0xa1fa
            var_seg16_0070.prop_24 = var_seg16_0070.prop_1b  ' @0xa20c
            var_seg16_0070.prop_25 = var_seg16_0070.prop_1c  ' @0xa21e
            var_seg16_0070.prop_26 = var_seg16_0070.prop_1c  ' @0xa230
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Thegrid_LostFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 8）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xa3de  ' @0xa256
    If ((var_seg16_0070.prop_1c = 5)) Then  ' @0xa25c
        If ((var_seg16_0070 <> "")) Then  ' @0xa270
            var_seg16_0070.prop_1c = 4  ' @0xa288
            If ((var_seg16_0070 = "")) Then  ' @0xa296
                var_seg16_0070.prop_1c = 1  ' @0xa2ae
                local_0508 = InStr(var_seg16_0070, ".")  ' @0xa2bc
                If ((local_0508 = (0))) Then  ' @0xa2d4
                    local_050c = var_seg16_0170  ' @0xa2e4
                    local_0510 = var_seg16_0070  ' @0xa2ee
                Else
                    local_0514 = Left$(var_seg16_0070, (local_0508 - 1))  ' @0xa2fe
                    local_0510 = Mid$(var_seg16_0070, (local_0508 + 1))  ' @0xa31c
                End If
                var_seg16_0001.prop_07  ' partial @0xa33e；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
                local_0518 = var_seg16_0001.prop_03  ' @0xa354
                var_seg16_0070.prop_1c = 4  ' @0xa368
                If ((local_0518 < 8)) = False Then GoTo @0xa39c  ' 保留標籤：target_mid_stmt；@0xa376
                var_seg16_0070 = "="  ' @0xa386
                GoTo Label_a3ca  ' 保留標籤：branch_semantics_unverified；@0xa398
                If ((local_0518 = 10)) = False Then GoTo Label_a3ca  ' 保留標籤：unreachable_part
                var_seg16_0070 = "LIKE"  ' @0xa3ac
            End If
            Label_a3ca:  ' 保留標籤（結構化證據不足）
            var_seg16_0070.prop_1c = 5  ' @0xa3ca
        End If
    End If
End Sub

Sub Thegrid_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 9）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On local_0524 GoTo @0xa51c  ' @0xa3f4
    If ((var_seg16_0070.prop_1c = 1)) Then  ' @0xa402
        If ((var_seg16_0070.prop_27 <> (0))) Then  ' @0xa416
            var_seg16_006a = var_seg16_0070  ' @0xa42a
            var_seg16_0146.prop_09 = (0)  ' @0xa434
            var_seg16_006a.prop_09 = -1  ' @0xa442
            var_seg16_006a.method_19()  ' @0xa450
            var_seg16_013a.method_12()  ' @0xa46e；method_12 推定 Clear（Tier B 名稱）
            var_seg16_0146.prop_09 = (0)  ' @0xa48c
            var_seg16_013a.prop_09 = (0)  ' @0xa49a
        Else
            var_seg16_006a.prop_09 = (0)  ' @0xa4ae
        End If
    End If
    If ((var_seg16_0070.prop_1c = (0))) Then  ' @0xa4c4
        var_seg16_0070.prop_2d = (0)  ' @0xa4d8
        local_0528 = Timer()  ' @0xa4e6
        global_052c = local_0522  ' @0xa4f0
        var_seg16_0070.prop_1c = 1  ' @0xa4fc
        var_seg16_0070.prop_1c = (0)  ' @0xa50a
    End If
End Sub

Sub Thegrid_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:Grid（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg16_0064.prop_0a = (0)  ' @0xa532
End Sub

Sub Thelist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0536 = var_seg16_0070.prop_1b  ' @0xa548
    var_seg16_0070.prop_1c = global_04fa  ' @0xa556
    If ((LTrim$(var_seg16_013a) = "(none)")) Then  ' @0xa566
        local_053a = ""  ' @0xa58c
        If ((global_04fa = 2)) Then  ' @0xa59e
            var_seg16_0070.prop_1c = (0)  ' @0xa5ac
            If ((var_seg16_0070.prop_27 = (0))) Then  ' @0xa5ba
                var_seg16_0070.prop_1c = 6  ' @0xa5ce
                var_seg16_0070 = ""  ' @0xa5dc
                var_seg16_0070.prop_1c = 7  ' @0xa5ee
                var_seg16_0070 = ""  ' @0xa5fc
                var_seg16_0070.prop_1c = 8  ' @0xa60e
                var_seg16_0070 = ""  ' @0xa61c
            End If
            var_seg16_0070.prop_1c = 2  ' @0xa632
        End If
    Else
        local_053a = LTrim$(var_seg16_013a)  ' @0xa64a
    End If
    var_seg16_0070 = local_053a  ' @0xa660
    If ((((global_04fa = 6) Or (global_04fa = 7)) Or (global_04fa = 8))) = False Then GoTo @0xa70a  ' 保留標籤：target_mid_stmt；@0xa66a
    If ((LTrim$(var_seg16_013a) = "(none)")) Then  ' @0xa68c
        GoTo Label_a706  ' 空 Then 本體（原 GoTo join）
    Else
        var_seg16_0070.prop_1c = 2  ' @0xa6b8
        If ((var_seg16_0070 = "")) Then  ' @0xa6c6
            var_seg16_0070.prop_1c = (0)  ' @0xa6de
            var_seg16_0070.prop_27 = var_seg16_0076.prop_02  ' @0xa6ec
        End If
    End If
    Label_a706:  ' 保留標籤（結構化證據不足）
    GoTo Label_a820  ' 保留標籤：branch_semantics_unverified；@0xa706
    If ((global_04fa = 2)) = False Then GoTo @0xa7a6  ' 保留標籤：unreachable_part
    If ((LTrim$(var_seg16_013a) <> "(none)")) Then  ' @0xa718
        var_seg16_0070.prop_1c = (0)  ' @0xa73e
        For var_seg16_053e = 1 To (var_seg16_0070.prop_17 - 1)  ' @0xa74c
            var_seg16_0070.prop_1b = local_053e  ' @0xa76a
            var_seg16_0070.prop_27 = LoadPicture(frame_space)  ' @0xa778
        Next var_seg16_053e  ' @0xa792
    End If
    GoTo Label_a820  ' 保留標籤：branch_semantics_unverified；@0xa7a2
    If ((global_04fa = 4)) = False Then GoTo Label_a820  ' 保留標籤：unreachable_part
    var_seg16_0070.prop_1c = 4  ' @0xa7b4
    Call SQLForm_Proc35()  ' @0xa7c2
    var_seg16_006a.prop_09 = (0)  ' @0xa7ca
    var_seg16_0146.prop_09 = -1  ' @0xa7d8
    var_seg16_0070.prop_1c = 5  ' @0xa7e6
    var_seg16_0146 = var_seg16_0070  ' @0xa7f4
    var_seg16_0146.method_19()  ' @0xa7fe
    Label_a820:  ' 保留標籤（結構化證據不足）
    var_seg16_0070.prop_1c = global_04fa  ' @0xa820
    var_seg16_0070.prop_1b = local_0536  ' @0xa830
End Sub

Sub viewsql_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xa846
    var_seg16_013a.method_12()  ' @0xa84c；method_12 推定 Clear（Tier B 名稱）
    var_seg16_0140.prop_09 = (0)  ' @0xa86a
    var_seg16_014c.prop_04 = var_seg16_00b0.prop_04  ' @0xa878
    var_seg16_014c.prop_07 = var_seg16_00b0.prop_07  ' @0xa88a
    var_seg16_014c.prop_09 = -1  ' @0xa89c
    If ((var_seg16_014c = "")) Then  ' @0xa8aa
        var_seg16_014c.method_19()  ' @0xa8c2
    End If
End Sub

