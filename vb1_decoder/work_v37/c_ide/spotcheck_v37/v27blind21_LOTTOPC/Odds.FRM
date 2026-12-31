VERSION 2.00
Begin Form Odds
   BackColor       =   &H00000000&
   BorderStyle     =   3
   Caption         =   "Lotto PC"
   ControlBox      =   0   'False
   Enabled         =   0   'False
   Height          =   3090
   Left            =   5340
   LinkTopic       =   "Form3"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   5160
   Visible         =   0   'False
   Width           =   4620
   Begin CommandButton Command1
      Caption         =   "Ok"
      Height          =   375
      Left            =   -30
      TabIndex        =   0
      Top             =   2730
      Width           =   4665
   End
   Begin Label Label3
      BackColor       =   &H00000000&
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00FF0000&
      Height          =   345
      Left            =   1050
      TabIndex        =   3
      Top             =   1980
      Width           =   2715
   End
   Begin Label Label2
      BackColor       =   &H00000000&
      Caption         =   "# of #  - One in #,###,###"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00FF0000&
      Height          =   285
      Left            =   1050
      TabIndex        =   2
      Top             =   1620
      Width           =   3435
   End
   Begin Label Label1
      BackColor       =   &H00000000&
      Caption         =   "# Numbers  Range X - XX"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00FF0000&
      Height          =   255
      Left            =   1080
      TabIndex        =   1
      Top             =   1290
      Width           =   3015
   End
   Begin Image Odds_graphic
      Height          =   1050
      Left            =   1590
      Picture         =   Odds.FRX:0000
      Stretch         =   -1   'True
      Top             =   120
      Width           =   1500
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Odds] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Odds] [event-tail] ff23 000000000000000000000000790e0000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Odds] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Odds] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command1] [event-tail] ff8 410e0000000000000000000000000000 (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Odds_graphic] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.prop_09 = -1  ' @0x2
    global_0020.prop_09 = 0  ' @0x10
    global_0020.prop_09 = 0  ' @0x1e
    global_0020.method_vt30()  ' @0x2c；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0022 = 0)) Then  ' @0x3c
        frame_words.method_21(((global_0028.prop_02 - global_0020.prop_07) / 2), ((global_0028.prop_03 - global_0020.prop_08) / 2))  ' @0x4c；method_21 推定 Move（Tier B 名稱）
    End If
    local_002c.prop_06 = (global_0020.prop_08 * 0.3#)  ' @0xa4
    local_002c.prop_05 = (global_0020.prop_07 * 0.316#)  ' @0xc4
    local_0030 = Val(global_001c.prop_12.prop_00)  ' @0xe4
    local_0034 = Val(global_001c.prop_15.prop_00)  ' @0xfc
    local_0038 = Val(global_001c.prop_14.prop_00)  ' @0x114
    local_003e.prop_00 = ((((local_0030 & " Numbers  Range ") & local_0034) & " - ") & local_0038)  ' @0x12c
    If (((global_0042 = 0) And (global_0044 = 0))) = False Then GoTo @0x25c  ' 保留標籤：target_mid_stmt；@0x178
    local_0046 = 1  ' @0x190
    local_004a = local_0038  ' @0x19a
    For local_004e = local_0030 To 1 Step (-1)  ' @0x1a4
        local_0052 = (local_004a / local_004e)  ' @0x1be
        local_004a = (local_004a - 1)  ' @0x1ce
        local_0046 = (local_0046 * local_0052)  ' @0x1de
    Next local_004e  ' @0x1ee
    local_0058.prop_00 = ((((local_0030 & " of ") & local_0030) & "  -  One in ") & Format$(local_0046, "###,###,###"))  ' @0x1fa
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x258
    If ((global_0044 = 1)) = False Then GoTo @0x352  ' 保留標籤：unreachable_part
    local_0046 = 1  ' @0x26a
    If ((local_0038 = 9)) Then  ' @0x274
        local_0038 = 10
    End If
    For local_004e = local_0030 To 1 Step (-1)  ' @0x28c
        local_0046 = (local_0046 * local_0038)  ' @0x2a6
    Next local_004e  ' @0x2b6
    local_0058.prop_00 = ((((local_0030 & " of ") & local_0030) & "  -  One in ") & Format$(local_0046, "###,###,###"))  ' @0x2c2
    local_005e.prop_00 = "       (Repeats Allowed)"  ' @0x320
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x34e
    If ((global_0042 = 1)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    local_0046 = global_0062  ' @0x360
    local_004a = local_0038  ' @0x36c
    For local_004e = local_0030 To 2 Step (-1)  ' @0x376
        local_0052 = (local_004a / local_004e)  ' @0x390
        local_004a = (local_004a - 1)  ' @0x3a0
        local_0046 = (local_0046 * local_0052)  ' @0x3b0
    Next local_004e  ' @0x3c0
    local_0058.prop_00 = ((((local_0030 & " of ") & local_0030) & "  -  One in ") & Format$(local_0046, "###,###,###"))  ' @0x3cc
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

