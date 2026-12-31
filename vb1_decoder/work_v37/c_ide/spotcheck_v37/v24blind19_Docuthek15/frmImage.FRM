VERSION 2.00
Begin Form frmImage
   Caption         =   "New"
   ClientHeight    =   4590
   ClientLeft      =   2265
   ClientTop       =   3690
   ClientWidth     =   5880
   Height          =   4590
   Icon            =   frmImage.FRX:0000
   Left            =   2265
   LinkTopic       =   "Form1"
   MDIChild        =   -1   'True
   ScaleMode       =   1
   Tag             =   "1"
   Top             =   3690
   Width           =   5880
   Begin ImageMan ImageMan2
      AppendImage     =   0   ' [inferred VBX prop name]
      AutoDraw        =   255   ' [inferred VBX prop name]
      AutoScale       =   1   ' [inferred VBX prop name]
      BackColor       =   &H00FFFFFF&   ' [inferred VBX prop name]
      Compression     =   5   ' [inferred VBX prop name]
      DitherMethod    =   1   ' [inferred VBX prop name]
      DragMode        =   1   ' [inferred VBX prop name]
      Ext             =   0   ' [inferred VBX prop name]
      Height          =   1212
      Left            =   60
      Overwrite       =   0   ' [inferred VBX prop name]
      Quality         =   0   ' [inferred VBX prop name]
      ScaleHeight     =   0   ' [inferred VBX prop name]
      ScaleLeft       =   0   ' [inferred VBX prop name]
      ScaleTop        =   0   ' [inferred VBX prop name]
      ScaleWidth      =   0   ' [inferred VBX prop name]
      Scrollbars      =   0   ' [inferred VBX prop name]
      Select          =   0   ' [inferred VBX prop name]
      TabIndex        =   2   ' [inferred VBX prop name]
      Top             =   30
      Visible         =   0   'False   ' [inferred VBX prop name]
      Width           =   1812
   End
   Begin ListBox Pagelist
      Height          =   1590
      Left            =   5940
      TabIndex        =   1
      Top             =   60
      Visible         =   0   'False
      Width           =   855
   End
   Begin ImageMan ImageMan1
      AppendImage     =   0   ' [inferred VBX prop name]
      AutoDraw        =   0   ' [inferred VBX prop name]
      AutoScale       =   0   ' [inferred VBX prop name]
      BackColor       =   &H00FFFFFF&   ' [inferred VBX prop name]
      BorderStyle     =   0   ' [inferred VBX prop name]
      Compression     =   0   ' [inferred VBX prop name]
      DitherMethod    =   1   ' [inferred VBX prop name]
      Ext             =   0   ' [inferred VBX prop name]
      Height          =   4152
      Left            =   0
      Overwrite       =   0   ' [inferred VBX prop name]
      Quality         =   0   ' [inferred VBX prop name]
      ScaleHeight     =   0   ' [inferred VBX prop name]
      ScaleLeft       =   0   ' [inferred VBX prop name]
      ScaleTop        =   0   ' [inferred VBX prop name]
      ScaleWidth      =   0   ' [inferred VBX prop name]
      Scrollbars      =   255   ' [inferred VBX prop name]
      Select          =   0   ' [inferred VBX prop name]
      TabIndex        =   0   ' [inferred VBX prop name]
      Top             =   120
      Width           =   5196
   End
   Begin CommonDialog CD1
   End
   Begin Menu mnuFile
      Caption         =   "&File"
      Begin Menu mnuNew
         Caption         =   "&New Image File"
         Shortcut        =   %{BKSP}   ' [Alt+Bksp]
      End
      Begin Menu mnuOpen
         Caption         =   "&Open Image File"
         Shortcut        =   ^O   ' [Ctrl+O]
      End
      Begin Menu dash25
         Caption         =   "-"
      End
      Begin Menu mnuBrowseNext
         Caption         =   "Open - Next Image File "
         Shortcut        =   {F5}   ' [F5]
      End
      Begin Menu mnuBorowsePrior
         Caption         =   "Open - Prior Image File"
         Shortcut        =   {F4}   ' [F4]
      End
      Begin Menu mnuOpenNextQ
         Caption         =   "Open - Next Image (Query) "
         Shortcut        =   +{F7}   ' [Shift+F7]
      End
      Begin Menu mnuOpenPriorQ
         Caption         =   "Open - Prior Image (Query)"
         Shortcut        =   +{F6}   ' [Shift+F6]
      End
      Begin Menu dash24
         Caption         =   "-"
      End
      Begin Menu mnuClose
         Caption         =   "&Close Image"
      End
      Begin Menu mnuSaveAs
         Caption         =   "&Save Image As"
         Shortcut        =   ^S   ' [Ctrl+S]
      End
      Begin Menu mnuPrint
         Caption         =   "&Print Image"
         Shortcut        =   ^P   ' [Ctrl+P]
      End
      Begin Menu mnuSep
         Caption         =   "-"
         Index           =   1
      End
      Begin Menu mnuArrangePage
         Caption         =   "Renumber/Delete Pages"
      End
      Begin Menu mnuGlobalFormat
         Caption         =   "Global File Formatting"
      End
      Begin Menu mnuSep3
         Caption         =   "-"
      End
      Begin Menu mnuDisksub
         Caption         =   "&Disk Drive Substitution"
      End
      Begin Menu dash72
         Caption         =   "-"
      End
      Begin Menu mnuExit
         Caption         =   "E&xit"
      End
   End
   Begin Menu mnuEdit
      Caption         =   "&Edit"
      Begin Menu mnuCopy
         Caption         =   "&Copy"
         Shortcut        =   ^C   ' [Ctrl+C]
      End
      Begin Menu mnuPaste
         Caption         =   "&Paste"
         Shortcut        =   ^V   ' [Ctrl+V]
      End
      Begin Menu mnuBlankout
         Caption         =   "&Blankout"
         Shortcut        =   ^B   ' [Ctrl+B]
         Visible         =   0   'False
      End
   End
   Begin Menu mnuView
      Caption         =   "&View"
      Begin Menu mnu10
         Caption         =   "10%"
      End
      Begin Menu mnu25
         Caption         =   "25%"
      End
      Begin Menu mnu50
         Caption         =   "50%"
      End
      Begin Menu mnu75
         Caption         =   "&75%"
      End
      Begin Menu mnuActualSize
         Caption         =   "&Actual Size"
         Checked         =   -1   'True
         Shortcut        =   ^A   ' [Ctrl+A]
      End
      Begin Menu mnu150
         Caption         =   "150%"
      End
      Begin Menu mnu200
         Caption         =   "200%"
      End
      Begin Menu mnu300
         Caption         =   "300%"
      End
      Begin Menu mnu400
         Caption         =   "400%"
      End
      Begin Menu mnu500
         Caption         =   "500%"
      End
      Begin Menu mnuFit
         Caption         =   "&Fit in Window"
         Shortcut        =   ^F   ' [Ctrl+F]
      End
      Begin Menu mnuSep2
         Caption         =   "-"
      End
      Begin Menu mnuZoomin
         Caption         =   "&Zoom"
         Shortcut        =   ^Z   ' [Ctrl+Z]
      End
      Begin Menu mnuAutoZoom
         Caption         =   "A&utoZoom"
         Shortcut        =   {F6}   ' [F6]
      End
      Begin Menu mnuinvert
         Caption         =   "&Invert"
         Visible         =   0   'False
      End
      Begin Menu mnurotate
         Caption         =   "&Rotate"
         Begin Menu mnu90deg
            Caption         =   "&90 Degrees"
         End
         Begin Menu mnu180deg
            Caption         =   "&180 Degrees"
            Shortcut        =   ^R   ' [Ctrl+R]
         End
         Begin Menu mnu270deg
            Caption         =   "&270 Degrees"
         End
      End
      Begin Menu mnuStretch
         Caption         =   "&Stretch to Window"
         Visible         =   0   'False
      End
      Begin Menu dash3
         Caption         =   "-"
      End
      Begin Menu mnunextpg
         Caption         =   "&Next Page"
         Enabled         =   0   'False
         Shortcut        =   ^N   ' [Ctrl+N]
      End
      Begin Menu mnuprevpg
         Caption         =   "&Previous Page"
         Enabled         =   0   'False
      End
      Begin Menu mnufirstpg
         Caption         =   "&First Page"
         Enabled         =   0   'False
      End
      Begin Menu mnulastpg
         Caption         =   "&Last Page"
         Enabled         =   0   'False
      End
      Begin Menu mnuSelectPg
         Caption         =   "Select &Page"
         Enabled         =   0   'False
      End
      Begin Menu dash61
         Caption         =   "-"
      End
      Begin Menu mnuResetSize
         Caption         =   "Set Window Si&ze"
         Shortcut        =   {F7}   ' [F7]
      End
   End
   Begin Menu mnuScan
      Caption         =   "&Scan"
      Visible         =   0   'False
      Begin Menu mnuScanSetup
         Caption         =   "Scanner &Setup"
      End
      Begin Menu mnuScannerDialog
         Caption         =   "Scanner &Dialog"
      End
      Begin Menu mnuScanSingle
         Caption         =   "Scan to File (&individual)"
      End
      Begin Menu mnuScanBatch
         Caption         =   "Scan to File (&batch)"
      End
      Begin Menu mnuScanScreen
         Caption         =   "Scan to Scr&een"
      End
      Begin Menu mnuScanClip
         Caption         =   "Scan to &Clipboard"
      End
      Begin Menu mnuScanAppend
         Caption         =   "Scan to File (&append)"
      End
   End
   Begin Menu mnuMenu
      Caption         =   "&Menu"
      Begin Menu mnuDatabase
         Caption         =   "&Database Selection"
         Shortcut        =   {F9}   ' [F9]
      End
      Begin Menu mnuQuerysub
         Caption         =   "&Query"
         Shortcut        =   {F8}   ' [F8]
      End
      Begin Menu mnuIndexform
         Caption         =   "&Data Edit and Indexing "
         Shortcut        =   {F12}   ' [F12]
      End
   End
   Begin Menu mnuWindow
      Caption         =   "&Window"
      WindowList      =   -1   'True
      Begin Menu mnuCascade
         Caption         =   "&Cascade"
      End
      Begin Menu mnuTile
         Caption         =   "&Tile"
      End
      Begin Menu mnuArrange
         Caption         =   "&Arrange Icons"
      End
      Begin Menu dash1
         Caption         =   "-"
      End
      Begin Menu mnuclear
         Caption         =   "&Clear Screen"
      End
   End
   Begin Menu mnuHelp
      Caption         =   "&Help"
      Begin Menu mnuAbout
         Caption         =   "Online &Help "
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [frmImage] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [frmImage] [event-tail] ff23 d92d00000000000000000000112e492e812e0000a12d000000000000000000000000000000000000000000000000 (raw, not a design property)
' [frmImage] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [ImageMan2] [VBX class ImageMan: requires the original .VBX; class name inferred from stream]
' [ImageMan2] [event-tail] ff20 00000000992fd12f0000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [ImageMan2] [unresolved] prop_23 (Picture) = 0 (picture-like name, integer value preserved)
' [Pagelist] [event-tail] ff12 313b00000000000000000000000000000000000000000000 (raw, not a design property)
' [ImageMan1] [VBX class ImageMan: requires the original .VBX; class name inferred from stream]
' [ImageMan1] [event-tail] ff20 b92e0000f12e00000000000000000000000000000000292f00000000612f00000000000000000000 (raw, not a design property)
' [ImageMan1] [unresolved] prop_23 (Picture) = 0 (picture-like name, integer value preserved)
' [CD1] [VBX class CommonDialog: requires the original .VBX; class name inferred from stream]
' [mnuFile] [event-tail] ff1 2936 (raw, not a design property)
' [mnuFile] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuNew] [event-tail] ff1 b137 (raw, not a design property)
' [mnuNew] [structural] prop_8 = 75 (Shortcut code, encoded as Shortcut line below)
' [mnuOpen] [event-tail] ff1 2138 (raw, not a design property)
' [mnuOpen] [structural] prop_8 = 15 (Shortcut code, encoded as Shortcut line below)
' [dash25] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuBrowseNext] [event-tail] ff1 3134 (raw, not a design property)
' [mnuBrowseNext] [structural] prop_8 = 31 (Shortcut code, encoded as Shortcut line below)
' [mnuBorowsePrior] [event-tail] ff1 f933 (raw, not a design property)
' [mnuBorowsePrior] [structural] prop_8 = 30 (Shortcut code, encoded as Shortcut line below)
' [mnuOpenNextQ] [event-tail] ff1 5938 (raw, not a design property)
' [mnuOpenNextQ] [structural] prop_8 = 55 (Shortcut code, encoded as Shortcut line below)
' [mnuOpenPriorQ] [event-tail] ff1 9138 (raw, not a design property)
' [mnuOpenPriorQ] [structural] prop_8 = 54 (Shortcut code, encoded as Shortcut line below)
' [dash24] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuClose] [event-tail] ff1 d934 (raw, not a design property)
' [mnuClose] [structural] prop_8 = 77 (Shortcut code, encoded as Shortcut line below)
' [mnuClose] [unresolved] Shortcut code 77 (no FRM token)
' [mnuSaveAs] [event-tail] ff1 e139 (raw, not a design property)
' [mnuSaveAs] [structural] prop_8 = 19 (Shortcut code, encoded as Shortcut line below)
' [mnuPrint] [event-tail] ff1 3939 (raw, not a design property)
' [mnuPrint] [structural] prop_8 = 16 (Shortcut code, encoded as Shortcut line below)
' [mnuSep] [event-tail] ff0  (raw, not a design property)
' [mnuSep] [structural] prop_6 = 255 (separator flag, encoded as Caption "-")
' [mnuArrangePage] [event-tail] ff1 5133 (raw, not a design property)
' [mnuGlobalFormat] [event-tail] ff1 d136 (raw, not a design property)
' [mnuSep3] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuDisksub] [event-tail] ff1 8135 (raw, not a design property)
' [dash72] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuExit] [event-tail] ff1 f135 (raw, not a design property)
' [mnuEdit] [event-tail] ff1 b935 (raw, not a design property)
' [mnuEdit] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuCopy] [event-tail] ff1 1135 (raw, not a design property)
' [mnuCopy] [structural] prop_8 = 3 (Shortcut code, encoded as Shortcut line below)
' [mnuPaste] [event-tail] ff1 c938 (raw, not a design property)
' [mnuPaste] [structural] prop_8 = 22 (Shortcut code, encoded as Shortcut line below)
' [mnuBlankout] [event-tail] ff1 c133 (raw, not a design property)
' [mnuBlankout] [structural] prop_8 = 2 (Shortcut code, encoded as Shortcut line below)
' [mnuView] [event-tail] ff1 c13a (raw, not a design property)
' [mnuView] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnu10] [event-tail] ff1 0930 (raw, not a design property)
' [mnu25] [event-tail] ff1 e930 (raw, not a design property)
' [mnu50] [event-tail] ff1 c931 (raw, not a design property)
' [mnu75] [event-tail] ff1 3932 (raw, not a design property)
' [mnuActualSize] [event-tail] ff1 e132 (raw, not a design property)
' [mnuActualSize] [structural] prop_8 = 1 (Shortcut code, encoded as Shortcut line below)
' [mnu150] [event-tail] ff1 4130 (raw, not a design property)
' [mnu200] [event-tail] ff1 b130 (raw, not a design property)
' [mnu300] [event-tail] ff1 5931 (raw, not a design property)
' [mnu400] [event-tail] ff1 9131 (raw, not a design property)
' [mnu500] [event-tail] ff1 0132 (raw, not a design property)
' [mnuFit] [event-tail] ff1 9936 (raw, not a design property)
' [mnuFit] [structural] prop_8 = 6 (Shortcut code, encoded as Shortcut line below)
' [mnuSep2] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuZoomin] [event-tail] ff1 f93a (raw, not a design property)
' [mnuZoomin] [structural] prop_8 = 26 (Shortcut code, encoded as Shortcut line below)
' [mnuAutoZoom] [event-tail] ff1 8933 (raw, not a design property)
' [mnuAutoZoom] [structural] prop_8 = 32 (Shortcut code, encoded as Shortcut line below)
' [mnuinvert] [event-tail] ff1 4137 (raw, not a design property)
' [mnurotate] [event-tail] ff0  (raw, not a design property)
' [mnurotate] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnu90deg] [event-tail] ff1 7132 (raw, not a design property)
' [mnu180deg] [event-tail] ff1 7930 (raw, not a design property)
' [mnu180deg] [structural] prop_8 = 18 (Shortcut code, encoded as Shortcut line below)
' [mnu270deg] [event-tail] ff1 2131 (raw, not a design property)
' [mnuStretch] [event-tail] ff1 513a (raw, not a design property)
' [dash3] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnunextpg] [event-tail] ff1 e937 (raw, not a design property)
' [mnunextpg] [structural] prop_8 = 14 (Shortcut code, encoded as Shortcut line below)
' [mnuprevpg] [event-tail] ff1 0139 (raw, not a design property)
' [mnufirstpg] [event-tail] ff1 6136 (raw, not a design property)
' [mnulastpg] [event-tail] ff1 7937 (raw, not a design property)
' [mnuSelectPg] [event-tail] ff1 193a (raw, not a design property)
' [dash61] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuResetSize] [event-tail] ff1 a939 (raw, not a design property)
' [mnuResetSize] [structural] prop_8 = 33 (Shortcut code, encoded as Shortcut line below)
' [mnuScan] [event-tail] ff0  (raw, not a design property)
' [mnuScan] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuScanSetup] [event-tail] ff0  (raw, not a design property)
' [mnuScannerDialog] [event-tail] ff0  (raw, not a design property)
' [mnuScanSingle] [event-tail] ff0  (raw, not a design property)
' [mnuScanBatch] [event-tail] ff0  (raw, not a design property)
' [mnuScanScreen] [event-tail] ff0  (raw, not a design property)
' [mnuScanClip] [event-tail] ff0  (raw, not a design property)
' [mnuScanAppend] [event-tail] ff0  (raw, not a design property)
' [mnuMenu] [event-tail] ff0  (raw, not a design property)
' [mnuMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuDatabase] [event-tail] ff1 4935 (raw, not a design property)
' [mnuDatabase] [structural] prop_8 = 35 (Shortcut code, encoded as Shortcut line below)
' [mnuQuerysub] [event-tail] ff1 7139 (raw, not a design property)
' [mnuQuerysub] [structural] prop_8 = 34 (Shortcut code, encoded as Shortcut line below)
' [mnuIndexform] [event-tail] ff1 0937 (raw, not a design property)
' [mnuIndexform] [structural] prop_8 = 37 (Shortcut code, encoded as Shortcut line below)
' [mnuWindow] [event-tail] ff0  (raw, not a design property)
' [mnuWindow] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuCascade] [event-tail] ff1 6934 (raw, not a design property)
' [mnuTile] [event-tail] ff1 893a (raw, not a design property)
' [mnuArrange] [event-tail] ff1 1933 (raw, not a design property)
' [dash1] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuclear] [event-tail] ff1 a134 (raw, not a design property)
' [mnuHelp] [event-tail] ff0  (raw, not a design property)
' [mnuHelp] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuAbout] [event-tail] ff1 a932 (raw, not a design property)

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x2
    Set var_seg11_0020 = Me  ' @0x8
    Call seg4_Proc3()  ' @0x12
