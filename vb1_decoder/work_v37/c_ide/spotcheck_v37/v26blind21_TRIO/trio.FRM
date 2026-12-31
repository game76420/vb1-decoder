VERSION 2.00
Begin Form trio
   BackColor       =   &H00FFFF00&
   Caption         =   "Trio"
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "Arial"
   FontSize        =   8.25
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   8430
   Icon            =   trio.FRX:0000
   Left            =   930
   LinkMode        =   1
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   3300
   Width           =   12000
   WindowState     =   1
   Begin CommandButton TrioFound
      Caption         =   "Trio!"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   315
      Left            =   150
      TabIndex        =   13
      Top             =   6600
      Width           =   2715
   End
   Begin PictureBox card
      BackColor       =   &H00FFFFFF&
      Height          =   1815
      Index           =   11
      Left            =   9150
      ScaleMode       =   1
      TabIndex        =   11
      TabStop         =   0   'False
      Top             =   4500
      Width           =   2715
   End
   Begin PictureBox card
      BackColor       =   &H00FFFFFF&
      Height          =   1815
      Index           =   10
      Left            =   6150
      ScaleMode       =   1
      TabIndex        =   10
      TabStop         =   0   'False
      Top             =   4500
      Width           =   2715
   End
   Begin PictureBox card
      BackColor       =   &H00FFFFFF&
      Height          =   1815
      Index           =   9
      Left            =   3150
      ScaleMode       =   1
      TabIndex        =   9
      TabStop         =   0   'False
      Top             =   4500
      Width           =   2715
   End
   Begin PictureBox card
      BackColor       =   &H00FFFFFF&
      Height          =   1815
      Index           =   8
      Left            =   150
      ScaleMode       =   1
      TabIndex        =   8
      TabStop         =   0   'False
      Top             =   4500
      Width           =   2715
   End
   Begin PictureBox card
      BackColor       =   &H00FFFFFF&
      Height          =   1815
      Index           =   7
      Left            =   9150
      ScaleMode       =   1
      TabIndex        =   7
      TabStop         =   0   'False
      Top             =   2400
      Width           =   2715
   End
   Begin PictureBox card
      BackColor       =   &H00FFFFFF&
      Height          =   1815
      Index           =   6
      Left            =   6150
      ScaleMode       =   1
      TabIndex        =   6
      TabStop         =   0   'False
      Top             =   2400
      Width           =   2715
   End
   Begin PictureBox card
      BackColor       =   &H00FFFFFF&
      Height          =   1815
      Index           =   5
      Left            =   3150
      ScaleMode       =   1
      TabIndex        =   5
      TabStop         =   0   'False
      Top             =   2400
      Width           =   2715
   End
   Begin PictureBox card
      BackColor       =   &H00FFFFFF&
      Height          =   1815
      Index           =   4
      Left            =   150
      ScaleMode       =   1
      TabIndex        =   4
      TabStop         =   0   'False
      Top             =   2400
      Width           =   2715
   End
   Begin PictureBox card
      BackColor       =   &H00FFFFFF&
      Height          =   1815
      Index           =   3
      Left            =   9150
      ScaleMode       =   1
      TabIndex        =   3
      TabStop         =   0   'False
      Top             =   300
      Width           =   2715
   End
   Begin PictureBox card
      BackColor       =   &H00FFFFFF&
      Height          =   1815
      Index           =   2
      Left            =   6150
      ScaleMode       =   1
      TabIndex        =   2
      TabStop         =   0   'False
      Top             =   300
      Width           =   2715
   End
   Begin PictureBox card
      BackColor       =   &H00FFFFFF&
      Height          =   1815
      Index           =   1
      Left            =   3150
      ScaleMode       =   1
      TabIndex        =   1
      TabStop         =   0   'False
      Top             =   300
      Width           =   2715
   End
   Begin PictureBox card
      BackColor       =   &H00FFFFFF&
      Height          =   1815
      Index           =   0
      Left            =   150
      ScaleMode       =   1
      TabIndex        =   0
      TabStop         =   0   'False
      Top             =   300
      Width           =   2715
   End
   Begin Label Score
      BackColor       =   &H00FFFF00&
      Caption         =   "Score"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   315
      Left            =   150
      TabIndex        =   15
      Top             =   7500
      Width           =   2715
   End
   Begin Label CardsLeft
      BackColor       =   &H00FFFF00&
      Caption         =   "Cards Left"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   315
      Left            =   150
      TabIndex        =   14
      Top             =   7200
      Width           =   2715
   End
   Begin Label Title
      BackColor       =   &H00FFFF00&
      Caption         =   "Trio"
      FontBold        =   -1
      FontItalic      =   -1
      FontName        =   "Arial"
      FontSize        =   48
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   915
      Left            =   10050
      TabIndex        =   12
      Top             =   6900
      Width           =   1815
   End
   Begin Menu FileMenu
      Caption         =   "&File"
      Begin Menu FileOpen
         Caption         =   "&Open"
         Enabled         =   0   'False
         Shortcut        =   ^O   ' [Ctrl+O]
      End
      Begin Menu FileSave
         Caption         =   "&Save"
         Enabled         =   0   'False
         Shortcut        =   ^S   ' [Ctrl+S]
      End
      Begin Menu FileNew
         Caption         =   "&New"
         Shortcut        =   {F2}   ' [F2]
      End
      Begin Menu FileHallOfFame
         Caption         =   "&Hall of Fame"
      End
      Begin Menu FileGameType
         Caption         =   "&GameType"
      End
      Begin Menu Hyphen0
         Caption         =   "-"
      End
      Begin Menu FileExit
         Caption         =   "E&xit"
      End
   End
   Begin Menu HintMenu
      Caption         =   "H&ints"
      Begin Menu HintHint
         Caption         =   "&Hint"
      End
      Begin Menu hyphen
         Caption         =   "-"
      End
      Begin Menu HintAnswers
         Caption         =   "&Answers"
      End
   End
   Begin Menu HelpMenu
      Caption         =   "&Help"
      Begin Menu HelpHow
         Caption         =   "&How to Play"
         Shortcut        =   {F1}   ' [F1]
      End
      Begin Menu HelpContacting
         Caption         =   "&Contacting Us"
      End
      Begin Menu HelpRegister
         Caption         =   "How to &Register"
      End
      Begin Menu hyphen1
         Caption         =   "-"
      End
      Begin Menu HelpAbout
         Caption         =   "&About Trio"
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [trio] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [trio] [event-tail] ff23 000000000000000000000000a10f00001110d90f0000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [trio] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [TrioFound] [event-tail] ff8 41120000000000000000000000000000 (raw, not a design property)
' [card] [event-tail] ff19 0000190e00000000000000000000000000000000000000000000000000000000510e00000000 (raw, not a design property)
' [card] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [card] [event-tail] ff19 0000190e00000000000000000000000000000000000000000000000000000000510e00000000 (raw, not a design property)
' [card] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [card] [event-tail] ff19 0000190e00000000000000000000000000000000000000000000000000000000510e00000000 (raw, not a design property)
' [card] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [card] [event-tail] ff19 0000190e00000000000000000000000000000000000000000000000000000000510e00000000 (raw, not a design property)
' [card] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [card] [event-tail] ff19 0000190e00000000000000000000000000000000000000000000000000000000510e00000000 (raw, not a design property)
' [card] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [card] [event-tail] ff19 0000190e00000000000000000000000000000000000000000000000000000000510e00000000 (raw, not a design property)
' [card] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [card] [event-tail] ff19 0000190e00000000000000000000000000000000000000000000000000000000510e00000000 (raw, not a design property)
' [card] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [card] [event-tail] ff19 0000190e00000000000000000000000000000000000000000000000000000000510e00000000 (raw, not a design property)
' [card] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [card] [event-tail] ff19 0000190e00000000000000000000000000000000000000000000000000000000510e00000000 (raw, not a design property)
' [card] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [card] [event-tail] ff19 0000190e00000000000000000000000000000000000000000000000000000000510e00000000 (raw, not a design property)
' [card] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [card] [event-tail] ff19 0000190e00000000000000000000000000000000000000000000000000000000510e00000000 (raw, not a design property)
' [card] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [card] [event-tail] ff19 0000190e00000000000000000000000000000000000000000000000000000000510e00000000 (raw, not a design property)
' [card] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Score] [event-tail] ff0  (raw, not a design property)
' [CardsLeft] [event-tail] ff0  (raw, not a design property)
' [Title] [event-tail] ff0  (raw, not a design property)
' [FileMenu] [event-tail] ff0  (raw, not a design property)
' [FileMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [FileOpen] [event-tail] ff0  (raw, not a design property)
' [FileOpen] [structural] prop_8 = 15 (Shortcut code, encoded as Shortcut line below)
' [FileSave] [event-tail] ff0  (raw, not a design property)
' [FileSave] [structural] prop_8 = 19 (Shortcut code, encoded as Shortcut line below)
' [FileNew] [event-tail] ff1 690f (raw, not a design property)
' [FileNew] [structural] prop_8 = 28 (Shortcut code, encoded as Shortcut line below)
' [FileHallOfFame] [event-tail] ff1 310f (raw, not a design property)
' [FileGameType] [event-tail] ff1 f90e (raw, not a design property)
' [Hyphen0] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [FileExit] [event-tail] ff1 c10e (raw, not a design property)
' [HintMenu] [event-tail] ff0  (raw, not a design property)
' [HintMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [HintHint] [event-tail] ff1 6111 (raw, not a design property)
' [hyphen] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [HintAnswers] [event-tail] ff1 2911 (raw, not a design property)
' [HelpMenu] [event-tail] ff0  (raw, not a design property)
' [HelpMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [HelpHow] [event-tail] ff1 b910 (raw, not a design property)
' [HelpHow] [structural] prop_8 = 27 (Shortcut code, encoded as Shortcut line below)
' [HelpContacting] [event-tail] ff1 8110 (raw, not a design property)
' [HelpRegister] [event-tail] ff1 f110 (raw, not a design property)
' [hyphen1] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [HelpAbout] [event-tail] ff1 4910 (raw, not a design property)

