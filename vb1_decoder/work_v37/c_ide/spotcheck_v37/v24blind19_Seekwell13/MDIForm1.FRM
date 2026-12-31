VERSION 2.00
Begin Form MDIForm1
   Caption         =   "SeekWell"
   ClientHeight    =   6630
   ClientLeft      =   2490
   ClientTop       =   3645
   ClientWidth     =   9600
   Height          =   6630
   Icon            =   MDIForm1.FRX:0000
   Left            =   2490
   LinkTopic       =   "MDIForm1"
   Tag             =   "Master"
   Top             =   3645
   Width           =   9600
   WindowState     =   2
   Begin PictureBox Picture2
      Align           =   2
      BackColor       =   &H00C0C0C0&
      Height          =   270
      Left            =   0
      ScaleMode       =   1
      TabIndex        =   2
      Top             =   6360
      Width           =   9600
      Begin Label Comment1
         BackStyle       =   0
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         Height          =   195
         Left            =   60
         TabIndex        =   3
         Top             =   30
         Width           =   9375
      End
   End
   Begin PictureBox Picture1
      Align           =   1
      BackColor       =   &H00C0C0C0&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H000000C0&
      Height          =   390
      Left            =   0
      ScaleMode       =   1
      TabIndex        =   0
      Top             =   0
      Width           =   9600
      Begin Timer Timer1
         Enabled         =   0   'False
         Interval        =   600
         Left            =   3480
         Top             =   60
      End
      Begin Label helpbox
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
         Height          =   240
         Left            =   1260
         TabIndex        =   1
         Top             =   60
         Visible         =   0   'False
         Width           =   1455
      End
      Begin Image Image9
         Height          =   330
         Left            =   7260
         Picture         =   MDIForm1.FRX:0302
         Top             =   60
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Image8
         Height          =   330
         Left            =   6840
         Picture         =   MDIForm1.FRX:0484
         Top             =   36
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Image4
         Height          =   330
         Left            =   5580
         Picture         =   MDIForm1.FRX:0606
         Top             =   36
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image Image3
         Height          =   330
         Left            =   5160
         Picture         =   MDIForm1.FRX:0788
         Top             =   36
         Visible         =   0   'False
         Width           =   360
      End
      Begin Image DBButton
         Height          =   330
         Left            =   15
         Picture         =   MDIForm1.FRX:090A
         Top             =   15
         Width           =   360
      End
      Begin Image Querybutton
         Height          =   330
         Left            =   780
         Picture         =   MDIForm1.FRX:0A8C
         Top             =   15
         Width           =   360
      End
   End
   Begin Menu mnuFile
      Caption         =   "&File"
      Begin Menu openDB
         Caption         =   "&Open Database"
      End
      Begin Menu mnuExit
         Caption         =   "&Exit System"
      End
   End
   Begin Menu mnuMenu
      Caption         =   "&Menu"
      Begin Menu mnuSelectDB
         Caption         =   "Select &Database"
         Shortcut        =   {F9}   ' [F9]
      End
      Begin Menu mnuQuery
         Caption         =   "&Query"
         Shortcut        =   {F8}   ' [F8]
      End
   End
   Begin Menu mnuDatabase
      Caption         =   "&Database"
      Visible         =   0   'False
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
      Begin Menu mnuOnlineHelp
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
' [MDIForm1] [event-tail] ff12 0000000000000000000000000903000000000000d1020000 (raw, not a design property)
' [Picture2] [event-tail] ff0  (raw, not a design property)
' [Picture2] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Comment1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [event-tail] ff19 0000000000000000000000000000000000000000000000000000000039050000000000000000 (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Timer1] [event-tail] ff1 1906 (raw, not a design property)
' [helpbox] [event-tail] ff0  (raw, not a design property)
' [Image9] [event-tail] ff0  (raw, not a design property)
' [Image8] [event-tail] ff0  (raw, not a design property)
' [Image4] [event-tail] ff0  (raw, not a design property)
' [Image3] [event-tail] ff0  (raw, not a design property)
' [DBButton] [event-tail] ff7 2902000000000000610299020000 (raw, not a design property)
' [Querybutton] [event-tail] ff7 7105000000000000a905e1050000 (raw, not a design property)
' [mnuFile] [event-tail] ff0  (raw, not a design property)
' [mnuFile] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [openDB] [event-tail] ff1 0105 (raw, not a design property)
' [mnuExit] [event-tail] ff1 7903 (raw, not a design property)
' [mnuMenu] [event-tail] ff0  (raw, not a design property)
' [mnuMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuSelectDB] [event-tail] ff1 5904 (raw, not a design property)
' [mnuSelectDB] [structural] prop_8 = 35 (Shortcut code, encoded as Shortcut line below)
' [mnuQuery] [event-tail] ff1 e903 (raw, not a design property)
' [mnuQuery] [structural] prop_8 = 34 (Shortcut code, encoded as Shortcut line below)
' [mnuDatabase] [event-tail] ff0  (raw, not a design property)
' [mnuDatabase] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuDesign] [event-tail] ff1 4103 (raw, not a design property)
' [mnuAbout] [event-tail] ff0  (raw, not a design property)
' [mnuAbout] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuRegistration] [event-tail] ff1 2104 (raw, not a design property)
' [mnuHelp] [event-tail] ff0  (raw, not a design property)
' [mnuHelp] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuOnlineHelp] [event-tail] ff1 b103 (raw, not a design property)
' [mnuTechInfo] [event-tail] ff1 c904 (raw, not a design property)
' [mnuSupport] [event-tail] ff1 9104 (raw, not a design property)

