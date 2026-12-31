VERSION 2.00
Begin Form Hot_Due
   BackColor       =   &H00808080&
   BorderStyle     =   3
   Caption         =   "Lotto PC"
   ControlBox      =   0   'False
   Enabled         =   0   'False
   ForeColor       =   &H00000000&
   Height          =   4455
   Left            =   5055
   LinkTopic       =   "Form3"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   3645
   Visible         =   0   'False
   Width           =   4515
   Begin ListBox List1
      BackColor       =   &H00FFFFFF&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   2910
      Left            =   150
      TabIndex        =   1
      Top             =   780
      Width           =   4245
   End
   Begin CommandButton Donebutton
      Caption         =   "Done"
      Height          =   465
      Left            =   3090
      TabIndex        =   0
      Top             =   3840
      Width           =   975
   End
   Begin Label Label4
      BackColor       =   &H00808080&
      Caption         =   "Label4"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00C00000&
      Height          =   345
      Left            =   150
      TabIndex        =   5
      Top             =   3900
      Width           =   2685
   End
   Begin Label Label3
      BackColor       =   &H00808080&
      Caption         =   "Number Freq.  Number Freq."
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   345
      Left            =   240
      TabIndex        =   4
      Top             =   420
      Width           =   4185
   End
   Begin Label Label2
      Alignment       =   2
      BackColor       =   &H00808080&
      Caption         =   "Due"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   15
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00C00000&
      Height          =   345
      Left            =   2760
      TabIndex        =   3
      Top             =   30
      Width           =   825
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H00808080&
      Caption         =   "Hot"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   15
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H000000C0&
      Height          =   345
      Left            =   630
      TabIndex        =   2
      Top             =   30
      Width           =   885
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Hot_Due] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Hot_Due] [event-tail] ff23 000000000000000000000000e91e0000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Hot_Due] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Hot_Due] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [List1] [event-tail] ff12 000000000000000000000000000000000000211f00000000 (raw, not a design property)
' [Donebutton] [event-tail] ff8 b11e0000000000000000000000000000 (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Donebutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0032.prop_09 = -1  ' @0x2
    global_0036.prop_2e = 0  ' @0x10
    global_0036.prop_09 = 0  ' @0x1e
    global_0036.method_vt30()  ' @0x2c；vtable offset 0x30 method，名稱未定
    ctl_12(3).prop_0f = 0  ' @0x34
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0038 = 0)) Then  ' @0x54
        frame_words.method_21(((global_003e.prop_02 - global_0036.prop_07) / 2), ((global_003e.prop_03 - global_0036.prop_08) / 2))  ' @0x64；method_21 推定 Move（Tier B 名稱）
    End If
    If ((global_0040 = 9)) Then  ' @0xbc
        For local_0042 = 0 To global_0040  ' @0xca
            var_seg15_001a((local_0042 + 1)) = var_seg15_0046(local_0042)  ' @0xe0
            var_seg15_001a((local_0042 + 1)) = (var_seg15_001a((local_0042 + 1)) + ((local_0042 + 1) / 1000))  ' @0x102
        Next local_0042  ' @0x144
    Else
        For local_0042 = 1 To global_0040  ' @0x156
            var_seg15_001a(local_0042) = var_seg15_0046(local_0042)  ' @0x16c
            var_seg15_001a(local_0042) = (var_seg15_001a(local_0042) + (local_0042 / 1000))  ' @0x188
        Next local_0042  ' @0x1b4
    End If
    local_004c = 1  ' @0x1ca
    Label_01da:  ' 保留標籤（結構化證據不足）
    local_004c = (2 * local_004c)  ' @0x1da
    If ((local_004c < global_0040)) Then  ' @0x1ea
        GoTo Label_01da  ' 保留標籤：user_goto_or_exit_unknown
    End If
    Label_0206:  ' 保留標籤（結構化證據不足）
    local_004c = Int(((local_004c - 1) / 2))  ' @0x206
    If ((local_004c = 0)) Then  ' @0x220
        GoTo Label_0300  ' 空 Then 本體（原 GoTo join）
    Else
        For local_0050 = 1 To (global_0040 - local_004c)  ' @0x234
            local_0054 = local_0050  ' @0x250
            Label_0260:  ' 保留標籤（結構化證據不足）
            local_0058 = (local_0054 + local_004c)  ' @0x260
            If ((var_seg15_001a(local_0058) < var_seg15_001a(local_0054))) Then  ' @0x270
                local_005c = var_seg15_001a(local_0054)
                var_seg15_001a(local_0054) = var_seg15_001a(local_0058)  ' @0x2a2
                var_seg15_001a(local_0058) = local_005c  ' @0x2bc
                local_0054 = (local_0054 - local_004c)  ' @0x2d0
                If ((local_0054 > 0)) Then  ' @0x2e0
                    GoTo Label_0260  ' 保留標籤：user_goto_or_exit_unknown
                End If
            End If
        Next local_0050  ' @0x2f4
    End If
    Label_0300:  ' 保留標籤（結構化證據不足）
    GoTo Label_0206  ' 保留標籤：user_goto_or_exit_unknown；@0x300
    local_0060 = 9  ' @0x30c
    If ((global_0040 < 20)) Then  ' @0x316
        local_0060 = Int((global_0040 / 2#))
    End If
    If ((global_0040 = 9)) Then  ' @0x338
        local_0064 = 10  ' @0x346
    Else
        local_0064 = global_0040  ' @0x356
    End If
    For local_0042 = local_0064 To (local_0064 - local_0060) Step (-1)  ' @0x366
        local_0068 = Int(var_seg15_001a(local_0042))  ' @0x388
        local_006c = Int((((var_seg15_001a(local_0042) - local_0068) * 1000) + 0.5#))  ' @0x39e
        If ((local_0068 < 2)) Then  ' @0x3d4；method_2 推定 AddItem（Tier B 名稱）
            GoTo Label_0508  ' 空 Then 本體（原 GoTo join）
        Else
            If ((global_0040 = 9)) Then  ' @0x410
                local_006c = (local_006c - 1)
            End If
            global_0076 = local_0068  ' @0x42c
            For local_0078 = 1 To 6  ' @0x438
                If ((Len(global_0076) < 6)) Then  ' @0x44c
                    global_0076 = (" " & global_0076)
                End If
            Next local_0078  ' @0x474
            global_007c = local_006c  ' @0x480
            For local_0078 = 1 To 4  ' @0x48c
                If ((Len(global_007c) < 4)) Then  ' @0x4a0
                    global_007c = (" " & global_007c)
                End If
            Next local_0078  ' @0x4c8
            local_0072.method_2((global_007c & global_0076))  ' @0x4d4；method_2 推定 AddItem（Tier B 名稱）
        End If
    Next local_0042  ' @0x508
    local_0060 = 10  ' @0x514
    If ((global_0040 < 20)) Then  ' @0x51e
        local_0060 = Int((global_0040 / 2#))
    End If
    For local_0042 = 1 To local_0060  ' @0x540
        local_0068 = Int(var_seg15_001a(local_0042))  ' @0x554
        local_006c = Int((((var_seg15_001a(local_0042) - local_0068) * 1000) + 0.5#))  ' @0x56a
        If ((global_0040 = 9)) Then  ' @0x5a0
            local_006c = (local_006c - 1)
        End If
        global_0076 = local_0068  ' @0x5bc
        For local_0078 = 1 To 6  ' @0x5c8
            If ((Len(global_0076) < 6)) Then  ' @0x5dc
                global_0076 = (" " & global_0076)
            End If
        Next local_0078  ' @0x604
        global_007c = local_006c  ' @0x610
        For local_0078 = 1 To 6  ' @0x61c
            If ((Len(global_007c) < 6)) Then  ' @0x630
                global_007c = (" " & global_007c)
            End If
        Next local_0078  ' @0x658
        local_0072.prop_14((local_0042 - 1)) = (((local_0072.prop_14((local_0042 - 1)) + "  ") + global_007c) + global_0076)  ' @0x664
    Next local_0042  ' @0x6ae
    local_0082.prop_00 = ("File -  " & UCase$(global_007e))  ' @0x6ba
End Sub

Sub List1_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 9）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_0072.prop_13 = (-1)  ' @0x6ea
    local_0090.method_19()  ' @0x6fa
End Sub