Sub trio_Proc0()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    Randomize  ' @0x2
    Do
        Call seg4_Proc28()  ' @0xa
        Call seg4_Proc17()  ' @0x12
        Call seg4_Proc11()  ' @0x1a
    Loop While ((seg4_Proc14() = 0))  ' @0x22；間接呼叫 id2 模板命中 desc=0x448；Loop While 尾條件 kind48 真跳回頭
    Do While ((seg4_Proc12() > seg6_Proc0()))  ' @0x34；間接呼叫 id2 模板命中 desc=0x3d8；間接呼叫 id2 模板命中 desc=0x8f8
        Call seg4_Proc8()  ' @0x4e
    Loop  ' @0x56
    For local_0020 = 0 To (global_001a - 1)  ' @0x5c
        var_seg9_002a(local_0020).method_4()  ' @0x72
        Call seg4_Proc24(local_0020, var_seg9_002a(local_0020).prop_05, var_seg9_002a(local_0020).prop_06, var_seg9_002a(local_0020).prop_07, var_seg9_002a(local_0020).prop_08)  ' @0x98
    Next local_0020  ' @0xfc
    var_seg9_001c = 0  ' @0x108
    var_seg9_001e = 0  ' @0x110
    Call seg5_Proc2()  ' @0x118
    Call trio_Proc3()  ' @0x120
    Call seg8_Proc1()  ' @0x128