Sub DBButton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg5_001c.method_vt28()  ' @0x2
    var_seg5_0028.prop_02 = var_seg5_0022.prop_02  ' @0xc
    global_002e.method_15()  ' @0x1e；method_15 推定 Show（Tier B 名稱）
End Sub

Sub DBButton_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg5_0028.prop_02 = var_seg5_003a.prop_02  ' @0x48
End Sub

Sub DBButton_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0x62
    If ((global_0048.prop_0d.prop_2f = "SQL")) Then  ' @0x68
        If ((Err = 0)) Then  ' @0x8a
            global_004c.prop_18 = (0)  ' @0x96
        End If
    End If
    var_seg5_0050.prop_02 = (0)  ' @0xb0
    local_0054 = Timer()  ' @0xbe
    var_seg5_005a.prop_00 = "Select Database"  ' @0xc8
    var_seg5_005a.prop_0a = -1  ' @0xec
    var_seg5_0050.prop_02 = -1  ' @0xfa
End Sub

Sub MDIForm1_Proc3()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x110
    If ((global_005e = 1)) Then  ' @0x116
        global_005e = 0  ' @0x124
    Else
        On Error GoTo @0xfffe  ' @0x136
        If ((Command$ = "cleared")) Then  ' @0x13c
            global_0060 = 999999  ' @0x15a
        End If
        If ((var_seg5_0060 = "")) Then  ' @0x16c
            local_0066 = (global_0064.prop_02 & "\sql_ini.ini")  ' @0x184
            local_006a = FreeFile()  ' @0x1ac
            Open local_0066 For mode_1 As #local_006a  ' @0x1b6
            Input #file, var_seg5_0060  ' @0x1c8
            Close  ' @0x1dc
        End If
        If ((var_seg5_0060 = "")) Then  ' @0x1e6
            global_0070.method_15()  ' @0x1fe；method_15 推定 Show（Tier B 名稱）
        End If
        If (((var_seg5_0060 <> "") And (var_seg5_0060 <> "(Unregistered)"))) Then  ' @0x224
            local_0072 = ""  ' @0x25e
        Else
            global_0060 = "(Unregistered)"  ' @0x276
            local_0072 = "(Unregistered)"  ' @0x296
        End If
        global_0048.prop_00 = ("SeekWell  " & local_0072)  ' @0x2ba
    End If
End Sub

