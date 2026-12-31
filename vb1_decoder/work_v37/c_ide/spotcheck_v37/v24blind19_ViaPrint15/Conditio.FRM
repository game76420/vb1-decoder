VERSION 2.00
Begin Form Conditional
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   1
   Caption         =   "Set Conditional Fields"
   ClientHeight    =   2715
   ClientLeft      =   1665
   ClientTop       =   1980
   ClientWidth     =   5955
   ControlBox      =   0   'False
   Height          =   2715
   Left            =   1665
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1980
   Width           =   5955
   Begin CommandButton Command2
      Cancel          =   -1   'True
      Caption         =   "&Cancel"
      Height          =   405
      Left            =   2910
      TabIndex        =   11
      Top             =   2160
      Width           =   1515
   End
   Begin CommandButton Command1
      Caption         =   "&Okay"
      Default         =   -1   'True
      Height          =   405
      Left            =   1260
      TabIndex        =   10
      Top             =   2160
      Width           =   1515
   End
   Begin TextBox TextCondition3
      BackColor       =   &H00E0FFFF&
      Height          =   345
      Left            =   4170
      TabIndex        =   9
      Top             =   1620
      Width           =   1665
   End
   Begin CheckBox Check3
      BackColor       =   &H00C0C0C0&
      Caption         =   "Print Label If:"
      Height          =   315
      Left            =   330
      TabIndex        =   7
      Top             =   1620
      Width           =   2745
   End
   Begin TextBox TextCondition2
      BackColor       =   &H00E0FFFF&
      Height          =   345
      Left            =   4170
      TabIndex        =   6
      Top             =   1170
      Width           =   1665
   End
   Begin CheckBox Check2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Print Label If:"
      Height          =   315
      Left            =   330
      TabIndex        =   4
      Top             =   1170
      Width           =   2745
   End
   Begin TextBox TextCondition1
      BackColor       =   &H00E0FFFF&
      Height          =   345
      Left            =   4170
      TabIndex        =   3
      Top             =   720
      Width           =   1665
   End
   Begin CheckBox Check1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Print Label If:"
      Height          =   315
      Left            =   330
      TabIndex        =   1
      Top             =   720
      Width           =   2745
   End
   Begin ComboBox Combo1
      BackColor       =   &H00E0FFFF&
      Height          =   300
      Left            =   720
      TabIndex        =   0
      Text            =   "Combo1"
      Top             =   180
      Width           =   4485
   End
   Begin Label LabCon3
      BackColor       =   &H00C0C0C0&
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      Height          =   195
      Left            =   60
      TabIndex        =   14
      Top             =   1680
      Width           =   195
   End
   Begin Label LabCon2
      BackColor       =   &H00C0C0C0&
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      Height          =   195
      Left            =   60
      TabIndex        =   13
      Top             =   1230
      Width           =   195
   End
   Begin Label LabCon1
      BackColor       =   &H00C0C0C0&
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      Height          =   195
      Left            =   60
      TabIndex        =   12
      Top             =   780
      Width           =   195
   End
   Begin Label Label3
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "equals"
      Height          =   345
      Left            =   3450
      TabIndex        =   8
      Top             =   1680
      Width           =   675
   End
   Begin Label Label2
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "equals"
      Height          =   345
      Left            =   3450
      TabIndex        =   5
      Top             =   1230
      Width           =   675
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "equals"
      Height          =   345
      Left            =   3450
      TabIndex        =   2
      Top             =   780
      Width           =   675
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Conditional] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Conditional] [event-tail] ff23 000000000000000000000000494b000000000000114b000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Conditional] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Conditional] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command2] [event-tail] ff11 d94a0000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 a14a0000000000000000000000000000000000000000 (raw, not a design property)
' [TextCondition3] [event-tail] ff17 614c00000000994c0000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Check3] [event-tail] ff11 314a0000000000000000000000000000000000000000 (raw, not a design property)
' [TextCondition2] [event-tail] ff17 f14b00000000294c0000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Check2] [event-tail] ff11 f9490000000000000000000000000000000000000000 (raw, not a design property)
' [TextCondition1] [event-tail] ff17 814b00000000b94b0000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Check1] [event-tail] ff11 c1490000000000000000000000000000000000000000 (raw, not a design property)
' [Combo1] [event-tail] ff11 0000694a000000000000000000000000000000000000 (raw, not a design property)
' [LabCon3] [event-tail] ff0  (raw, not a design property)
' [LabCon2] [event-tail] ff0  (raw, not a design property)
' [LabCon1] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Check1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CheckBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (global_001e) Then  ' @0x2
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    ElseIf ((var_seg20_0022.prop_13 = (0))) Then  ' @0x10
        var_seg20_0022.prop_00 = "Print Label If:"  ' @0x24
        var_seg20_0028.prop_0b = ""  ' @0x48
        var_seg20_002e.prop_03 = QBColor(7)  ' @0x5e
        If ((var_seg20_0034.prop_13 = 1)) Then  ' @0x6e
            var_seg20_001c = 2  ' @0x82
            var_seg20_002e.prop_03 = QBColor(7)  ' @0x8a
            var_seg20_003a.prop_03 = QBColor(7)  ' @0x9a
            var_seg20_0040.prop_03 = QBColor(12)  ' @0xaa
        ElseIf ((var_seg20_0046.prop_13 = 1)) Then  ' @0xc2
            var_seg20_001c = 3  ' @0xd6
            var_seg20_003a.prop_03 = QBColor(12)  ' @0xde
            var_seg20_0040.prop_03 = QBColor(7)  ' @0xf0
            var_seg20_002e.prop_03 = QBColor(7)  ' @0x100
        End If
    Else
        var_seg20_001c = 1  ' @0x11e
        var_seg20_002e.prop_03 = QBColor(12)  ' @0x126
        var_seg20_0040.prop_03 = QBColor(7)  ' @0x138
        var_seg20_003a.prop_03 = QBColor(7)  ' @0x148
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Check2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CheckBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (global_001e) Then  ' @0x164
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    ElseIf ((var_seg20_0034.prop_13 = (0))) Then  ' @0x172
        var_seg20_0034.prop_00 = "Print Label If:"  ' @0x186
        var_seg20_004c.prop_0b = ""  ' @0x1aa
        var_seg20_0040.prop_03 = QBColor(7)  ' @0x1c0
        If ((var_seg20_0022.prop_13 = 1)) Then  ' @0x1d0
            var_seg20_001c = 1  ' @0x1e4
            var_seg20_002e.prop_03 = QBColor(12)  ' @0x1ec
            var_seg20_0040.prop_03 = QBColor(7)  ' @0x1fe
            var_seg20_003a.prop_03 = QBColor(7)  ' @0x20e
        ElseIf ((var_seg20_0046.prop_13 = 1)) Then  ' @0x224
            var_seg20_001c = 3  ' @0x238
            var_seg20_003a.prop_03 = QBColor(12)  ' @0x240
            var_seg20_0040.prop_03 = QBColor(7)  ' @0x252
            var_seg20_002e.prop_03 = QBColor(7)  ' @0x262
        End If
    Else
        var_seg20_001c = 2  ' @0x280
        var_seg20_0040.prop_03 = QBColor(12)  ' @0x288
        var_seg20_002e.prop_03 = QBColor(7)  ' @0x29a
        var_seg20_003a.prop_03 = QBColor(7)  ' @0x2aa
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Check3_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CheckBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (global_001e) Then  ' @0x2c6
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    ElseIf ((var_seg20_0046.prop_13 = (0))) Then  ' @0x2d4
        var_seg20_0046.prop_00 = "Print Label If:"  ' @0x2e8
        var_seg20_0052.prop_0b = ""  ' @0x30c
        var_seg20_003a.prop_03 = QBColor(7)  ' @0x322
        If ((var_seg20_0022.prop_13 = 1)) Then  ' @0x332
            var_seg20_001c = 1  ' @0x346
            var_seg20_002e.prop_03 = QBColor(12)  ' @0x34e
            var_seg20_0040.prop_03 = QBColor(7)  ' @0x360
            var_seg20_003a.prop_03 = QBColor(7)  ' @0x370
        ElseIf ((var_seg20_0034.prop_13 = 1)) Then  ' @0x386
            var_seg20_001c = 2  ' @0x39a
            var_seg20_0040.prop_03 = QBColor(12)  ' @0x3a2
            var_seg20_002e.prop_03 = QBColor(7)  ' @0x3b4
            var_seg20_003a.prop_03 = QBColor(7)  ' @0x3c4
        End If
    Else
        var_seg20_001c = 3  ' @0x3e2
        var_seg20_003a.prop_03 = QBColor(12)  ' @0x3ea
        var_seg20_002e.prop_03 = QBColor(7)  ' @0x3fc
        var_seg20_0040.prop_03 = QBColor(7)  ' @0x40c
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Combo1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ComboBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_001e = 0)) Then  ' @0x428
        If (var_seg20_001c) = False Then GoTo @0x444  ' 保留標籤：target_mid_stmt；@0x436
        GoTo Label_053a  ' 保留標籤：branch_semantics_unverified；@0x440；Select dispatch 雙目標分支
        Select Case var_seg20_001c
        Case 1
            var_seg20_0022.prop_00 = ("Print Label If: " & var_seg20_005c((var_seg20_0058.prop_14 + 1)))  ' @0x450
        Case 2
            var_seg20_0034.prop_00 = ("Print Label If: " & var_seg20_005c((var_seg20_0058.prop_14 + 1)))  ' @0x49e
        Case 3
            var_seg20_0046.prop_00 = ("Print Label If: " & var_seg20_005c((var_seg20_0058.prop_14 + 1)))  ' @0x4ec
        Case Else
            GoTo Label_053a  ' 保留標籤：branch_semantics_unverified；@0x52a
        End Select
        Label_053a:  ' 保留標籤（結構化證據不足）
        var_seg20_001a = (var_seg20_0058.prop_14 + 1)  ' @0x53a
    End If