End Sub

Sub card_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（PictureBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (global_001e) Then  ' @0x138
        MsgBox "The game is over.", (global_0030 + global_0032), "Oi!"  ' @0x142
    Else
        Call seg4_Proc30(local_002e)  ' @0x17e
        Call seg4_Proc16(local_002e)  ' @0x18a
        var_seg9_001c = -1  ' @0x196
    End If
End Sub

Sub card_Paint(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（PictureBox（推定），index 16）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call trio_Proc18(local_0034)  ' @0x1ac
    Call seg4_Proc16(local_0034)  ' @0x1b8
End Sub

Sub trio_Proc3()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    If ((seg4_Proc12() <= 0)) Then  ' @0x1cc；間接呼叫 id2 模板命中 desc=0x3d8
        local_0038.prop_00 = "Cards left: 0"  ' @0x1e0
    Else
        local_0038.prop_00 = ("Cards left: " & seg4_Proc12())  ' @0x208；間接呼叫 id2 模板命中 desc=0x3d8
    End If
    local_0040.prop_00 = ("Score: " & Str$(seg5_Proc1()))  ' @0x23a；間接呼叫 id2 模板命中 desc=0x848；Str$（dispatch id45）
End Sub

Sub FileExit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_001c = 0)) Then  ' @0x26a
    End If
    If ((MsgBox("Do you want to quit?", (global_0044 + global_0046), "Oi!") = global_0048)) Then  ' @0x280
    End If