Sub MDIForm1_Proc4()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_0076 = "Infothek SeekWell v1.3"  ' @0x2e8
    global_0078 = "(08-Feb-1996)"  ' @0x310
    global_007a = 19.0#  ' @0x32e
    global_007c = 3.5#  ' @0x340
    global_007e = "7307"  ' @0x352
    If ((Right$(global_0064.prop_02, 1) = "\")) Then  ' @0x368
        local_0084 = local_0080  ' @0x390
        global_0064.prop_01 = ((global_0064.prop_02 & global_0064.prop_03) & ".hlp")  ' @0x39a
        local_0088 = ((global_0064.prop_02 & global_0064.prop_03) & ".INI")  ' @0x3c8
        global_008c = (global_0064.prop_02 & "CONNECT.TXT")  ' @0x3f2
    Else
        global_0064.prop_01 = (((global_0064.prop_02 & "\") & global_0064.prop_03) & ".hlp")  ' @0x41e
        local_0088 = (((global_0064.prop_02 & "\") & global_0064.prop_03) & ".INI")  ' @0x45a
        global_008c = (global_0064.prop_02 & "\CONNECT.TXT")  ' @0x492
    End If
    LoadPicture(local_0088)  ' partial @0x4be；堆疊殘留 2 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    On Error GoTo @0xfffe  ' @0x4d4
    local_008e = FreeFile()  ' @0x4da
    Open (global_0064.prop_02 & "\Setup.ssu") For mode_1 As #local_008e  ' @0x4e4
    Input #file, var_seg5_0092  ' @0x512
    Input #file, var_seg5_0094  ' @0x526
    Input #file, var_seg5_0096  ' @0x53a
    Input #file, var_seg5_0098  ' @0x54e
    Input #file, var_seg5_009a  ' @0x562
    Close  ' @0x576
    global_009e = Val(local_009a)  ' @0x57c
    var_seg5_001c.prop_08 = (var_seg5_0028.prop_06 + 60)  ' @0x58c
    var_seg5_00a2.prop_03 = (var_seg5_0028.prop_03 + var_seg5_0028.prop_05)  ' @0x5a6
    global_00a6 = 1  ' @0x5c2
    If ((LTrim$(var_seg5_0098) = "")) Then  ' @0x5ca
        global_0098 = "access"  ' @0x5ea
    End If
    On Error GoTo @0xfffe  ' @0x606
    If ((var_seg5_0094 <> "")) Then  ' @0x60c
        global_004c.method_15()  ' @0x624；method_15 推定 Show（Tier B 名稱）
    End If
End Sub

Sub mnuDesign_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x692  ' @0x652
    local_00a8 = (global_0064.prop_02 & "\Database.exe")  ' @0x658
    local_00ac = Shell(local_00a8, 1)  ' @0x680
    If ((Err <> 0)) Then  ' @0x69a
        MsgBox (UCase$(local_00a8) & " cannot be loaded."), 0, -1  ' @0x6a6
    End If
End Sub

Sub mnuExit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
End Sub

Sub mnuOnlineHelp_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{F1}", 0  ' @0x6fa
End Sub

Sub mnuQuery_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_004c.method_15()  ' @0x716；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuRegistration_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00b2.method_15()  ' @0x740；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuSelectDB_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_002e.method_15()  ' @0x76a；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuSupport_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00b6.method_15()  ' @0x794；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuTechInfo_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_00b8 = ((((((("Application " & var_seg5_0076) & " ") & var_seg5_0078) & Chr$(13)) & Chr$(10)) & "Registration ") & var_seg5_0060)  ' @0x7be
    MsgBox local_00b8, 64, "TechInfo"  ' @0x828
End Sub

Sub openDB_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_002e.method_15()  ' @0x850；method_15 推定 Show（Tier B 名稱）
End Sub

Sub Picture1_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（PictureBox（推定），index 14）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0x87a
    If ((global_0048.prop_0d.prop_2f = "SQL")) Then  ' @0x880
        If ((Err = 0)) Then  ' @0x8a2
            global_004c.prop_18 = (0)  ' @0x8ae
        End If
    End If
End Sub

Sub Querybutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg5_001c.method_vt28()  ' @0x8d0
    var_seg5_00a2.prop_02 = var_seg5_00c6.prop_02  ' @0x8da
    If ((global_004c.prop_07.prop_05 < 1000)) Then  ' @0x8ec
        global_004c.prop_07 = ((global_004c.prop_08.prop_05 + global_004c.prop_08.prop_07) + 252)  ' @0x906
        global_004c.prop_07 = ((global_004c.prop_08 - global_004c.prop_07.prop_05) - 360)  ' @0x936
    Else
        global_004c.method_15()  ' @0x96c；method_15 推定 Show（Tier B 名稱）
    End If
End Sub

Sub Querybutton_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg5_00a2.prop_02 = var_seg5_00d4.prop_02  ' @0x996
End Sub

Sub Querybutton_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0x9b0
    If ((global_0048.prop_0d.prop_2f = "SQL")) Then  ' @0x9b6
        If ((Err = 0)) Then  ' @0x9d8
            global_004c.prop_18 = (0)  ' @0x9e4
        End If
    End If
    var_seg5_0050.prop_02 = (0)  ' @0x9fe
    local_00e0 = Timer()  ' @0xa0c
    var_seg5_005a.prop_00 = "Run a Query"  ' @0xa16
    var_seg5_005a.prop_0a = -1  ' @0xa36
    var_seg5_0050.prop_02 = -1  ' @0xa44
End Sub

Sub Timer1_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg5_005a.prop_0a = (0)  ' @0xa5a
End Sub