End Sub

Sub Form_DragDrop(Source As Object, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_0024 = (local_0026 - var_seg11_001a)  ' @0x22
    local_0024 = (local_0028 - var_seg11_001c)  ' @0x3a
    var_seg11_001a = 0  ' @0x52
    var_seg11_001c = 0  ' @0x5a
    var_seg11_0030 = (global_002c.prop_03 - 1440)  ' @0x62
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0034 = Timer()  ' @0x80
    If ((global_0038 = 0)) Then  ' @0x8a
        global_0038 = 100  ' @0x98
    End If
    If ((global_003a = 0)) Then  ' @0xa6
        If ((global_002c.prop_02 > 9601)) Then  ' @0xb4
            var_seg11_003e = 9600  ' @0xca
        Else
            var_seg11_003e = 6960  ' @0xdc
        End If
        var_seg11_0030 = (global_002c.prop_03 - 1800)  ' @0xec
    Else
        var_seg11_003e = global_003a  ' @0x108
        var_seg11_0030 = global_0042  ' @0x114
    End If
    var_seg11_0046 = 15  ' @0x124
    var_seg11_004e.prop_09 = var_seg11_004a  ' @0x130
    ctl_4(4).prop_08 = -1  ' @0x13e
    ctl_4(5).prop_08 = -1  ' @0x156
    ctl_4(7).prop_08 = -1  ' @0x16e
    var_seg11_0058.prop_04 = (0)  ' @0x186
    If ((global_0038 = 100)) = False Then GoTo @0x1b6  ' 保留標籤：target_mid_stmt；@0x194
    var_seg11_0058.prop_04 = -1  ' @0x1a4
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1b2
    If ((global_0038 = 300)) = False Then GoTo @0x1d8  ' 保留標籤：unreachable_part
    var_seg11_005e.prop_04 = -1  ' @0x1c6
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1d4
    If ((global_0038 = 200)) = False Then GoTo @0x1fa  ' 保留標籤：unreachable_part
    var_seg11_0064.prop_04 = -1  ' @0x1e8
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1f6
    If ((global_0038 = 10)) = False Then GoTo @0x21a  ' 保留標籤：unreachable_part
    var_seg11_006a.prop_04 = -1  ' @0x208
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x216
    If ((global_0038 = 25)) = False Then GoTo @0x23c  ' 保留標籤：unreachable_part
    var_seg11_0070.prop_04 = -1  ' @0x22a
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x238
    If ((global_0038 = 50)) = False Then GoTo @0x25e  ' 保留標籤：unreachable_part
    var_seg11_0076.prop_04 = -1  ' @0x24c
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x25a
    If ((global_0038 = 75)) = False Then GoTo @0x280  ' 保留標籤：unreachable_part
    var_seg11_007c.prop_04 = -1  ' @0x26e
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x27c
    If ((global_0038 = 150)) = False Then GoTo @0x2a2  ' 保留標籤：unreachable_part
    var_seg11_0082.prop_04 = -1  ' @0x290
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x29e
    If ((global_0038 = 200)) = False Then GoTo @0x2c4  ' 保留標籤：unreachable_part
    var_seg11_0064.prop_04 = -1  ' @0x2b2
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2c0
    If ((global_0038 = 400)) = False Then GoTo @0x2e6  ' 保留標籤：unreachable_part
    var_seg11_0088.prop_04 = -1  ' @0x2d4
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2e2
    If ((global_0038 = 500)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    var_seg11_008e.prop_04 = -1  ' @0x2f6
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Resize()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x310
    var_seg11_0094.prop_04 = (0)  ' @0x316
    var_seg11_0094.prop_03 = (0)  ' @0x324
    var_seg11_0094.prop_05 = (Me.prop_17 - 60)  ' @0x332
    var_seg11_0094.prop_06 = Me.prop_18  ' @0x34a
    var_seg11_0094.method_4()  ' @0x35a
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0x380
    var_seg11_009a(Me.prop_2f) = -1  ' @0x386
End Sub

Sub ImageMan1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:ImageMan（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg11_00a2.prop_07 = (0)  ' @0x3a0
End Sub

Sub ImageMan1_DragDrop(Source As Object, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:ImageMan（推定），index 2）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_00a8 = (local_00aa - var_seg11_001a)  ' @0x3b6
    local_00a8 = (local_00ac - var_seg11_001c)  ' @0x3ce
    var_seg11_001a = 0  ' @0x3e6
    var_seg11_001c = 0  ' @0x3ee
End Sub

Sub ImageMan1_MouseUp(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:ImageMan（推定），index 11）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    print_file.Print "MouseUp received"  ' @0x3fe
End Sub

Sub ImageMan1_Select(ByVal arg1 As Single, ByVal arg2 As Single, ByVal arg3 As Single, ByVal arg4 As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:ImageMan（推定），index 14）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x8b0  ' @0x42a
    If ((((local_00ba - local_00b6) < 10#) And ((local_00bc - local_00b8) < 10#))) Then  ' @0x430
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        var_seg11_00c0.prop_05 = -1  ' @0x462
        global_0020.prop_03 = 11  ' @0x470
        global_0020.prop_03 = local_00b6  ' @0x484
        global_0020.prop_03 = local_00b8  ' @0x498
        global_0020.prop_03 = local_00ba  ' @0x4ac
        global_0020.prop_03 = local_00bc  ' @0x4c0
        var_seg11_00c4 = local_00b6  ' @0x4d4
        var_seg11_00c6 = local_00b8  ' @0x4de
        var_seg11_00c8 = local_00ba  ' @0x4e8
        var_seg11_00ca = local_00bc  ' @0x4f2
        If ((var_seg11_00cc = "copy")) = False Then GoTo @0x52e  ' 保留標籤：target_mid_stmt；@0x4fc
        global_0020.prop_03 = 1  ' @0x518
        GoTo Label_087a  ' 保留標籤：branch_semantics_unverified；@0x52a
        If ((var_seg11_00cc = "zoom")) = False Then GoTo @0x730  ' 保留標籤：unreachable_part
        global_0020.prop_03 = 1  ' @0x54a
        global_0020.prop_01 = 2  ' @0x55c
        local_00ce = global_0020.prop_03.prop_30  ' @0x56e
        If ((local_00ce = (0))) = False Then GoTo Label_05d0  ' 保留標籤：external_entry_into_body；@0x580
        global_00cc = ""  ' @0x590
        global_0020.prop_03 = (0)  ' @0x5a2
        global_0020.prop_03 = (0)  ' @0x5b4
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x5c6
        Label_05d0:  ' 保留標籤（結構化證據不足）
        local_00d2 = ((((local_00ba - local_00b6) / local_00ce) * 1440) * 2)  ' @0x5d0
        local_00d6 = ((((local_00bc - local_00b8) / local_00ce) * 1440) * 2)  ' @0x5f8
        If ((local_00ce > 499)) Then  ' @0x620
            local_00d2 = (local_00d2 * 10)  ' @0x632
            local_00d6 = (local_00d6 * 10)  ' @0x642
        End If
        If (((local_00d2 > (global_0020.prop_03.prop_05 - 720)) Or (local_00d6 > global_0020.prop_03.prop_06))) Then  ' @0x656
            local_00d2 = (global_0020.prop_03.prop_05 * 0.95#)  ' @0x68e
            local_00d6 = (global_0020.prop_03.prop_06 * 0.9#)  ' @0x6ae
        End If
        global_0020.prop_01 = local_00d2  ' @0x6d2
        global_0020.prop_01 = local_00d6  ' @0x6e4
        global_0020.prop_01 = (0)  ' @0x6f6
        global_0020.prop_01 = (0)  ' @0x708
        global_0020.prop_01 = -1  ' @0x71a
        GoTo Label_087a  ' 保留標籤：branch_semantics_unverified；@0x72c
        If ((var_seg11_00cc = "blankout")) = False Then GoTo Label_087a  ' 保留標籤：unreachable_part
        local_00dc = CreateSolidBrush(RGB(255, 255, 255))  ' @0x750；間接呼叫 id2 模板命中 desc=0x2f8
        local_00e2 = Selectobject(global_0020.prop_03.prop_32, local_00dc)  ' @0x772；間接呼叫 id2 模板命中 desc=0x2c0
        local_00e8 = CreateRectRgn(local_00b6, local_00b8, local_00ba, local_00bc)  ' @0x79a；間接呼叫 id2 模板命中 desc=0x368
        local_00ee = paintRgn(global_0020.prop_03.prop_32, local_00e8)  ' @0x7c6；間接呼叫 id2 模板命中 desc=0x330
        local_00ee = Timer()  ' @0x7ee
        local_00ee = Selectobject(global_0020.prop_03.prop_32, local_00e2)  ' @0x7f8；間接呼叫 id2 模板命中 desc=0x2c0
        local_00ee = deleteobject(local_00dc)  ' @0x820；間接呼叫 id2 模板命中 desc=0x410
        local_00ee = deleteobject(local_00e8)  ' @0x83a；間接呼叫 id2 模板命中 desc=0x410
        global_0020.prop_03.method_4()  ' @0x854
        Label_087a:  ' 保留標籤（結構化證據不足）
        global_00cc = ""  ' @0x87a
        global_0020.prop_03 = (0)  ' @0x88c
        global_0020.prop_03 = (0)  ' @0x89e
        If ((Err <> 0)) Then  ' @0x8b8
            MsgBox (Error$(Err) & " (Select Sub)"), 0, -1  ' @0x8c4
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub ImageMan2_DragDrop(Source As Object, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:ImageMan（推定），index 2）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_00f6 = ((local_00f6.prop_07 + local_00f8) - var_seg11_001a)  ' @0x900
    local_00f6 = ((local_00f6.prop_08 + local_00fa) - var_seg11_001c)  ' @0x922
    var_seg11_001a = 0  ' @0x944
    var_seg11_001c = 0  ' @0x94c
End Sub

Sub ImageMan2_DragOver(Source As Object, ByVal X As Single, ByVal Y As Single, ByVal State As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:ImageMan（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((var_seg11_001a = 0)) Then  ' @0x95c
        var_seg11_001a = local_0100
    End If
    If ((var_seg11_001c = 0)) Then  ' @0x974
        var_seg11_001c = local_0102
    End If
End Sub

Sub mnu10_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x994
    var_seg11_006a.prop_04 = (0)  ' @0x99a
    var_seg11_0070.prop_04 = (0)  ' @0x9a8
    var_seg11_0076.prop_04 = (0)  ' @0x9b6
    var_seg11_007c.prop_04 = (0)  ' @0x9c4
    var_seg11_0082.prop_04 = (0)  ' @0x9d2
    var_seg11_0064.prop_04 = (0)  ' @0x9e0
    var_seg11_005e.prop_04 = (0)  ' @0x9ee
    var_seg11_0088.prop_04 = (0)  ' @0x9fc
    var_seg11_008e.prop_04 = (0)  ' @0xa0a
    var_seg11_0058.prop_04 = (0)  ' @0xa18
    var_seg11_0108.prop_04 = (0)  ' @0xa26
    var_seg11_006a.prop_04 = -1  ' @0xa34
    var_seg11_0094.prop_48 = (0)  ' @0xa42
    var_seg11_0094.prop_23 = (10# * var_seg11_010c)  ' @0xa50
    global_0038 = 10  ' @0xa64
    var_seg11_0094.method_4()  ' @0xa6c
End Sub

Sub mnu150_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xa92
    var_seg11_006a.prop_04 = (0)  ' @0xa98
    var_seg11_0070.prop_04 = (0)  ' @0xaa6
    var_seg11_0076.prop_04 = (0)  ' @0xab4
    var_seg11_007c.prop_04 = (0)  ' @0xac2
    var_seg11_0082.prop_04 = (0)  ' @0xad0
    var_seg11_0064.prop_04 = (0)  ' @0xade
    var_seg11_005e.prop_04 = (0)  ' @0xaec
    var_seg11_0088.prop_04 = (0)  ' @0xafa
    var_seg11_008e.prop_04 = (0)  ' @0xb08
    var_seg11_0058.prop_04 = (0)  ' @0xb16
    var_seg11_0108.prop_04 = (0)  ' @0xb24
    var_seg11_0082.prop_04 = -1  ' @0xb32
    var_seg11_0094.prop_48 = (0)  ' @0xb40
    var_seg11_0094.prop_23 = (150 * var_seg11_010c)  ' @0xb4e
    global_0038 = 150  ' @0xb66
    var_seg11_0094.method_4()  ' @0xb70
End Sub

Sub mnu180deg_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xb96
    var_seg11_0094.prop_42 = 180  ' @0xb9c
    var_seg11_0094.prop_23 = (global_0038 * var_seg11_010c)  ' @0xbac
    var_seg11_0094.method_4()  ' @0xbc4
End Sub

Sub mnu200_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xbea
    var_seg11_006a.prop_04 = (0)  ' @0xbf0
    var_seg11_0070.prop_04 = (0)  ' @0xbfe
    var_seg11_0076.prop_04 = (0)  ' @0xc0c
    var_seg11_007c.prop_04 = (0)  ' @0xc1a
    var_seg11_0082.prop_04 = (0)  ' @0xc28
    var_seg11_0064.prop_04 = (0)  ' @0xc36
    var_seg11_005e.prop_04 = (0)  ' @0xc44
    var_seg11_0088.prop_04 = (0)  ' @0xc52
    var_seg11_008e.prop_04 = (0)  ' @0xc60
    var_seg11_0058.prop_04 = (0)  ' @0xc6e
    var_seg11_0108.prop_04 = (0)  ' @0xc7c
    var_seg11_0064.prop_04 = -1  ' @0xc8a
    var_seg11_0094.prop_48 = (0)  ' @0xc98
    var_seg11_0094.prop_23 = (200 * var_seg11_010c)  ' @0xca6
    global_0038 = 200  ' @0xcbe
    var_seg11_0094.method_4()  ' @0xcc8
End Sub

Sub mnu25_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xcee
    var_seg11_006a.prop_04 = (0)  ' @0xcf4
    var_seg11_0070.prop_04 = (0)  ' @0xd02
    var_seg11_0076.prop_04 = (0)  ' @0xd10
    var_seg11_007c.prop_04 = (0)  ' @0xd1e
    var_seg11_0082.prop_04 = (0)  ' @0xd2c
    var_seg11_0064.prop_04 = (0)  ' @0xd3a
    var_seg11_005e.prop_04 = (0)  ' @0xd48
    var_seg11_0088.prop_04 = (0)  ' @0xd56
    var_seg11_008e.prop_04 = (0)  ' @0xd64
    var_seg11_0058.prop_04 = (0)  ' @0xd72
    var_seg11_0108.prop_04 = (0)  ' @0xd80
    var_seg11_0070.prop_04 = -1  ' @0xd8e
    var_seg11_0094.prop_48 = (0)  ' @0xd9c
    var_seg11_0094.prop_23 = (25 * var_seg11_010c)  ' @0xdaa
    global_0038 = 25  ' @0xdc2
    var_seg11_0094.method_4()  ' @0xdcc
End Sub

Sub mnu270deg_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xdf2
    var_seg11_0094.prop_42 = 270  ' @0xdf8
    var_seg11_0094.prop_23 = (global_0038 * var_seg11_010c)  ' @0xe08
    var_seg11_0094.method_4()  ' @0xe20
End Sub

Sub mnu300_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xe46
    var_seg11_006a.prop_04 = (0)  ' @0xe4c
    var_seg11_0070.prop_04 = (0)  ' @0xe5a
    var_seg11_0076.prop_04 = (0)  ' @0xe68
    var_seg11_007c.prop_04 = (0)  ' @0xe76
    var_seg11_0082.prop_04 = (0)  ' @0xe84
    var_seg11_0064.prop_04 = (0)  ' @0xe92
    var_seg11_005e.prop_04 = (0)  ' @0xea0
    var_seg11_0088.prop_04 = (0)  ' @0xeae
    var_seg11_008e.prop_04 = (0)  ' @0xebc
    var_seg11_0058.prop_04 = (0)  ' @0xeca
    var_seg11_0108.prop_04 = (0)  ' @0xed8
    var_seg11_005e.prop_04 = -1  ' @0xee6
    var_seg11_0094.prop_48 = (0)  ' @0xef4
    var_seg11_0094.prop_23 = (300 * var_seg11_010c)  ' @0xf02
    global_0038 = 300  ' @0xf1a
    var_seg11_0094.method_4()  ' @0xf24
End Sub

Sub mnu400_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xf4a
    var_seg11_006a.prop_04 = (0)  ' @0xf50
    var_seg11_0070.prop_04 = (0)  ' @0xf5e
    var_seg11_0076.prop_04 = (0)  ' @0xf6c
    var_seg11_007c.prop_04 = (0)  ' @0xf7a
    var_seg11_0082.prop_04 = (0)  ' @0xf88
    var_seg11_0064.prop_04 = (0)  ' @0xf96
    var_seg11_005e.prop_04 = (0)  ' @0xfa4
    var_seg11_0088.prop_04 = (0)  ' @0xfb2
    var_seg11_008e.prop_04 = (0)  ' @0xfc0
    var_seg11_0058.prop_04 = (0)  ' @0xfce
    var_seg11_0108.prop_04 = (0)  ' @0xfdc
    var_seg11_0088.prop_04 = -1  ' @0xfea
    var_seg11_0094.prop_48 = (0)  ' @0xff8
    var_seg11_0094.prop_23 = (400 * var_seg11_010c)  ' @0x1006
    global_0038 = 400  ' @0x101e
    var_seg11_0094.method_4()  ' @0x1028
End Sub

Sub mnu50_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x104e
    var_seg11_006a.prop_04 = (0)  ' @0x1054
    var_seg11_0070.prop_04 = (0)  ' @0x1062
    var_seg11_0076.prop_04 = (0)  ' @0x1070
    var_seg11_007c.prop_04 = (0)  ' @0x107e
    var_seg11_0082.prop_04 = (0)  ' @0x108c
    var_seg11_0064.prop_04 = (0)  ' @0x109a
    var_seg11_005e.prop_04 = (0)  ' @0x10a8
    var_seg11_0088.prop_04 = (0)  ' @0x10b6
    var_seg11_008e.prop_04 = (0)  ' @0x10c4
    var_seg11_0058.prop_04 = (0)  ' @0x10d2
    var_seg11_0108.prop_04 = (0)  ' @0x10e0
    var_seg11_0076.prop_04 = -1  ' @0x10ee
    var_seg11_0094.prop_48 = (0)  ' @0x10fc
    var_seg11_0094.prop_23 = (50 * var_seg11_010c)  ' @0x110a
    global_0038 = 50  ' @0x1122
    var_seg11_0094.method_4()  ' @0x112c
End Sub

Sub mnu500_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1152
    var_seg11_006a.prop_04 = (0)  ' @0x1158
    var_seg11_0070.prop_04 = (0)  ' @0x1166
    var_seg11_0076.prop_04 = (0)  ' @0x1174
    var_seg11_007c.prop_04 = (0)  ' @0x1182
    var_seg11_0082.prop_04 = (0)  ' @0x1190
    var_seg11_0064.prop_04 = (0)  ' @0x119e
    var_seg11_005e.prop_04 = (0)  ' @0x11ac
    var_seg11_0088.prop_04 = (0)  ' @0x11ba
    var_seg11_008e.prop_04 = (0)  ' @0x11c8
    var_seg11_0058.prop_04 = (0)  ' @0x11d6
    var_seg11_0108.prop_04 = (0)  ' @0x11e4
    var_seg11_008e.prop_04 = -1  ' @0x11f2
    var_seg11_0094.prop_48 = (0)  ' @0x1200
    var_seg11_0094.prop_23 = (500 * var_seg11_010c)  ' @0x120e
    global_0038 = 500  ' @0x1226
    var_seg11_0094.method_4()  ' @0x1230
End Sub

Sub mnu75_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1256
    var_seg11_006a.prop_04 = (0)  ' @0x125c
    var_seg11_0070.prop_04 = (0)  ' @0x126a
    var_seg11_0076.prop_04 = (0)  ' @0x1278
    var_seg11_007c.prop_04 = (0)  ' @0x1286
    var_seg11_0082.prop_04 = (0)  ' @0x1294
    var_seg11_0064.prop_04 = (0)  ' @0x12a2
    var_seg11_005e.prop_04 = (0)  ' @0x12b0
    var_seg11_0088.prop_04 = (0)  ' @0x12be
    var_seg11_008e.prop_04 = (0)  ' @0x12cc
    var_seg11_0058.prop_04 = (0)  ' @0x12da
    var_seg11_0108.prop_04 = (0)  ' @0x12e8
    var_seg11_007c.prop_04 = -1  ' @0x12f6
    var_seg11_0094.prop_48 = (0)  ' @0x1304
    var_seg11_0094.prop_23 = (75 * var_seg11_010c)  ' @0x1312
    global_0038 = 75  ' @0x132a
    var_seg11_0094.method_4()  ' @0x1334
End Sub

Sub mnu90deg_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x135a
    var_seg11_0094.prop_42 = 90  ' @0x1360
    var_seg11_0094.prop_23 = (global_0038 * var_seg11_010c)  ' @0x1370
    var_seg11_0094.method_4()  ' @0x1388
End Sub

Sub mnuAbout_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{F1}", 0  ' @0x13ae
End Sub

Sub mnuActualSize_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x13ca
    var_seg11_006a.prop_04 = (0)  ' @0x13d0
    var_seg11_0070.prop_04 = (0)  ' @0x13de
    var_seg11_0076.prop_04 = (0)  ' @0x13ec
    var_seg11_007c.prop_04 = (0)  ' @0x13fa
    var_seg11_0082.prop_04 = (0)  ' @0x1408
    var_seg11_0064.prop_04 = (0)  ' @0x1416
    var_seg11_005e.prop_04 = (0)  ' @0x1424
    var_seg11_0088.prop_04 = (0)  ' @0x1432
    var_seg11_008e.prop_04 = (0)  ' @0x1440
    var_seg11_0108.prop_04 = (0)  ' @0x144e
    var_seg11_0058.prop_04 = -1  ' @0x145c
    var_seg11_0094.prop_48 = (0)  ' @0x146a
    var_seg11_0094.prop_23 = (100 * var_seg11_010c)  ' @0x1478
    global_0038 = 100  ' @0x1490
    var_seg11_0094.method_4()  ' @0x149a
End Sub

Sub mnuArrange_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0054.method_14(var_seg11_010e)  ' @0x14c0
End Sub

Sub mnuArrangePage_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0112.method_15()  ' @0x14ea；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuAutoZoom_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x1748  ' @0x1514
    If ((((var_seg11_00c8 - var_seg11_00c4) < 10#) And ((var_seg11_00ca - var_seg11_00c6) < 10#))) Then  ' @0x151a
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        global_0020.prop_03 = var_seg11_00c4  ' @0x154c
        global_0020.prop_03 = var_seg11_00c6  ' @0x1560
        global_0020.prop_03 = var_seg11_00c8  ' @0x1574
        global_0020.prop_03 = var_seg11_00ca  ' @0x1588
        global_0020.prop_03 = 1  ' @0x159c
        global_0020.prop_01 = 2  ' @0x15ae
        local_0114 = global_0020.prop_03.prop_30  ' @0x15c0
        If ((local_0114 = (0))) Then  ' @0x15d2
            GoTo Label_end  ' 空 Then 本體（原 GoTo join）
        Else
            local_0118 = ((((var_seg11_00c8 - var_seg11_00c4) / local_0114) * 1440) * 2)  ' @0x15ec
            local_011c = ((((var_seg11_00ca - var_seg11_00c6) / local_0114) * 1440) * 2)  ' @0x1614
            If ((local_0114 > 499)) Then  ' @0x163c
                local_0118 = (local_0118 * 10)  ' @0x164e
                local_011c = (local_011c * 10)  ' @0x165e
            End If
            If (((local_0118 > (global_0020.prop_03.prop_05 - 720)) Or (local_011c > global_0020.prop_03.prop_06))) Then  ' @0x1672
                local_0118 = (global_0020.prop_03.prop_05 * 0.95#)  ' @0x16aa
                local_011c = (global_0020.prop_03.prop_06 * 0.9#)  ' @0x16ca
            End If
            global_0020.prop_01 = local_0118  ' @0x16ee
            global_0020.prop_01 = local_011c  ' @0x1700
            global_0020.prop_01 = (0)  ' @0x1712
            global_0020.prop_01 = (0)  ' @0x1724
            global_0020.prop_01 = -1  ' @0x1736
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub mnuBlankout_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00cc = "blankout"  ' @0x175e
    global_0020.prop_03 = -1  ' @0x1778
    global_0020.prop_03 = 2  ' @0x178a
End Sub

Sub mnuBorowsePrior_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x198a  ' @0x17a4
    var_seg11_0122.prop_05 = -1  ' @0x17aa
    local_0128 = Right$(var_seg11_0126, 4)  ' @0x17b8
    local_012c = Left$(var_seg11_0126, (Len(var_seg11_0126) - 4))  ' @0x17ca
    local_0132 = seg4_Proc2(local_012c, (-1))  ' @0x17e8；間接呼叫 id2 模板命中 desc=0x598
    If ((local_0132 = "error")) Then  ' @0x180a
        MsgBox "File not found", 0, -1  ' @0x1826
    Else
        On Error GoTo @0xfffe  ' @0x1850
        local_0136 = Dir$((local_0132 & local_0128))  ' @0x1856
        If ((Err <> 0)) Then  ' @0x186c
            Beep  ' @0x1878
        Else
            Err = 0  ' @0x1886
            global_0020.prop_03 = (local_0132 & local_0128)  ' @0x188c
            If ((global_0020.prop_03.prop_39 <> (0))) Then  ' @0x18a4
                Beep  ' @0x18bc
            Else
                global_0020.prop_03 = (0)  ' @0x18ca
                Call seg4_Proc3()  ' @0x18dc
                global_0020.prop_03 = (global_0038 * var_seg11_010c)  ' @0x18e4
                global_0020.prop_01 = (0)  ' @0x1900
                global_0020.prop_03.method_4()  ' @0x1912
                local_0136 = Timer()  ' @0x1934
                global_0020.prop_00 = ((local_0132 & local_0128) & var_seg11_013a)  ' @0x193e
                var_seg11_0126 = global_0020.prop_03.prop_17  ' @0x1958
                global_0020.prop_03 = ""  ' @0x196c
                Err = 0  ' @0x1986
                If ((Err <> 0)) Then  ' @0x1992
                    MsgBox Error$(Err), 0, -1  ' @0x199e
                End If
            End If
        End If
    End If
End Sub

Sub mnuBrowseNext_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg5_Proc2()  ' @0x19c0
End Sub

Sub mnuCascade_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0054.method_14(var_seg11_013c)  ' @0x19d0
End Sub

Sub mnuclear_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x19fa
    For var_seg11_013e = (0) To UBound(var_seg11_0144)  ' @0x1a00
        var_seg11_0144(local_013e).method_vt30()  ' @0x1a1a；vtable offset 0x30 method，名稱未定
    Next var_seg11_013e  ' @0x1a2a
    global_014c.method_vt30()  ' @0x1a36；vtable offset 0x30 method，名稱未定
    local_014e = Timer()  ' @0x1a3e
    local_0154 = seg4_Proc1()  ' @0x1a48；間接呼叫 id2 模板命中 desc=0x560
    Set var_seg11_0020 = var_seg11_0144(local_0154)  ' @0x1a58
    global_0020.prop_2f = local_0154  ' @0x1a6c
    Call seg4_Proc3()  ' @0x1a7a
End Sub

Sub mnuClose_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1a8a
    If ((Me.prop_01.prop_07 = -1)) Then  ' @0x1a90
        Me.prop_01 = (0)  ' @0x1aa6
    Else
        Me.method_vt30()  ' @0x1abc；vtable offset 0x30 method，名稱未定
    End If
End Sub

Sub mnuCopy_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1ace
    global_00cc = "copy"  ' @0x1ad4
    global_0020.prop_03 = -1  ' @0x1aea
    global_0020.prop_03 = 2  ' @0x1afc
End Sub

Sub mnuDatabase_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_015a.method_15()  ' @0x1b16；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuDisksub_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_015e.method_15()  ' @0x1b40；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuEdit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_0020.prop_03.prop_49 = 1)) Then  ' @0x1b6a
        var_seg11_0162.prop_05 = (0)  ' @0x1b82
    Else
        var_seg11_0162.prop_05 = -1  ' @0x1b96
    End If
End Sub

Sub mnuExit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
End Sub

Sub mnuFile_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1bbc
    var_seg11_0168.prop_05 = (0)  ' @0x1bc2
    If ((global_0020.prop_03.prop_43 > 1)) Then  ' @0x1bd0
        var_seg11_0168.prop_05 = -1  ' @0x1be8
    End If
End Sub

Sub mnufirstpg_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1c02
    global_0020.prop_03 = (0)  ' @0x1c08
    Call seg4_Proc3()  ' @0x1c1a
    global_0020.prop_03 = (global_0038 * var_seg11_010c)  ' @0x1c22
    global_0020.prop_03.method_4()  ' @0x1c3e
    local_016c = Timer()  ' @0x1c60
    global_0020.prop_00 = (Left$(global_0020.prop_00, (InStr(global_0020.prop_00, "Page") - 1)) & var_seg11_013a)  ' @0x1c6a
End Sub

Sub mnuFit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1cb4
    var_seg11_006a.prop_04 = (0)  ' @0x1cba
    var_seg11_0070.prop_04 = (0)  ' @0x1cc8
    var_seg11_0076.prop_04 = (0)  ' @0x1cd6
    var_seg11_007c.prop_04 = (0)  ' @0x1ce4
    var_seg11_0082.prop_04 = (0)  ' @0x1cf2
    var_seg11_0064.prop_04 = (0)  ' @0x1d00
    var_seg11_005e.prop_04 = (0)  ' @0x1d0e
    var_seg11_0088.prop_04 = (0)  ' @0x1d1c
    var_seg11_008e.prop_04 = (0)  ' @0x1d2a
    var_seg11_0058.prop_04 = (0)  ' @0x1d38
    var_seg11_0108.prop_04 = -1  ' @0x1d46
    var_seg11_0094.prop_48 = 1  ' @0x1d54
    var_seg11_0094.method_4()  ' @0x1d62
End Sub

Sub mnuGlobalFormat_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0172.method_15()  ' @0x1d88；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuIndexform_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0176.method_15()  ' @0x1db2；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuinvert_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg11_017a.field_011c = 0  ' @0x1ddc
    var_seg11_017a.field_0124 = 0  ' @0x1de8
    var_seg11_017a.field_012c = 30000  ' @0x1df4
    var_seg11_017a.field_0134 = 30000  ' @0x1e02
    Call invertrect(var_seg11_0094.prop_32, var_seg11_017a)  ' @0x1e10
    var_seg11_0094.prop_23 = (global_0038 * var_seg11_010c)  ' @0x1e2a
    var_seg11_0094.method_4()  ' @0x1e42
    If ((var_seg11_017e.prop_04 = (0))) Then  ' @0x1e60
        var_seg11_017e.prop_04 = -1  ' @0x1e74
    Else
        var_seg11_017e.prop_04 = (0)  ' @0x1e88
    End If
End Sub

Sub mnulastpg_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1ea2
    global_0020.prop_03 = (global_0020.prop_03.prop_43 - 1)  ' @0x1ea8
    Call seg4_Proc3()  ' @0x1ec8
    global_0020.prop_03 = (global_0038 * var_seg11_010c)  ' @0x1ed0
    global_0020.prop_03.method_4()  ' @0x1eec
    local_0182 = Timer()  ' @0x1f0e
    global_0020.prop_00 = (Left$(global_0020.prop_00, (InStr(global_0020.prop_00, "Page") - 1)) & var_seg11_013a)  ' @0x1f18
End Sub

Sub mnuNew_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0186 = seg4_Proc1()  ' @0x1f62；間接呼叫 id2 模板命中 desc=0x560
    Set var_seg11_0020 = var_seg11_0144(local_0186)  ' @0x1f72
    global_0020.prop_2f = local_0186  ' @0x1f86
    Call seg4_Proc3()  ' @0x1f94
    global_0020.prop_03 = (global_0038 * var_seg11_010c)  ' @0x1f9c
    global_0020.prop_03 = ""  ' @0x1fb8
    global_0020.prop_03.method_4()  ' @0x1fd2
    local_018a = Timer()  ' @0x1ff4
    global_0020.prop_00 = "New"  ' @0x1ffe
    global_0020.prop_06 = -1  ' @0x2016
End Sub

Sub mnunextpg_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x2030
    global_0020.prop_03 = (global_0020.prop_03.prop_44 + 1)  ' @0x2036
    Call seg4_Proc3()  ' @0x2056
    global_0020.prop_03 = (global_0038 * var_seg11_010c)  ' @0x205e
    global_0020.prop_03.method_4()  ' @0x207a
    local_018e = Timer()  ' @0x209c
    global_0020.prop_00 = (Left$(global_0020.prop_00, (InStr(global_0020.prop_00, "Page") - 1)) & var_seg11_013a)  ' @0x20a6
End Sub

Sub mnuOpen_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg5_Proc4()  ' @0x20f0
End Sub

Sub mnuOpenNextQ_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg5_Proc3()  ' @0x2100
End Sub

Sub mnuOpenPriorQ_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x2198  ' @0x2110
    If ((global_0194.prop_06.prop_1b > 1)) Then  ' @0x2116
        global_0194.prop_06 = (global_0194.prop_06.prop_1b - 1)  ' @0x212e
        local_0198 = seg4_Proc5(global_0194.prop_06.prop_1b, global_0194.prop_06.prop_1c)  ' @0x214e；間接呼叫 id2 模板命中 desc=0x640
        var_seg11_0122.prop_05 = -1  ' @0x2178
    Else
        Beep  ' @0x218c
    End If
    Err = 0  ' @0x2194
    If ((Err <> 0)) Then  ' @0x21a0
        Beep  ' @0x21ac
    End If
End Sub

Sub mnuPaste_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x21c2
    var_seg11_0094.prop_38 = 2  ' @0x21c8
    var_seg11_0094.prop_23 = (global_0038 * var_seg11_010c)  ' @0x21d6
    var_seg11_0094.method_4()  ' @0x21ee
    local_019c = Timer()  ' @0x220c
    If ((Err = 0)) Then  ' @0x2216
        global_0020.prop_00 = "Clipboard"  ' @0x2222
    End If
End Sub

Sub mnuprevpg_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x224c
    global_0020.prop_03 = (global_0020.prop_03.prop_44 - 1)  ' @0x2252
    Call seg4_Proc3()  ' @0x2272
    global_0020.prop_03 = (global_0038 * var_seg11_010c)  ' @0x227a
    global_0020.prop_03.method_4()  ' @0x2296
    local_01a0 = Timer()  ' @0x22b8
    global_0020.prop_00 = (Left$(global_0020.prop_00, (InStr(global_0020.prop_00, "Page") - 1)) & var_seg11_013a)  ' @0x22c2
End Sub

Sub mnuPrint_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_01a6.method_15()  ' @0x230c；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuQuerysub_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0194.method_15()  ' @0x2336；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuResetSize_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_003a = global_0020.prop_07  ' @0x2360
    global_0042 = global_0020.prop_08  ' @0x2370
End Sub

Sub mnuSaveAs_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_01aa.method_15()  ' @0x2388；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuSelectPg_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x23b2
    local_01ac = global_0020.prop_03.prop_43  ' @0x23b8
    If ((local_01ac > 24)) Then  ' @0x23ca
        local_01ac = InputBox(("Enter page number 1 to " & local_01ac), -1, -1)  ' @0x23dc
        global_0020.prop_03 = (local_01ac - 1)  ' @0x241a
        Call seg4_Proc3()  ' @0x2432
        global_0020.prop_03 = (global_0038 * var_seg11_010c)  ' @0x243a
        global_0020.prop_03.method_4()  ' @0x2456
        local_01b0 = Timer()  ' @0x2478
        global_0020.prop_00 = (Left$(global_0020.prop_00, (InStr(global_0020.prop_00, "Page") - 1)) & var_seg11_013a)  ' @0x2482
    Else
        var_seg11_01b6.method_12()  ' @0x24ca；method_12 推定 Clear（Tier B 名稱）
        var_seg11_01b6.method_2("(none)")  ' @0x24e8；method_2 推定 AddItem（Tier B 名稱）
        For var_seg11_01ba = 1 To local_01ac  ' @0x251a
            var_seg11_01b6.method_2(("Page " & local_01ba))  ' @0x252e；method_2 推定 AddItem（Tier B 名稱）
        Next var_seg11_01ba  ' @0x2568
        var_seg11_01b6.prop_09 = -1  ' @0x2574
    End If
End Sub

Sub mnuStretch_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg11_0094.prop_48 = 2  ' @0x258e
    var_seg11_0094.method_4()  ' @0x259c
End Sub

Sub mnuTile_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0054.method_14(var_seg11_01be)  ' @0x25c2
End Sub

Sub mnuView_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg11_0108.prop_04 = (0)  ' @0x25ec
    var_seg11_01c4.prop_04 = (0)  ' @0x25fa
    If ((global_0020.prop_03.prop_49 = 1)) Then  ' @0x2608
        var_seg11_01ca.prop_05 = (0)  ' @0x2620
    Else
        var_seg11_01ca.prop_05 = -1  ' @0x2634
    End If
    If ((var_seg11_0094.prop_48 = 1)) = False Then GoTo @0x266c  ' 保留標籤：target_mid_stmt；@0x2646
    var_seg11_0108.prop_04 = -1  ' @0x265a
    GoTo Label_2692  ' 保留標籤：branch_semantics_unverified；@0x2668
    If ((var_seg11_0094.prop_48 = 2)) = False Then GoTo Label_2692  ' 保留標籤：unreachable_part
    var_seg11_01c4.prop_04 = -1  ' @0x2680
    Label_2692:  ' 保留標籤（結構化證據不足）
    If ((var_seg11_0094.prop_49 = 1)) Then  ' @0x2692
        var_seg11_01d0.prop_05 = (0)  ' @0x26a6
        var_seg11_017e.prop_05 = (0)  ' @0x26b4
    Else
        var_seg11_01d0.prop_05 = -1  ' @0x26c8
        var_seg11_017e.prop_05 = -1  ' @0x26d6
    End If
    If ((global_0020.prop_03.prop_43 > 1)) Then  ' @0x26e8
        If ((global_0020.prop_03.prop_44 <> (0))) Then  ' @0x2700
            var_seg11_01d6.prop_05 = -1  ' @0x2718
            var_seg11_01dc.prop_05 = -1  ' @0x2726
        Else
            var_seg11_01d6.prop_05 = (0)  ' @0x273a
            var_seg11_01dc.prop_05 = (0)  ' @0x2748
        End If
        If (((global_0020.prop_03.prop_44 + 1) <> global_0020.prop_03.prop_43)) Then  ' @0x275a
            var_seg11_01e2.prop_05 = -1  ' @0x2782
            var_seg11_01e8.prop_05 = -1  ' @0x2790
        Else
            var_seg11_01e2.prop_05 = (0)  ' @0x27a4
            var_seg11_01e8.prop_05 = (0)  ' @0x27b2
        End If
        var_seg11_01ee.prop_05 = -1  ' @0x27c4
    Else
        var_seg11_01d6.prop_05 = (0)  ' @0x27d8
        var_seg11_01e2.prop_05 = (0)  ' @0x27e6
        var_seg11_01e8.prop_05 = (0)  ' @0x27f4
        var_seg11_01dc.prop_05 = (0)  ' @0x2802
        var_seg11_01ee.prop_05 = (0)  ' @0x2810
    End If
    If ((global_0020.prop_01.prop_07 = -1)) Then  ' @0x2822
        var_seg11_01ca.prop_04 = -1  ' @0x283a
    Else
        var_seg11_01ca.prop_04 = (0)  ' @0x284e
    End If
End Sub

Sub mnuZoomin_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x2868
    global_00cc = "zoom"  ' @0x286e
    global_0020.prop_03 = -1  ' @0x2884
    global_0020.prop_03 = 2  ' @0x2896
End Sub

Sub Pagelist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x28b0
    If ((var_seg11_01b6.prop_13 = (0))) Then  ' @0x28b6
        var_seg11_01b6.prop_09 = (0)  ' @0x28ca
    Else
        global_0020.prop_03 = (var_seg11_01b6.prop_13 - 1)  ' @0x28e2
        Call seg4_Proc3()  ' @0x28fe
        global_0020.prop_03 = (global_0038 * var_seg11_010c)  ' @0x2906
        global_0020.prop_03.method_4()  ' @0x2922
        local_01f2 = Timer()  ' @0x2944
        global_0020.prop_00 = (Left$(global_0020.prop_00, (InStr(global_0020.prop_00, "Page") - 1)) & var_seg11_013a)  ' @0x294e
        var_seg11_01b6.prop_09 = (0)  ' @0x2990
    End If
End Sub