End Sub

Sub FileGameType_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Not global_001c)) = False Then GoTo @0x330  ' 保留標籤：target_mid_stmt；@0x2d4
    global_004c.method_15(global_004e)  ' @0x2e0；method_15 推定 Show（Tier B 名稱）
    Call trio_Proc0()  ' @0x302
    global_0052.method_15()  ' @0x30a；method_15 推定 Show（Tier B 名稱）
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x32c
    If ((MsgBox("Start a new game?", (global_0044 + global_0046), "Oi!") = global_0048)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    global_004c.method_15(global_004e)  ' @0x370；method_15 推定 Show（Tier B 名稱）
    Call trio_Proc0()  ' @0x392
    global_0052.method_15()  ' @0x39a；method_15 推定 Show（Tier B 名稱）
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub FileHallOfFame_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg7_Proc12()  ' @0x3c8
    global_0056.method_15(global_004e)  ' @0x3d0；method_15 推定 Show（Tier B 名稱）
End Sub

Sub FileNew_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_001c = 0)) = False Then GoTo @0x436  ' 保留標籤：target_mid_stmt；@0x3fa
    Call trio_Proc0()  ' @0x408
    global_0052.method_15()  ' @0x410；method_15 推定 Show（Tier B 名稱）
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x432
    If ((MsgBox("Start a new game?", (global_0044 + global_0046), "Oi!") = global_0048)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    Call trio_Proc0()  ' @0x476
    global_0052.method_15()  ' @0x47e；method_15 推定 Show（Tier B 名稱）
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0052.prop_0a = global_0058  ' @0x4ae
    Call trio_Proc19()  ' @0x4be
    Call trio_Proc0()  ' @0x4c6
End Sub

Sub Form_QueryUnload(Cancel As Integer, ByVal UnloadMode As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((global_001c = 0)) Then  ' @0x4d6
    End If
    If ((MsgBox("Do you want to quit?", (global_0044 + global_0046), "Oi!") = global_0048)) Then  ' @0x4ec
    End If
    local_005a = -1  ' @0x538
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
End Sub

Sub HelpAbout_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0062.method_15(global_004e)  ' @0x554；method_15 推定 Show（Tier B 名稱）
End Sub

Sub HelpContacting_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0066.method_15(global_004e)  ' @0x57e；method_15 推定 Show（Tier B 名稱）
End Sub

Sub HelpHow_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_006a.method_15(global_004e)  ' @0x5a8；method_15 推定 Show（Tier B 名稱）
End Sub

Sub HelpRegister_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_006e.method_15()  ' @0x5d2；method_15 推定 Show（Tier B 名稱）
End Sub

Sub HintAnswers_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (global_001e) = False Then GoTo @0x644  ' 保留標籤：target_mid_stmt；@0x5fc
    global_0074.prop_0a = global_0070  ' @0x606
    global_0074.method_15(global_004e)  ' @0x616；method_15 推定 Show（Tier B 名稱）
    var_seg9_001e = -1  ' @0x638
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x640
    If ((MsgBox("Revealing the answers will end the game", (global_0076 + global_0046), "Oi!") = global_0048)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    global_0074.prop_0a = global_0070  ' @0x69a
    global_0074.method_15(global_004e)  ' @0x6aa；method_15 推定 Show（Tier B 名稱）
    var_seg9_001e = -1  ' @0x6cc
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub HintHint_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg4_Proc15()  ' @0x6e0
End Sub

Sub trio_Proc17(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；部分型別未分類，Variant 推定明標）；呼叫端標記嚴格升級 1 槽（2 處可分段呼叫點標記唯一+plain 描述子+槽寬/存取一致，證實）；參數名/ByVal-ByRef 為標準慣例推定
    Call seg4_Proc9()  ' @0x6f0
    If ((seg4_Proc12() >= 0)) Then  ' @0x6f8；間接呼叫 id2 模板命中 desc=0x3d8
        For local_007a = 0 To (global_001a - 1)  ' @0x70c
            If (seg4_Proc4(local_007a)) Then  ' @0x722；間接呼叫 id2 模板命中 desc=0x1a8
                var_seg9_002a(local_007a).method_4()  ' @0x734
            End If
        Next local_007a  ' @0x75e
        Call seg5_Proc0(local_0078)  ' @0x76a
        Call seg4_Proc10()  ' @0x776
        Call trio_Proc3()  ' @0x77e
    Else
        Call seg5_Proc0(local_0078)  ' @0x78c
        Call seg4_Proc10()  ' @0x798
        Call trio_Proc3()  ' @0x7a0
        Call seg8_Proc2()  ' @0x7a8
        Call seg7_Proc0()  ' @0x7b0
        If ((MsgBox("Play again?", (global_0044 + global_007e), "Oi!") = global_0080)) Then  ' @0x7b8
            Call trio_Proc0()  ' @0x7f2
            global_0052.method_15()  ' @0x7fa；method_15 推定 Show（Tier B 名稱）
        End If
    End If
End Sub

Sub trio_Proc18(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_009a = var_seg9_002a(local_0082).prop_07  ' @0x836
    local_009c = var_seg9_002a(local_0082).prop_08  ' @0x84e
    local_009e = (local_009a / single_const#)  ' @0x866
    local_00a0 = (local_009e / 2.5#)  ' @0x878
    If (call:seg4_Proc0(local_0082)) = False Then GoTo @0x8a8  ' 保留標籤：target_mid_stmt；@0x892；間接呼叫 id2 模板命中 desc=0xc8
    GoTo Label_0918  ' 保留標籤：user_goto_or_exit_unknown；@0x8a4；Select dispatch 雙目標分支
    Select Case seg4_Proc0(local_0082)
    Case global_00a4
        local_00a6 = RGB(255, 0, 0)  ' @0x8b6
    Case global_00aa
        local_00a6 = RGB(0, 128, 0)  ' @0x8da
    Case global_00ac
        local_00a6 = RGB(0, 0, 128)  ' @0x8fe
    End Select
    Label_0918:  ' 保留標籤（結構化證據不足）
    var_seg9_002a(local_0082).prop_04 = local_00a6  ' @0x918
    var_seg9_002a(local_0082).prop_1f = local_00a6  ' @0x92e
    If (call:seg4_Proc2(local_0082)) = False Then GoTo @0x95a  ' 保留標籤：target_mid_stmt；@0x944；間接呼叫 id2 模板命中 desc=0x138
    GoTo Label_0a1e  ' 保留標籤：user_goto_or_exit_unknown；@0x956；Select dispatch 雙目標分支
    Select Case seg4_Proc2(local_0082)
    Case global_00b0
        var_seg9_002a(local_0082).prop_1e = global_00b2  ' @0x968
        var_seg9_002a(local_0082).prop_1d = 1  ' @0x980
    Case global_00b4
        var_seg9_002a(local_0082).prop_1e = global_00b6  ' @0x9a8
        var_seg9_002a(local_0082).prop_1d = 3  ' @0x9c0
    Case global_00b8
        var_seg9_002a(local_0082).prop_1e = global_00ba  ' @0x9e8
        var_seg9_002a(local_0082).prop_1d = 3  ' @0xa00
    End Select
    Label_0a1e:  ' 保留標籤（結構化證據不足）
    If (call:seg4_Proc1(local_0082)) = False Then GoTo @0xa34  ' 保留標籤：target_mid_stmt；@0xa1e；間接呼叫 id2 模板命中 desc=0x100
    GoTo Label_0b34  ' 保留標籤：user_goto_or_exit_unknown；@0xa30；Select dispatch 雙目標分支
    Select Case seg4_Proc1(local_0082)
    Case 1
        var_seg9_0084(0) = (local_009a / 2#)  ' @0xa40
    Case 2
        var_seg9_0084(0) = (local_00a0 - (local_009e - (local_009a / 2#)))  ' @0xa66
        var_seg9_0084(1) = (((local_009a / 2#) + local_009e) + local_00a0)  ' @0xa8c
    Case 3
        var_seg9_0084(0) = (local_00a0 - ((2 * local_009e) - (local_009a / 2#)))  ' @0xac2
        var_seg9_0084(1) = (local_009a / 2#)  ' @0xaec
        var_seg9_0084(2) = (((local_009a / 2#) + (2 * local_009e)) + local_00a0)  ' @0xb02
    End Select
    Label_0b34:  ' 保留標籤（結構化證據不足）
    For seg4_Proc1(local_0082) = local_00be To (seg4_Proc1(local_0082) - 1)  ' @0xb34；間接呼叫 id2 模板命中 desc=0x100
        If (call:seg4_Proc3(local_0082)) = False Then GoTo @0xb6c  ' 保留標籤：target_mid_stmt；@0xb56；間接呼叫 id2 模板命中 desc=0x170
        GoTo Label_0c80  ' 保留標籤：user_goto_or_exit_unknown；@0xb68；Select dispatch 雙目標分支
        Select Case seg4_Proc3(local_0082)
        Case global_00c4
            var_seg9_002a(local_0082).Circle ((var_seg9_0084(local_00be), (local_009c / 2#))), local_009e  ' @0xb7a
        Case global_00c6
            var_seg9_002a(local_0082).Circle ((var_seg9_0084(local_00be), (local_009c / 2#))), 2.5#  ' partial @0xbc0；GRAPHICS_COORD_GUESS 身分推定（Tier B）
        Case global_00c8
            var_seg9_002a(local_0082).Line ((var_seg9_0084(local_00be) - local_009e), (local_009e - (local_009c / 2#))), ((var_seg9_0084(local_00be) + local_009e), ((local_009c / 2#) + local_009e)) B  ' @0xc12
        End Select
    Next local_00be  ' @0xc80
End Sub

Sub trio_Proc19()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_00ca = (global_0052.prop_07 / (15.3# * 800))  ' @0xc96
    local_00cc = (global_0052.prop_08 / (15.3# * 600))  ' @0xcbe
    For local_00ce = 0 To (global_001a - 1)  ' @0xce6
        var_seg9_002a(local_00ce).prop_07 = (var_seg9_002a(local_00ce).prop_07 * local_00ca)  ' @0xcfc
        var_seg9_002a(local_00ce).prop_08 = (var_seg9_002a(local_00ce).prop_08 * local_00cc)  ' @0xd2a
        var_seg9_002a(local_00ce).prop_06 = (var_seg9_002a(local_00ce).prop_06 * local_00cc)  ' @0xd58
        var_seg9_002a(local_00ce).prop_05 = (var_seg9_002a(local_00ce).prop_05 * local_00ca)  ' @0xd86
    Next local_00ce  ' @0xdb4
    local_00d0 = (local_0038.prop_06 - local_00d6.prop_05)  ' @0xdc0
    local_00d2 = (local_0040.prop_06 - local_0038.prop_06)  ' @0xdda
    local_00d6.prop_05 = (local_00d6.prop_05 * local_00cc)  ' @0xdf4
    local_00d6.prop_04 = (local_00d6.prop_04 * local_00ca)  ' @0xe12
    local_00d6.prop_06 = (local_00d6.prop_06 * local_00ca)  ' @0xe30
    local_0038.prop_06 = (local_00d6.prop_05 + local_00d0)  ' @0xe4e
    local_0038.prop_05 = local_00d6.prop_04  ' @0xe68
    local_0040.prop_06 = (local_0038.prop_06 + local_00d2)  ' @0xe7a
    local_0040.prop_05 = local_00d6.prop_04  ' @0xe94
    local_00dc.prop_06 = (local_00dc.prop_06 * local_00cc)  ' @0xea6
    local_00dc.prop_05 = (local_00dc.prop_05 * local_00ca)  ' @0xec4
    local_00dc.prop_0d = (local_00dc.prop_0d * local_00ca)  ' @0xee2
    global_0074.prop_06 = (global_0074.prop_06 * local_00cc)  ' @0xf00
    global_0074.prop_05 = (global_0074.prop_05 * local_00ca)  ' @0xf1e
End Sub

Sub TrioFound_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (global_001e) = False Then GoTo @0xf88  ' 保留標籤：target_mid_stmt；@0xf44
    MsgBox "The game is over.", (global_0030 + global_0032), "Oi!"  ' @0xf4e
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0xf84；間接呼叫 id2 模板命中 desc=0x250
    If ((seg4_Proc7() = 3)) = False Then GoTo Label_139a  ' 保留標籤：unreachable_part
    If (seg4_Proc5()) Then  ' @0xf9a；間接呼叫 id2 模板命中 desc=0x1e0
        If (call:seg4_Proc22(0, 4)) = False Then GoTo @0xfc6  ' 保留標籤：target_mid_stmt；@0xfa8；間接呼叫 id2 模板命中 desc=0x5d0
        GoTo Label_1078  ' 保留標籤：user_goto_or_exit_unknown；@0xfc2；Select dispatch 雙目標分支
        Select Case seg4_Proc22(0, 4)
        Case 0
            var_seg9_00e2 = "Good one."  ' @0xfd2
        Case 1
            var_seg9_00e2 = "That's one, for sure."  ' @0xffa
        Case 2
            var_seg9_00e2 = "Well done."  ' @0x102e
        Case Else
            var_seg9_00e2 = "Congratulations."  ' @0x1050
        End Select
        Label_1078:  ' 保留標籤（結構化證據不足）
        MsgBox global_00e2, (global_0030 + global_0032), "Oi!"  ' @0x1078
        Call trio_Proc17(1)  ' @0x1098
    Else
        If (call:seg4_Proc22(0, 6)) = False Then GoTo @0x10ca  ' 保留標籤：target_mid_stmt；@0x10ac；間接呼叫 id2 模板命中 desc=0x5d0
        GoTo Label_11b8  ' 保留標籤：user_goto_or_exit_unknown；@0x10c6；Select dispatch 雙目標分支
        Select Case seg4_Proc22(0, 6)
        Case 0
            var_seg9_00e2 = "Not a trio."  ' @0x10d6
        Case 1
            var_seg9_00e2 = "No way, man."  ' @0x1100
        Case 2
            var_seg9_00e2 = "No!"  ' @0x112c
        Case 3
            var_seg9_00e2 = "Wrong!"  ' @0x114e
        Case 4
            var_seg9_00e2 = "Nope!"  ' @0x1174
        Case Else
            var_seg9_00e2 = "That isn't right."  ' @0x1190
        End Select
        Label_11b8:  ' 保留標籤（結構化證據不足）
        If ((seg5_Proc1() = 0)) Then  ' @0x11b8；間接呼叫 id2 模板命中 desc=0x848
            If (call:seg4_Proc22(0, 4)) = False Then GoTo @0x11ea  ' 保留標籤：target_mid_stmt；@0x11cc；間接呼叫 id2 模板命中 desc=0x5d0
            GoTo @0x1306  ' 保留標籤：user_goto_or_exit_unknown；@0x11e6；Select dispatch 雙目標分支
            Select Case seg4_Proc22(0, 4)
            Case 0
                var_seg9_00e4 = "Your IQ should be higher than your shoe size to play."  ' @0x11f6
            Case 1
                var_seg9_00e4 = "Just be glad your score can't go negative."  ' @0x124a
            Case 2
                var_seg9_00e4 = "This is embarrassing.  I hope no one is watching."  ' @0x1294
            Case Else
                var_seg9_00e4 = "Are you dim, or what?"  ' @0x12dc
            End Select
        Else
            var_seg9_00e4 = "Keep trying."  ' @0x130e
        End If
        MsgBox ((((((global_00e2 & Chr$(global_00ec)) & Chr$(global_00ee)) & global_00e4) & Chr$(global_00ec)) & Chr$(global_00ee)) & seg4_Proc19()), (global_0076 + global_0032), "Sorry"  ' @0x132e；間接呼叫 id2 模板命中 desc=0x528
        Call trio_Proc17((-1))  ' @0x1380
    End If
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x1394
    Label_139a:  ' 保留標籤（結構化證據不足）
    MsgBox "There are three cards in a trio.", (global_0030 + global_0032), "Oi!"  ' @0x139a
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

