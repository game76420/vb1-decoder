VERSION 2.00
Begin Form MDIForm1
   Caption         =   "Docuthek "
   ClientHeight    =   6630
   ClientLeft      =   3750
   ClientTop       =   4530
   ClientWidth     =   9600
   Height          =   6630
   Icon            =   MDIForm1.FRX:0000
   Left            =   3750
   LinkTopic       =   "MDIForm1"
   Tag             =   "Master"
   Top             =   4530
   Width           =   9600
   WindowState     =   2
   Begin PictureBox Imagetoolbar
      Align           =   1
      BackColor       =   &H00C0C0C0&
      Height          =   2895
      Left            =   0
      ScaleMode       =   1
      TabIndex        =   1
      Top             =   0
      Width           =   9600
      Begin Timer Timer1
         Interval        =   720
         Left            =   8520
         Top             =   1080
      End
      Begin CommonDialog dialogcontrol
         Height          =   30
         Left            =   11520
         Top             =   -60
         Width           =   30
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   47
         Left            =   6240
         Picture         =   MDIForm1.FRX:0302
         Top             =   960
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   27
         Left            =   6240
         Picture         =   MDIForm1.FRX:0484
         Top             =   600
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   7
         Left            =   2580
         Picture         =   MDIForm1.FRX:0606
         Top             =   30
         Visible         =   0   'False
         Width           =   360
      End
      Begin Label Diskdrivealert
         BackStyle       =   0
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         ForeColor       =   &H00000080&
         Height          =   315
         Left            =   6960
         TabIndex        =   5
         Top             =   60
         Width           =   2535
      End
      Begin Label Diskdrivebox
         BackStyle       =   0
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   12
         FontStrikethru  =   0
         FontUnderline   =   0
         ForeColor       =   &H00000080&
         Height          =   285
         Left            =   6600
         TabIndex        =   4
         Top             =   0
         Width           =   255
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   4
         Left            =   1500
         Picture         =   MDIForm1.FRX:0788
         Top             =   15
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   5
         Left            =   1860
         Picture         =   MDIForm1.FRX:090A
         Top             =   15
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   6
         Left            =   2220
         Picture         =   MDIForm1.FRX:0A8C
         Top             =   15
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   24
         Left            =   5160
         Picture         =   MDIForm1.FRX:0C0E
         Top             =   600
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   25
         Left            =   5520
         Picture         =   MDIForm1.FRX:0D90
         Top             =   600
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   26
         Left            =   5880
         Picture         =   MDIForm1.FRX:0F12
         Top             =   585
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   44
         Left            =   5160
         Picture         =   MDIForm1.FRX:1094
         Top             =   930
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   45
         Left            =   5520
         Picture         =   MDIForm1.FRX:1216
         Top             =   915
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   46
         Left            =   5880
         Picture         =   MDIForm1.FRX:1398
         Top             =   915
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   43
         Left            =   4800
         Picture         =   MDIForm1.FRX:151A
         Top             =   900
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   23
         Left            =   4800
         Picture         =   MDIForm1.FRX:169C
         Top             =   570
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   3
         Left            =   1140
         Picture         =   MDIForm1.FRX:181E
         Top             =   15
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   2
         Left            =   780
         Picture         =   MDIForm1.FRX:19A0
         Top             =   15
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   1
         Left            =   420
         Picture         =   MDIForm1.FRX:1B22
         Top             =   15
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   0
         Left            =   60
         Picture         =   MDIForm1.FRX:1CA4
         Top             =   15
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   20
         Left            =   3720
         Picture         =   MDIForm1.FRX:1E26
         Top             =   570
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   40
         Left            =   3720
         Picture         =   MDIForm1.FRX:1FA8
         Top             =   930
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   21
         Left            =   4080
         Picture         =   MDIForm1.FRX:212A
         Top             =   570
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   41
         Left            =   4080
         Picture         =   MDIForm1.FRX:22AC
         Top             =   900
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   22
         Left            =   4440
         Picture         =   MDIForm1.FRX:242E
         Top             =   570
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   42
         Left            =   4440
         Picture         =   MDIForm1.FRX:25B0
         Top             =   930
         Visible         =   0   'False
         Width           =   360
      End
      Begin Label helpbox
         BackColor       =   &H0080FFFF&
         BackStyle       =   0
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   210
         Left            =   3180
         TabIndex        =   2
         Top             =   90
         Width           =   1575
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   51
         Left            =   7500
         Picture         =   MDIForm1.FRX:2732
         Top             =   930
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   50
         Left            =   7140
         Picture         =   MDIForm1.FRX:28B4
         Top             =   930
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   49
         Left            =   6780
         Picture         =   MDIForm1.FRX:2A36
         Top             =   960
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   48
         Left            =   6420
         Picture         =   MDIForm1.FRX:2BB8
         Top             =   930
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   31
         Left            =   7500
         Picture         =   MDIForm1.FRX:2D3A
         Top             =   660
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   30
         Left            =   7140
         Picture         =   MDIForm1.FRX:2EBC
         Top             =   600
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   29
         Left            =   6780
         Picture         =   MDIForm1.FRX:303E
         Top             =   600
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   28
         Left            =   6420
         Picture         =   MDIForm1.FRX:31C0
         Top             =   600
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   11
         Left            =   6180
         Picture         =   MDIForm1.FRX:3342
         Top             =   15
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   10
         Left            =   5820
         Picture         =   MDIForm1.FRX:34C4
         Top             =   15
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   9
         Left            =   5460
         Picture         =   MDIForm1.FRX:3646
         Top             =   15
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Thebutton
         Height          =   330
         Index           =   8
         Left            =   5100
         Picture         =   MDIForm1.FRX:37C8
         Top             =   15
         Visible         =   0   'False
         Width           =   360
      End
   End
   Begin PictureBox Picture1
      Align           =   2
      BackColor       =   &H00C0C0C0&
      Height          =   270
      Left            =   0
      ScaleMode       =   1
      TabIndex        =   0
      Top             =   6360
      Width           =   9600
      Begin Label Commentbox
         BackStyle       =   0
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         Height          =   225
         Left            =   120
         TabIndex        =   3
         Top             =   30
         Width           =   9315
      End
   End
   Begin Menu mnu
      Caption         =   "&Menu"
      Begin Menu mnuDBSelection
         Caption         =   "&Database Selection"
         Shortcut        =   {F9}   ' [F9]
      End
      Begin Menu mnuEdit
         Caption         =   "&Data Edit and Indexing"
         Shortcut        =   {F12}   ' [F12]
      End
      Begin Menu mnuQuery
         Caption         =   "&Query"
         Shortcut        =   {F8}   ' [F8]
      End
      Begin Menu mnuImaging
         Caption         =   "&Imaging "
         Shortcut        =   ^{F1}   ' [Ctrl+F1]
      End
   End
   Begin Menu mnuDatabase
      Caption         =   "&Database"
      Begin Menu mnuDesign
         Caption         =   "&Design Database"
      End
   End
   Begin Menu mnuAbout
      Caption         =   "&About"
      Begin Menu mnuRegistration
         Caption         =   "&Registration, Copyright, License"
      End
   End
   Begin Menu mnuHelp
      Caption         =   "&Help"
      Begin Menu mnuonlineHelp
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
' [MDIForm1] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [MDIForm1] [event-tail] ff12 000000000000000000000000b90800000000000000000000 (raw, not a design property)
' [Imagetoolbar] [event-tail] ff19 0000000000000000000000000000000000000000000000000000000081080000000000000000 (raw, not a design property)
' [Imagetoolbar] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Timer1] [event-tail] ff1 910b (raw, not a design property)
' [dialogcontrol] [VBX class CommonDialog: requires the original .VBX; class name inferred from stream]
' [dialogcontrol] [event-tail] ff0  (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Diskdrivealert] [event-tail] ff0  (raw, not a design property)
' [Diskdrivebox] [event-tail] ff0  (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [helpbox] [event-tail] ff0  (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 e90a000000000000210b590b0000 (raw, not a design property)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Commentbox] [event-tail] ff0  (raw, not a design property)
' [mnu] [event-tail] ff0  (raw, not a design property)
' [mnu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuDBSelection] [event-tail] ff1 f108 (raw, not a design property)
' [mnuDBSelection] [structural] prop_8 = 35 (Shortcut code, encoded as Shortcut line below)
' [mnuEdit] [event-tail] ff1 6109 (raw, not a design property)
' [mnuEdit] [structural] prop_8 = 37 (Shortcut code, encoded as Shortcut line below)
' [mnuQuery] [event-tail] ff1 090a (raw, not a design property)
' [mnuQuery] [structural] prop_8 = 34 (Shortcut code, encoded as Shortcut line below)
' [mnuImaging] [event-tail] ff1 9909 (raw, not a design property)
' [mnuImaging] [structural] prop_8 = 38 (Shortcut code, encoded as Shortcut line below)
' [mnuDatabase] [event-tail] ff0  (raw, not a design property)
' [mnuDatabase] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuDesign] [event-tail] ff1 2909 (raw, not a design property)
' [mnuAbout] [event-tail] ff0  (raw, not a design property)
' [mnuAbout] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuRegistration] [event-tail] ff1 410a (raw, not a design property)
' [mnuHelp] [event-tail] ff0  (raw, not a design property)
' [mnuHelp] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuonlineHelp] [event-tail] ff1 d109 (raw, not a design property)
' [mnuTechInfo] [event-tail] ff1 b10a (raw, not a design property)
' [mnuSupport] [event-tail] ff1 790a (raw, not a design property)

