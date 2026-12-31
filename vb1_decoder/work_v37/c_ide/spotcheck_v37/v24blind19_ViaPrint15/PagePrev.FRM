VERSION 2.00
Begin Form PagePreview
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Label Preview"
   ClientHeight    =   6375
   ClientLeft      =   2685
   ClientTop       =   1680
   ClientWidth     =   6000
   ControlBox      =   0   'False
   Height          =   6375
   Left            =   2685
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   5
   Top             =   1680
   Width           =   6000
   Begin PictureBox Picture1
      BackColor       =   &H00E0FFFF&
      BorderStyle     =   0
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "TimesNewRomanPS"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   5325
      Left            =   390
      ScaleMode       =   5
      TabIndex        =   1
      TabStop         =   0   'False
      Top             =   390
      Width           =   4155
   End
   Begin CommandButton Command1
      Caption         =   "&Okay"
      Height          =   375
      Left            =   4920
      TabIndex        =   0
      Top             =   480
      Width           =   1005
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Font reproduction is usually not exact.  This preview is approximate."
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00FF0000&
      Height          =   255
      Left            =   60
      TabIndex        =   2
      Top             =   6150
      Width           =   5895
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [PagePreview] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [PagePreview] [event-tail] ff23 000000000000000000000000093d000000000000d13c000000000000000000000000000000000000000000000000 (raw, not a design property)
' [PagePreview] [no-picture] Icon sentinel len=-1 (not set at design time)
' [PagePreview] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Command1] [event-tail] ff11 993c0000000000000000000000000000000000000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.prop_08 = 11  ' @0x2
    global_0020.method_vt30()  ' @0x12；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.prop_08 = (0)  ' @0x22
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_0022 = 0)) Then  ' @0x38
        Call PagePreview_Proc3()  ' @0x46
    Else
        Call PagePreview_Proc4()  ' @0x54
    End If
End Sub

Sub PagePreview_Proc3()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
End Sub

