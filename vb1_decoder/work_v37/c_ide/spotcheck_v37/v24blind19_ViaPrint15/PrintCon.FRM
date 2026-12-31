VERSION 2.00
Begin Form PrintConfig
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   1
   Caption         =   "Label Print Configuration"
   ClientHeight    =   5295
   ClientLeft      =   2445
   ClientTop       =   1665
   ClientWidth     =   4695
   ControlBox      =   0   'False
   Height          =   5295
   Left            =   2445
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1665
   Width           =   4695
   Begin CommandButton Command3
      Caption         =   "&Set Conditional Fields"
      Height          =   465
      Left            =   360
      TabIndex        =   8
      Top             =   4740
      Width           =   3885
   End
   Begin TextBox TextWhichRecord
      Alignment       =   2
      Height          =   315
      Left            =   2160
      MultiLine       =   -1   'True
      TabIndex        =   7
      Text            =   "1"
      Top             =   4320
      Width           =   525
   End
   Begin PictureBox Picture1
      Height          =   3315
      Left            =   930
      ScaleMode       =   1
      TabIndex        =   5
      Top             =   480
      Width           =   2805
   End
   Begin TextBox TextToPrint
      Alignment       =   2
      Height          =   315
      Left            =   2160
      MultiLine       =   -1   'True
      TabIndex        =   2
      Text            =   "All"
      Top             =   3960
      Width           =   525
   End
   Begin CommandButton Command2
      Cancel          =   -1   'True
      Caption         =   "&Cancel"
      Height          =   675
      Left            =   3720
      TabIndex        =   1
      Top             =   3960
      Width           =   915
   End
   Begin CommandButton Command1
      Caption         =   "&Okay"
      Default         =   -1   'True
      Height          =   675
      Left            =   2760
      TabIndex        =   0
      Top             =   3960
      Width           =   915
   End
   Begin Label Label5
      BackColor       =   &H00C0C0C0&
      Caption         =   "Start at Record #"
      Height          =   225
      Left            =   600
      TabIndex        =   4
      Top             =   4380
      Width           =   1545
   End
   Begin Label Label3
      BackColor       =   &H00C0C0C0&
      Caption         =   "Start printing at which label position?"
      Height          =   225
      Left            =   690
      TabIndex        =   6
      Top             =   150
      Width           =   3255
   End
   Begin Label Label1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Print How Many Labels?"
      Height          =   225
      Left            =   30
      TabIndex        =   3
      Top             =   4020
      Width           =   2115
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [PrintConfig] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [PrintConfig] [event-tail] ff23 000000000000000000000000b9450000000000008145000000000000000000000000000000000000000000000000 (raw, not a design property)
' [PrintConfig] [no-picture] Icon sentinel len=-1 (not set at design time)
' [PrintConfig] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command3] [event-tail] ff11 49450000000000000000000000000000000000000000 (raw, not a design property)
' [TextWhichRecord] [event-tail] ff17 0000000000009946000000000000000000000000d146000000000000000000000000 (raw, not a design property)
' [Picture1] [event-tail] ff19 0000000000000000000000000000000000000000000000000000f14500000000000000000000 (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [TextToPrint] [event-tail] ff17 00000000000029460000000000000000000000006146000000000000000000000000 (raw, not a design property)
' [Command2] [event-tail] ff11 11450000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 d9440000000000000000000000000000000000000000 (raw, not a design property)
' [Label5] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0028.prop_08 = 11  ' @0x2
    If ((Val(var_seg17_002c.prop_0b) > 0#)) Then  ' @0x12
        local_0034 = (var_seg17_0030 + var_seg17_0032)  ' @0x2a
        local_0034 = ((var_seg17_0036 - local_0034) / var_seg17_0038)  ' @0x3c
        If ((Val(var_seg17_002c.prop_0b) < (local_0034 * global_003a))) Then  ' @0x54
            global_003c = Val(var_seg17_002c.prop_0b)  ' @0x7a
        ElseIf ((global_003e = 0)) Then  ' @0x94
            var_seg17_002c.prop_0b = "All"  ' @0xa4
            global_003c = 200  ' @0xbc
        Else
            global_003c = Val(var_seg17_002c.prop_0b)  ' @0xce
        End If
    Else
        var_seg17_002c.prop_0b = "All"  ' @0xf0
        global_003c = 200  ' @0x108
    End If
    If ((Val(var_seg17_0042.prop_0b) > 0#)) Then  ' @0x116
        global_0046 = Val(var_seg17_0042.prop_0b)  ' @0x12e
    Else
        var_seg17_0042.prop_0b = "1"  ' @0x148
        global_0046 = 1  ' @0x15e
    End If
    global_004a.method_vt30()  ' @0x16a；vtable offset 0x30 method，名稱未定
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0028.prop_08 = 11  ' @0x17a
    global_004a.method_vt30()  ' @0x18a；vtable offset 0x30 method，名稱未定
End Sub

Sub Command3_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0028.prop_08 = 11  ' @0x19a
    global_004e.method_15(1)  ' @0x1aa；method_15 推定 Show（Tier B 名稱）
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0028.prop_08 = (0)  ' @0x1d2
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_004a.prop_05 = ((global_0028.prop_02 - global_004a.prop_07) / 2)  ' @0x1e8
    global_004a.prop_06 = ((global_0028.prop_03 - global_004a.prop_08) / 2)  ' @0x20c
    local_0050 = (var_seg17_0030 + var_seg17_0032)  ' @0x230
    local_0050 = ((var_seg17_0036 - local_0050) / var_seg17_0038)  ' @0x242
    var_seg17_0054.prop_21 = (-1)  ' @0x25a
    var_seg17_001a = var_seg17_0054.prop_01  ' @0x26a
    For local_0058 = 1 To (global_003a - 1)  ' @0x27a
        var_seg17_0054.Line (((var_seg17_0054.prop_07 / global_003a) * local_0058), 0#), (((var_seg17_0054.prop_07 / global_003a) * local_0058), var_seg17_0054.prop_08), QBColor(0)  ' @0x290
    Next local_0058  ' @0x2ea
    For local_0058 = 1 To (local_0050 - 1#)  ' @0x2f6
        var_seg17_0054.Line (0#, ((var_seg17_0054.prop_08 / local_0050) * local_0058)), (var_seg17_0054.prop_07, ((var_seg17_0054.prop_08 / local_0050) * local_0058)), QBColor(0)  ' @0x30e
    Next local_0058  ' @0x368
    global_005a = 1  ' @0x374
    If ((global_003c = 0)) Then  ' @0x37c
        global_003c = 200
    End If
    var_seg17_0054.prop_1d = 3  ' @0x392
    var_seg17_001e = ((var_seg17_0054.prop_07 / (global_003a * 2)) * global_005a)  ' @0x3a0
    var_seg17_0022 = ((var_seg17_0054.prop_08 / (local_0050 * 2#)) * 1)  ' @0x3c8
    var_seg17_0054.Circle ((var_seg17_001e, var_seg17_0022)), (var_seg17_0054.prop_08 / (local_0050 * 3#)), QBColor(0)  ' @0x3ee
    If ((global_003c = 200)) = False Then GoTo @0x44c  ' 保留標籤：target_mid_stmt；@0x424；Str$（dispatch id45）
    var_seg17_002c.prop_0b = "All"
    GoTo Label_0460  ' 保留標籤：user_goto_or_exit_unknown
    var_seg17_002c.prop_0b = LTrim$(Str$(global_003c))
    Label_0460:  ' 保留標籤（結構化證據不足）
    If ((global_003e = 0)) Then  ' @0x460
        var_seg17_0042.prop_09 = (0)  ' @0x46e
        var_seg17_005e.prop_0a = (0)  ' @0x47c
        var_seg17_0064.prop_09 = (0)  ' @0x48a
    End If
End Sub

Sub Picture1_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（PictureBox（推定），index 13）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_0070 = (var_seg17_0030 + var_seg17_0032)  ' @0x4a4
    local_0070 = ((var_seg17_0036 - local_0070) / var_seg17_0038)  ' @0x4b6
    For local_0072 = 0 To (global_003a - 1)  ' @0x4ce
        If (((local_006c > (var_seg17_0054.prop_07 / global_003a)) And (local_006c < ((var_seg17_0054.prop_07 / global_003a) * (local_0072 + 1))))) Then  ' @0x4e4
            local_0074 = local_0072  ' @0x52e
            GoTo Label_054e  ' 保留標籤：user_goto_or_exit_unknown；@0x538
        End If
    Next local_0072  ' @0x542
    Label_054e:  ' 保留標籤（結構化證據不足）
    For local_0072 = 0 To (local_0070 - 1#)  ' @0x54e
        If (((local_006e > (var_seg17_0054.prop_08 / local_0070)) And (local_006e < ((var_seg17_0054.prop_08 / local_0070) * (local_0072 + 1))))) Then  ' @0x566
            local_0076 = local_0072  ' @0x5b0
            GoTo Label_05d0  ' 保留標籤：user_goto_or_exit_unknown；@0x5ba
        End If
    Next local_0072  ' @0x5c4
    Label_05d0:  ' 保留標籤（結構化證據不足）
    var_seg17_0054.Circle ((var_seg17_001e, var_seg17_0022)), (var_seg17_0054.prop_08 / (local_0070 * 3#)), var_seg17_001a  ' @0x5d0
    var_seg17_001e = (((var_seg17_0054.prop_07 / global_003a) / 2) + ((var_seg17_0054.prop_07 / global_003a) * local_0074))  ' @0x606
    var_seg17_0022 = (((var_seg17_0054.prop_08 / local_0070) / 2) + ((var_seg17_0054.prop_08 / local_0070) * local_0076))  ' @0x646
    global_005a = ((local_0070 * local_0074) + (local_0076 + 1))  ' @0x686
    var_seg17_0054.Circle ((var_seg17_001e, var_seg17_0022)), (var_seg17_0054.prop_08 / (local_0070 * 3#)), QBColor(0)  ' @0x6aa
End Sub

Sub TextToPrint_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Len(var_seg17_002c.prop_0b) > (0))) Then  ' @0x6e8
        var_seg17_002c.prop_19 = (0)  ' @0x702
        var_seg17_002c.prop_1a = Len(var_seg17_002c.prop_0b)  ' @0x710
    End If
End Sub

Sub TextToPrint_LostFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Val(var_seg17_002c.prop_0b) > 0#)) Then  ' @0x734
        local_0078 = (var_seg17_0030 + var_seg17_0032)  ' @0x74c
        local_0078 = ((var_seg17_0036 - local_0078) / var_seg17_0038)  ' @0x75e
        If ((Val(var_seg17_002c.prop_0b) < (local_0078 * global_003a))) Then  ' @0x776
            GoTo Label_07d0  ' 空 Then 本體（原 GoTo join）
        ElseIf ((global_003e = 0)) Then  ' @0x7a2
            var_seg17_002c.prop_0b = "All"  ' @0x7b0
        End If
    Else
        var_seg17_002c.prop_0b = "All"  ' @0x7d6
    End If
End Sub

Sub TextWhichRecord_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Len(var_seg17_0042.prop_0b) > (0))) Then  ' @0x7fa
        var_seg17_0042.prop_19 = (0)  ' @0x814
        var_seg17_0042.prop_1a = Len(var_seg17_0042.prop_0b)  ' @0x822
    End If
End Sub

Sub TextWhichRecord_LostFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Val(var_seg17_0042.prop_0b) > 0#)) Then  ' @0x846
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        var_seg17_0042.prop_0b = "1"  ' @0x864
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