End Sub

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0062 = 0  ' @0x55c
    If ((var_seg20_0022.prop_13 = 1)) Then  ' @0x564
        If ((var_seg20_0022.prop_00 <> "Print Label If:")) Then  ' @0x578
            var_seg20_0064(1) = Right$(var_seg20_0022.prop_00, (Len(var_seg20_0022.prop_00) - 16))  ' @0x5a2
            var_seg20_006a(1) = RTrim$(var_seg20_0028.prop_0b)  ' @0x5d0
            global_0062 = (global_0062 + 1)  ' @0x5e6
        Else
            var_seg20_0064(1) = ""  ' @0x5fa
            var_seg20_006a(1) = ""  ' @0x60e
        End If
    Else
        var_seg20_0064(1) = ""  ' @0x62c
        var_seg20_006a(1) = ""  ' @0x640
    End If
    If ((var_seg20_0034.prop_13 = 1)) Then  ' @0x658
        If ((var_seg20_0034.prop_00 <> "Print Label If:")) Then  ' @0x66c
            var_seg20_0064(2) = Right$(var_seg20_0034.prop_00, (Len(var_seg20_0034.prop_00) - 16))  ' @0x696
            var_seg20_006a(2) = RTrim$(var_seg20_004c.prop_0b)  ' @0x6c4
            global_0062 = (global_0062 + 1)  ' @0x6da
        Else
            var_seg20_0064(2) = ""  ' @0x6ee
            var_seg20_006a(2) = ""  ' @0x702
        End If
    Else
        var_seg20_0064(2) = ""  ' @0x720
        var_seg20_006a(2) = ""  ' @0x734
    End If
    If ((var_seg20_0046.prop_13 = 1)) Then  ' @0x74c
        If ((var_seg20_0046.prop_00 <> "Print Label If:")) Then  ' @0x760
            var_seg20_0064(3) = Right$(var_seg20_0046.prop_00, (Len(var_seg20_0046.prop_00) - 16))  ' @0x78a
            var_seg20_006a(3) = RTrim$(var_seg20_0052.prop_0b)  ' @0x7b8
            global_0062 = (global_0062 + 1)  ' @0x7ce
        Else
            var_seg20_0064(3) = ""  ' @0x7e2
            var_seg20_006a(3) = ""  ' @0x7f6
        End If
    Else
        var_seg20_0064(3) = ""  ' @0x814
        var_seg20_006a(3) = ""  ' @0x828
    End If
    global_0072.method_vt30()  ' @0x840；vtable offset 0x30 method，名稱未定
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0072.method_vt30()  ' @0x850；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0076.prop_08 = (0)  ' @0x860
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0072.prop_05 = ((global_0076.prop_02 - global_0072.prop_07) / 2)  ' @0x876
    global_0072.prop_06 = ((global_0076.prop_03 - global_0072.prop_08) / 2)  ' @0x89a
    If ((var_seg20_001a = 0)) Then  ' @0x8c0
        var_seg20_001a = 1
    End If
    var_seg20_001c = 0  ' @0x8d4
    If ((var_seg20_0064(3) <> "")) Then  ' @0x8dc
        var_seg20_001c = 3  ' @0x8f6
        var_seg20_002e.prop_03 = QBColor(7)  ' @0x8fe
        var_seg20_0040.prop_03 = QBColor(7)  ' @0x90e
        var_seg20_003a.prop_03 = QBColor(12)  ' @0x91e
        global_001e = 1  ' @0x930
        var_seg20_0046.prop_13 = 1  ' @0x938
        global_001e = 0  ' @0x946
        var_seg20_0046.prop_00 = ("Print Label If: " & var_seg20_0064(3))  ' @0x94e
        var_seg20_0052.prop_0b = var_seg20_006a(3)  ' @0x97e
    End If
    If ((var_seg20_0064(2) <> "")) Then  ' @0x996
        var_seg20_001c = 2  ' @0x9b0
        var_seg20_002e.prop_03 = QBColor(7)  ' @0x9b8
        var_seg20_003a.prop_03 = QBColor(7)  ' @0x9c8
        var_seg20_0040.prop_03 = QBColor(12)  ' @0x9d8
        global_001e = 1  ' @0x9ea
        var_seg20_0034.prop_13 = 1  ' @0x9f2
        global_001e = 0  ' @0xa00
        var_seg20_0034.prop_00 = ("Print Label If: " & var_seg20_0064(2))  ' @0xa08
        var_seg20_004c.prop_0b = var_seg20_006a(2)  ' @0xa38
    End If
    If ((var_seg20_0064(1) <> "")) Then  ' @0xa50
        var_seg20_001c = 1  ' @0xa6a
        var_seg20_0040.prop_03 = QBColor(7)  ' @0xa72
        var_seg20_003a.prop_03 = QBColor(7)  ' @0xa82
        var_seg20_002e.prop_03 = QBColor(12)  ' @0xa92
        global_001e = 1  ' @0xaa4
        var_seg20_0022.prop_13 = 1  ' @0xaac
        global_001e = 0  ' @0xaba
        var_seg20_0022.prop_00 = ("Print Label If: " & var_seg20_0064(1))  ' @0xac2
        var_seg20_0028.prop_0b = var_seg20_006a(1)  ' @0xaf2
    End If
    If ((var_seg20_001c = 0)) Then  ' @0xb0a
        var_seg20_002e.prop_03 = QBColor(12)  ' @0xb18
        var_seg20_001c = 1  ' @0xb2a
    End If
    For local_0078 = 0 To (global_007a - 1)  ' @0xb36
        var_seg20_0058.method_2((((var_seg20_005c((local_0078 + 1)) & "          [") & var_seg20_007c((local_0078 + 1))) & "]"))  ' @0xb4c；method_2 推定 AddItem（Tier B 名稱）
        If ((var_seg20_0064(var_seg20_001c) = var_seg20_005c((local_0078 + 1)))) Then  ' @0xbae
            global_001e = 1  ' @0xbce
            var_seg20_0058.prop_14 = local_0078  ' @0xbd6
            local_0082 = 1  ' @0xbe6
            global_001e = 0  ' @0xbee
        End If
    Next local_0078  ' @0xbfa
    If ((local_0082 = 0)) Then  ' @0xc06
        global_001e = 1  ' @0xc14
        var_seg20_0058.prop_14 = (0)  ' @0xc1c
        global_001e = 0  ' @0xc2a
    End If