Sub PagePreview_Proc4()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_0024 = 3#  ' @0x70
    local_0026 = 3#  ' @0x78
    local_0028 = 0.25#  ' @0x80
    global_0020.prop_05 = ((global_001c.prop_02 - global_0020.prop_07) / 2)  ' @0x90
    global_0020.prop_06 = ((global_001c.prop_03 - global_0020.prop_08) / 2)  ' @0xb4
    var_seg12_002e.prop_08 = (var_seg12_002a / local_0024)  ' @0xd8
    var_seg12_002e.prop_07 = (var_seg12_0032 / local_0024)  ' @0xee
    global_0020.prop_20 = (-1)  ' @0x104
    global_0020.Line ((var_seg12_002e.prop_05 - 0.06#), var_seg12_002e.prop_06), ((var_seg12_002e.prop_05 - 0.06#), (var_seg12_002e.prop_06 + var_seg12_002e.prop_08)), QBColor(0)  ' @0x114
    global_0020.Line (var_seg12_002e.prop_05, (var_seg12_002e.prop_06 - 0.06#)), ((var_seg12_002e.prop_05 + var_seg12_002e.prop_07), (var_seg12_002e.prop_06 - 0.06#)), QBColor(0)  ' @0x178
    For local_0034 = 0# To 11  ' @0x1dc
        global_0020.Line ((var_seg12_002e.prop_05 - 0.06#), (var_seg12_002e.prop_06 + (local_0034 / local_0024))), ((var_seg12_002e.prop_05 - 0.01#), (var_seg12_002e.prop_06 + (local_0034 / local_0024))), QBColor(0)  ' @0x1f0
        global_0020.prop_13 = (var_seg12_002e.prop_05 - 0.26#)  ' @0x26a
        global_0020.prop_14 = ((var_seg12_002e.prop_06 + (local_0034 / local_0024)) - 0.07#)  ' @0x28a
        If ((local_0034 > 0#)) Then  ' @0x2ba
            global_0020.Print local_0034
        End If
    Next local_0034  ' @0x2d6
    For local_0034 = 0.5# To 10.5#  ' @0x2e2
        global_0020.Line ((var_seg12_002e.prop_05 - 0.06#), (var_seg12_002e.prop_06 + (local_0034 / local_0024))), ((var_seg12_002e.prop_05 - 0.03#), (var_seg12_002e.prop_06 + (local_0034 / local_0024))), QBColor(0)  ' @0x304
    Next local_0034  ' @0x37e
    For local_0034 = 0# To 8.5#  ' @0x38a
        global_0020.Line ((var_seg12_002e.prop_05 + (local_0034 / local_0024)), (var_seg12_002e.prop_06 - 0.06#)), ((var_seg12_002e.prop_05 + (local_0034 / local_0024)), (var_seg12_002e.prop_06 - 0.01#)), QBColor(0)  ' @0x3a2
        global_0020.prop_13 = ((var_seg12_002e.prop_05 + (local_0034 / local_0024)) - 0.08#)  ' @0x41c
        global_0020.prop_14 = (var_seg12_002e.prop_06 - 0.21#)  ' @0x44c
        If ((local_0034 > 0#)) Then  ' @0x46c
            global_0020.Print local_0034
        End If
    Next local_0034  ' @0x488
    For local_0034 = 0.5# To 8.5#  ' @0x494
        global_0020.Line ((var_seg12_002e.prop_05 + (local_0034 / local_0024)), (var_seg12_002e.prop_06 - 0.06#)), ((var_seg12_002e.prop_05 + (local_0034 / local_0024)), (var_seg12_002e.prop_06 - 0.03#)), QBColor(0)  ' @0x4b6
    Next local_0034  ' @0x530
    global_0020.prop_20 = (0)  ' @0x53c
    local_003a = (var_seg12_0036 + var_seg12_0038)  ' @0x54a
    local_003a = ((var_seg12_002a - local_003a) / var_seg12_003c)  ' @0x55c
    For local_003e = 0 To (global_0040 - 1)  ' @0x574
        For local_0042 = 1 To Int(local_003a)  ' @0x58a
            local_0044 = (local_0044 + 1)  ' @0x5a0
            If ((local_0044 >= global_0046)) Then  ' @0x5ae
                For local_0048 = global_004a To 1 Step (-1)  ' @0x5be
                    local_0056 = ((var_seg12_004c + ctl_19(local_0048).prop_05) + (local_003e * (var_seg12_0052 + var_seg12_0054)))  ' @0x5d4
                    local_005a = ((var_seg12_0036 + ctl_19(local_0048).prop_06) + ((local_0042 - 1) * (var_seg12_003c + var_seg12_0058)))  ' @0x614
                    local_005c = ctl_19(local_0048).prop_07  ' @0x65a
                    local_005e = ctl_19(local_0048).prop_08  ' @0x676
                    If ((ctl_19(local_0048).prop_1f = 1)) Then  ' @0x692
                        var_seg12_002e.Line ((local_0056 / local_0024), (local_005a / local_0024)), (((local_0056 + local_005c) / local_0024), ((local_005a + local_005e) / local_0024)), ctl_19(local_0048).prop_03 B  ' @0x6b2
                    End If
                    var_seg12_002e.Line ((local_0056 / local_0024), (local_005a / local_0024)), (((local_0056 + local_005c) / local_0024), ((local_005a + local_005e) / local_0024)), 0 B  ' @0x716
                Next local_0048  ' @0x764
                For local_0048 = 1 To global_0060  ' @0x770
                    local_0056 = ((var_seg12_004c + ctl_16(local_0048).prop_05) + (local_003e * (var_seg12_0052 + var_seg12_0054)))  ' @0x782
                    local_005a = ((var_seg12_0036 + ctl_16(local_0048).prop_06) + ((local_0042 - 1) * (var_seg12_003c + var_seg12_0058)))  ' @0x7c2
                    local_005c = ctl_16(local_0048).prop_07  ' @0x808
                    local_005e = ctl_16(local_0048).prop_08  ' @0x824
                    var_seg12_002e.Line ((local_0056 / local_0024), (local_005a / local_0024)), (((local_0056 + local_005c) / local_0024), ((local_005a + local_005e) / local_0024)), 0 B  ' @0x840
                Next local_0048  ' @0x88e
                If (global_0062) Then  ' @0x89a
                    If ((global_0062 > 0)) Then  ' @0x8a4
                        var_seg12_002e.Line ((((var_seg12_004c + var_seg12_0064) + (local_003e * (var_seg12_0052 + var_seg12_0054))) / local_0024), (((var_seg12_0036 + var_seg12_0066) + ((local_0042 - 1) * (var_seg12_003c + var_seg12_0058))) / local_0024)), (((((var_seg12_004c + global_0050.prop_0e.prop_07) - var_seg12_0068) + (local_003e * (var_seg12_0052 + var_seg12_0054))) / local_0024), ((((var_seg12_0036 + global_0050.prop_0e.prop_08) - var_seg12_006a) + ((local_0042 - 1) * (var_seg12_003c + var_seg12_0058))) / local_0024)), 0 B  ' @0x8b2
                    End If
                    If ((global_0062 > 1)) Then  ' @0x9c0
                        var_seg12_002e.Line ((((var_seg12_004c + var_seg12_006c) + (local_003e * (var_seg12_0052 + var_seg12_0054))) / local_0024), (((var_seg12_0036 + var_seg12_006e) + ((local_0042 - 1) * (var_seg12_003c + var_seg12_0058))) / local_0024)), (((((var_seg12_004c + global_0050.prop_0e.prop_07) - var_seg12_0070) + (local_003e * (var_seg12_0052 + var_seg12_0054))) / local_0024), ((((var_seg12_0036 + global_0050.prop_0e.prop_08) - var_seg12_0072) + ((local_0042 - 1) * (var_seg12_003c + var_seg12_0058))) / local_0024)), 0 B  ' @0x9ce
                    End If
                End If
                For local_0048 = global_0074 To 1 Step (-1)  ' @0xae0
                    var_seg12_002e.prop_0d = ctl_20(local_0048).prop_0d  ' @0xaf6
                    var_seg12_002e.prop_0e = ctl_20(local_0048).prop_0e  ' @0xb16
                    var_seg12_002e.prop_0f = ctl_20(local_0048).prop_0f  ' @0xb34
                    var_seg12_002e.prop_11 = ctl_20(local_0048).prop_11  ' @0xb52
                    var_seg12_002e.prop_04 = ctl_20(local_0048).prop_04  ' @0xb70
                    var_seg12_002e.prop_0c = ctl_20(local_0048).prop_0c  ' @0xb8e
                    var_seg12_002e.prop_0d = (ctl_20(local_0048).prop_0d / local_0026)  ' @0xbac
                    var_seg12_002e.prop_14 = (((var_seg12_004c + ctl_20(local_0048).prop_05) + (local_003e * (var_seg12_0052 + var_seg12_0054))) / local_0024)  ' @0xbd4
                    var_seg12_002e.prop_15 = (((var_seg12_0036 + ctl_20(local_0048).prop_06) + ((local_0042 - 1) * (var_seg12_003c + var_seg12_0058))) / local_0024)  ' @0xc20
                    var_seg12_002e.prop_04 = ctl_20(local_0048).prop_04  ' @0xc72
                    var_seg12_002e.Print var_seg12_0076(local_0048)  ' @0xc90
                Next local_0048  ' @0xca6
                For local_0048 = global_007c To 1 Step (-1)  ' @0xcb2
                    local_007e = ctl_17(local_0048).prop_17  ' @0xcc8
                    var_seg12_0080 = ctl_17(local_0048).prop_0d  ' @0xce4
                    local_0082 = ctl_17(local_0048).prop_11  ' @0xd00
                    local_0084 = ctl_17(local_0048).prop_0f  ' @0xd1c
                    local_0086 = ctl_17(local_0048).prop_0e  ' @0xd38
                    var_seg12_002e.prop_0d = ctl_17(local_0048).prop_12  ' @0xd54
                    var_seg12_002e.prop_0e = ctl_17(local_0048).prop_0e  ' @0xd72
                    var_seg12_002e.prop_11 = ctl_17(local_0048).prop_11  ' @0xd90
                    var_seg12_002e.prop_0f = ctl_17(local_0048).prop_0f  ' @0xdae
                    var_seg12_002e.prop_0c = ctl_17(local_0048).prop_0d  ' @0xdcc
                    var_seg12_002e.prop_0d = ctl_17(local_0048).prop_12  ' @0xdea
                    global_0050.prop_0b = ctl_17(local_0048).prop_12  ' @0xe08
                    global_0050.prop_0b = ctl_17(local_0048).prop_0e  ' @0xe2a
                    global_0050.prop_0b = ctl_17(local_0048).prop_11  ' @0xe4c
                    global_0050.prop_0b = ctl_17(local_0048).prop_0f  ' @0xe6e
                    global_0050.prop_0b = ctl_17(local_0048).prop_0d  ' @0xe90
                    global_0050.prop_0b = ctl_17(local_0048).prop_12  ' @0xeb2
                    local_0088 = ((ctl_17(local_0048).prop_08 - global_0050.prop_0b.TextHeight("Test")) / 2)  ' @0xed4
                    local_0056 = (((var_seg12_004c - local_008a) + ctl_17(local_0048).prop_05) + (local_003e * (var_seg12_0052 + var_seg12_0054)))  ' @0xf1a
                    local_005a = (((local_0088 + (var_seg12_0036 - local_008c)) + ctl_17(local_0048).prop_06) + ((local_0042 - 1) * (var_seg12_003c + var_seg12_0058)))  ' @0xf60
                    local_008e = 0  ' @0xfb2
                    local_0096 = (local_0056 + (global_0050.prop_0b.TextWidth(var_seg12_0090(local_0048)) / 2#))  ' @0xfba
                    local_0098 = (local_005a + (global_0050.prop_0b.TextHeight("test") / 2#))  ' @0xfe6
                    local_009a = (global_0050.prop_0b.TextHeight("test") / 2#)  ' @0x1016
                    local_009c = (global_0050.prop_0b.TextWidth(var_seg12_0090(local_0048)) / 2#)  ' @0x103e
                    local_009e = (local_009a / local_009c)  ' @0x1062
                    local_00a0 = Atn(local_009e)  ' @0x1072
                    local_008e = ((180 / (22 / 7#)) * local_00a0)  ' @0x107e
                    If ((ctl_17(local_0048).prop_17 <> (0))) Then  ' @0x10a4
                        local_00a2 = (22 / 7#)  ' @0x10c4
                        local_00a4 = (ctl_17(local_0048).prop_07 / 2)  ' @0x10d4
                        For local_00a6 = (local_00a2 * 2#) To 0# Step (-0.0175#)  ' @0x10f6
                            local_008e = (local_008e + 1)  ' @0x111a
                            local_0056 = (local_0096 + (-(local_00a4 * Cos(local_00a6))))  ' @0x112a
                            local_005a = (local_0098 + (-(local_00a4 * Sin(local_00a6))))  ' @0x114a
                            If ((local_008e = ctl_17(local_0048).prop_17)) Then  ' @0x116a
                                GoTo Label_11ac  ' 保留標籤：user_goto_or_exit_unknown；@0x118e
                            End If
                        Next local_00a6  ' @0x119c
                    End If
                    Label_11ac:  ' 保留標籤（結構化證據不足）
                    local_00a8 = (ctl_17(local_0048).prop_12 / local_0024)  ' @0x11ac
                    Call seg5_Proc2(1, var_seg12_0090(local_0048), (local_0056 / local_0024), (local_005a / local_0024), local_00a8, local_0086, local_0084, local_0082, var_seg12_0080, local_007e)  ' @0x11d0
                Next local_0048  ' @0x121c
                local_00aa = (local_00aa + 1)  ' @0x1228
                If ((local_00aa = global_00ac)) Then  ' @0x1236
                    global_00ae = (-1)  ' @0x1246
                    GoTo Label_126a  ' 保留標籤：user_goto_or_exit_unknown；@0x1250
                End If
            End If
        Next local_0042  ' @0x125e
    Next local_003e  ' @0x126a
    global_0022 = 0  ' @0x1276
End Sub