Sub Imagetoolbar_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（PictureBox（推定），index 14）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg6_0024 = ""  ' @0x2
End Sub

Sub MDIForm1_Proc1()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_0028 = "Docuthek Document Imaging v1.5"  ' @0x1c
    global_002a = " (30-Nov-95)"  ' @0x4c
    global_002c = 59.0#  ' @0x6a
    global_002e = 3.5#  ' @0x7c
    global_0030 = "6507"  ' @0x8e
    global_0032 = "Site license is available for $290.00."  ' @0xa4
    global_0034 = "TIF"  ' @0xdc
    var_seg6_0038(current_flag, 1)  ' partial @0xf0；bare_array_fragment，降 partial（第十三輪 E）；bare 殘留未出現在下句渲染，降 partial（第十二輪 E）
    var_seg6_003e(current_flag, 1)  ' partial @0xfe；bare_array_fragment，降 partial（第十三輪 E）；bare 殘留未出現在下句渲染，降 partial（第十二輪 E）
    var_seg6_003e(1) = -1  ' @0x10c
    var_seg6_0044 = 1#  ' @0x118
    var_seg6_0046(0) = "tif"  ' @0x120
    var_seg6_0046(1) = "bmp"  ' @0x138
    var_seg6_0046(2) = "pcx"  ' @0x150
    var_seg6_0046(3) = "dcx"  ' @0x168
    var_seg6_0046(4) = "jpg"  ' @0x180
    var_seg6_0046(5) = "wpg"  ' @0x198
    var_seg6_0046(6) = "wmf"  ' @0x1b0
    var_seg6_0046(7) = "dib"  ' @0x1c8
    var_seg6_0046(8) = "rle"  ' @0x1e0
    var_seg6_0046(9) = "eps"  ' @0x1f8
    var_seg6_0046(10) = "gif"  ' @0x210
    var_seg6_0046(11) = "tga"  ' @0x228
    var_seg6_0046(12) = "img"  ' @0x242
    If ((Right$(global_004e.prop_02, 1) = "\")) Then  ' @0x25c
        global_0050 = global_004e.prop_02  ' @0x284
    Else
        global_0050 = (global_004e.prop_02 & "\")  ' @0x298
    End If
    global_004e.prop_01 = ((var_seg6_0050 & global_004e.prop_03) & ".hlp")  ' @0x2b8
    On Error GoTo @0xfffe  ' @0x2e2
    local_0052 = FreeFile()  ' @0x2e8
    Open (global_004e.prop_02 & "\Setup.ssu") For mode_1 As #local_0052  ' @0x2f2
    Input #file, var_seg6_0056  ' @0x320
    Input #file, var_seg6_0058  ' @0x334
    Close  ' @0x348
    var_seg6_005a = 0.4#  ' @0x34e
    global_005c = 1  ' @0x35e
    If ((Command$ = "cleared")) Then  ' @0x366
        global_005e = 999999  ' @0x384
    End If
    If ((var_seg6_005e = "")) Then  ' @0x396
        local_0060 = (global_004e.prop_02 & "\Docuthek.ini")  ' @0x3ae
        local_0052 = FreeFile()  ' @0x3d6
        Open local_0060 For mode_1 As #local_0052  ' @0x3e0
        Input #file, var_seg6_005e  ' @0x3f2
        Close  ' @0x406
    End If
    If ((var_seg6_005e = "")) Then  ' @0x410
        global_0066.method_15()  ' @0x428；method_15 推定 Show（Tier B 名稱）
    End If
    If (((var_seg6_005e <> "") And (var_seg6_005e <> "(Unregistered)"))) Then  ' @0x44e
        local_0068 = ""  ' @0x488
    Else
        global_005e = "(Unregistered)"  ' @0x4a0
        local_0068 = "(Unregistered)"  ' @0x4c0
    End If
    global_006e.prop_00 = ("DOCUTHEK  " & local_0068)  ' @0x4e4
    For var_seg6_0070 = 1 To 11  ' @0x50a
        If ((local_0070 <> 8)) Then  ' @0x520
            var_seg6_0076(local_0070).prop_03 = (var_seg6_0076((local_0070 - 1)).prop_03 + var_seg6_0076((local_0070 - 1)).prop_05)  ' @0x530
        End If
    Next var_seg6_0070  ' @0x56e
    var_seg6_007c.prop_08 = (var_seg6_0076((0)).prop_06 + 60)  ' @0x57a
End Sub

Sub mnuDBSelection_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0082.method_15()  ' @0x5a2；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuDesign_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x60c  ' @0x5cc
    local_0084 = (global_004e.prop_02 & "\Database.exe")  ' @0x5d2
    local_0088 = Shell(local_0084, 1)  ' @0x5fa
    If ((Err <> 0)) Then  ' @0x614
        MsgBox (UCase$(local_0084) & " cannot be loaded."), 0, -1  ' @0x620
    End If
End Sub

Sub mnuEdit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_008e.method_15()  ' @0x668；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuImaging_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0092.method_15()  ' @0x692；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuonlineHelp_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{f1}", 0  ' @0x6bc
End Sub

Sub mnuQuery_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0096.method_15()  ' @0x6d8；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuRegistration_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_009a.method_15()  ' @0x702；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuSupport_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_009e.method_15()  ' @0x72c；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuTechInfo_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_00a0 = ((((((("Application: " & var_seg6_0028) & " ") & var_seg6_002a) & Chr$(13)) & Chr$(10)) & "Registration ") & var_seg6_005e)  ' @0x756
    MsgBox local_00a0, 64, "TechInfo"  ' @0x7c0
End Sub

Sub Thebutton_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0x7e8
    var_seg6_0076(local_00a4).prop_02 = var_seg6_0076((local_00a4 + 20)).prop_02  ' @0x7ee
    local_00a6 = Timer()  ' @0x816
    If ((local_00a4 = 0)) = False Then GoTo @0x854  ' 保留標籤：target_mid_stmt；@0x820
    global_0082.method_15()  ' @0x82e；method_15 推定 Show（Tier B 名稱）
    GoTo Label_0b1c  ' 保留標籤：branch_semantics_unverified；@0x850
    If ((local_00a4 = 1)) = False Then GoTo @0x888  ' 保留標籤：unreachable_part
    global_008e.method_15()  ' @0x862；method_15 推定 Show（Tier B 名稱）
    GoTo Label_0b1c  ' 保留標籤：branch_semantics_unverified；@0x884
    If ((local_00a4 = 2)) = False Then GoTo @0x8bc  ' 保留標籤：unreachable_part
    global_0096.method_15()  ' @0x896；method_15 推定 Show（Tier B 名稱）
    GoTo Label_0b1c  ' 保留標籤：branch_semantics_unverified；@0x8b8
    If ((local_00a4 = 3)) = False Then GoTo @0x9de  ' 保留標籤：unreachable_part
    If ((global_00ac.prop_06.prop_2f = "Edit")) = False Then GoTo @0x91c  ' 保留標籤：target_mid_stmt；@0x8ca
    local_00a6 = seg4_Proc4(ctl_12(global_00ae))  ' @0x8ee；間接呼叫 id2 模板命中 desc=0x608
    GoTo Label_09da  ' 保留標籤：branch_semantics_unverified；@0x918
    If ((var_seg6_0076(6).prop_08 = -1)) = False Then GoTo Label_09b4  ' 保留標籤：unreachable_part
    If ((global_006e.prop_0d.prop_2f = "SQL")) Then  ' @0x936
        local_00a6 = seg4_Proc5(global_0096.prop_06.prop_1b, global_0096.prop_06.prop_1c)  ' @0x958；間接呼叫 id2 模板命中 desc=0x640
    Else
        global_0092.method_15()  ' @0x988；method_15 推定 Show（Tier B 名稱）
    End If
    GoTo Label_09da  ' 保留標籤：user_goto_or_exit_unknown；@0x9ae
    Label_09b4:  ' 保留標籤（結構化證據不足）
    global_0092.method_15()  ' @0x9b4；method_15 推定 Show（Tier B 名稱）
    Label_09da:  ' 保留標籤（結構化證據不足）
    GoTo Label_0b1c  ' 保留標籤：branch_semantics_unverified；@0x9da
    If ((local_00a4 = 4)) = False Then GoTo @0x9f8  ' 保留標籤：unreachable_part
    Call seg5_Proc4()  ' @0x9ec
    GoTo Label_0b1c  ' 保留標籤：branch_semantics_unverified；@0x9f4
    If ((local_00a4 = 5)) = False Then GoTo @0xa12  ' 保留標籤：unreachable_part
    Call seg5_Proc2()  ' @0xa06
    GoTo Label_0b1c  ' 保留標籤：branch_semantics_unverified；@0xa0e
    If ((local_00a4 = 6)) = False Then GoTo @0xa2c  ' 保留標籤：unreachable_part
    Call seg5_Proc3()  ' @0xa20
    GoTo Label_0b1c  ' 保留標籤：branch_semantics_unverified；@0xa28
    If ((local_00a4 = 7)) = False Then GoTo @0xa60  ' 保留標籤：unreachable_part
    global_00b6.method_15()  ' @0xa3a；method_15 推定 Show（Tier B 名稱）
    GoTo Label_0b1c  ' 保留標籤：branch_semantics_unverified；@0xa5c
    If ((local_00a4 = 8)) = False Then GoTo @0xa84  ' 保留標籤：unreachable_part
    global_00ba.prop_03 = (0)  ' @0xa6e
    GoTo Label_0b1c  ' 保留標籤：branch_semantics_unverified；@0xa80
    If ((local_00a4 = 9)) = False Then GoTo @0xab6  ' 保留標籤：unreachable_part
    global_00ba.prop_03 = (global_00ba.prop_03.prop_44 - 1)  ' @0xa92
    GoTo Label_0b1c  ' 保留標籤：branch_semantics_unverified；@0xab2
    If ((local_00a4 = 10)) = False Then GoTo @0xae8  ' 保留標籤：unreachable_part
    global_00ba.prop_03 = (global_00ba.prop_03.prop_44 + 1)  ' @0xac4
    GoTo Label_0b1c  ' 保留標籤：branch_semantics_unverified；@0xae4
    If ((local_00a4 = 11)) = False Then GoTo Label_0b1c  ' 保留標籤：unreachable_part
    global_00ba.prop_03 = (global_00ba.prop_03.prop_43 - 1)  ' @0xaf8
    Label_0b1c:  ' 保留標籤（結構化證據不足）
    If ((local_00a4 > 7)) Then  ' @0xb1c
        Call seg4_Proc3()  ' @0xb2a
        global_00ba.prop_03 = (global_00bc * var_seg6_0044)  ' @0xb32
        global_00ba.prop_03.method_4()  ' @0xb4e
        local_00a6 = Timer()  ' @0xb70
        global_00ba.prop_00 = (Left$(global_00ba.prop_00, (InStr(global_00ba.prop_00, "Page") - 2)) & var_seg6_00be)  ' @0xb7a
    End If
End Sub

Sub Thebutton_MouseDown(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg6_0076(local_00c0).prop_02 = var_seg6_0076((local_00c0 + 40)).prop_02  ' @0xbc8
End Sub

Sub Thebutton_MouseMove(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg6_00d6.prop_02 = (0)  ' @0xbf8
    var_seg6_00d6.prop_02 = -1  ' @0xc06
    If ((local_00ca = 0)) = False Then GoTo @0xc46  ' 保留標籤：target_mid_stmt；@0xc14
    var_seg6_0024 = "Select Database"  ' @0xc22
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xc42
    If ((local_00ca = 1)) = False Then GoTo @0xc7c  ' 保留標籤：unreachable_part
    var_seg6_0024 = "Edit and Index Data"  ' @0xc54
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xc78
    If ((local_00ca = 2)) = False Then GoTo @0xca8  ' 保留標籤：unreachable_part
    var_seg6_0024 = "Run Query"  ' @0xc8a
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xca4
    If ((local_00ca = 3)) = False Then GoTo @0xcda  ' 保留標籤：unreachable_part
    var_seg6_0024 = "Imaging Window"  ' @0xcb6
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xcd6
    If ((local_00ca = 4)) = False Then GoTo @0xd0c  ' 保留標籤：unreachable_part
    var_seg6_0024 = "Open New Image"  ' @0xce8
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xd08
    If ((local_00ca = 5)) = False Then GoTo @0xd44  ' 保留標籤：unreachable_part
    var_seg6_0024 = "Open Next File Image"  ' @0xd1a
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xd40
    If ((local_00ca = 6)) = False Then GoTo @0xd7a  ' 保留標籤：unreachable_part
    var_seg6_0024 = "Open Next SQL Image"  ' @0xd52
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xd76
    If ((local_00ca = 7)) = False Then GoTo @0xda8  ' 保留標籤：unreachable_part
    var_seg6_0024 = "Print Image"  ' @0xd88
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xda4
    If ((local_00ca = 8)) = False Then GoTo @0xdd6  ' 保留標籤：unreachable_part
    var_seg6_0024 = "First Page"  ' @0xdb6
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xdd2
    If ((local_00ca = 9)) = False Then GoTo @0xe06  ' 保留標籤：unreachable_part
    var_seg6_0024 = "Previous Page"  ' @0xde4
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xe02
    If ((local_00ca = 10)) = False Then GoTo @0xe32  ' 保留標籤：unreachable_part
    var_seg6_0024 = "Next Page"  ' @0xe14
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xe2e
    If ((local_00ca = 11)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    var_seg6_0024 = "Last Page"  ' @0xe42
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Timer1_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg6_0024 = ""  ' @0xe68
End Sub