End Sub

Sub TextCondition1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg20_0022.prop_13 = (0))) Then  ' @0xc3e
        var_seg20_0028.prop_0b = ""
    End If
End Sub

Sub TextCondition1_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Len(var_seg20_0028.prop_0b) > (0))) Then  ' @0xc6e
        var_seg20_0028.prop_19 = (0)  ' @0xc88
        var_seg20_0028.prop_1a = Len(var_seg20_0028.prop_0b)  ' @0xc96
    End If
End Sub

Sub TextCondition2_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg20_0034.prop_13 = (0))) Then  ' @0xcba
        var_seg20_004c.prop_0b = ""
    End If
End Sub

Sub TextCondition2_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Len(var_seg20_004c.prop_0b) > (0))) Then  ' @0xcea
        var_seg20_004c.prop_19 = (0)  ' @0xd04
        var_seg20_004c.prop_1a = Len(var_seg20_004c.prop_0b)  ' @0xd12
    End If
End Sub

Sub TextCondition3_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg20_0046.prop_13 = (0))) Then  ' @0xd36
        var_seg20_0052.prop_0b = ""
    End If
End Sub

Sub TextCondition3_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Len(var_seg20_0052.prop_0b) > (0))) Then  ' @0xd66
        var_seg20_0052.prop_19 = (0)  ' @0xd80
        var_seg20_0052.prop_1a = Len(var_seg20_0052.prop_0b)  ' @0xd8e
    End If
End Sub

