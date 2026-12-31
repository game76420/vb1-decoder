VERSION 2.00
Begin Form PrintInform
   BackColor       =   &H00808080&
   BorderStyle     =   1
   Caption         =   "Print"
   ClientHeight    =   1605
   ClientLeft      =   3675
   ClientTop       =   3900
   ClientWidth     =   2325
   ControlBox      =   0   'False
   ForeColor       =   &H00000000&
   Height          =   1605
   Left            =   3675
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   3900
   Width           =   2325
   Begin CommandButton Command1
      Cancel          =   -1   'True
      Caption         =   "&Cancel"
      Height          =   345
      Left            =   600
      TabIndex        =   1
      Top             =   1050
      Width           =   1155
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H00808080&
      Caption         =   "Printing..."
      ForeColor       =   &H00FFFFFF&
      Height          =   285
      Left            =   90
      TabIndex        =   0
      Top             =   450
      Width           =   2145
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [PrintInform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [PrintInform] [event-tail] ff23 000000000000000000000000e93b000000000000793b000000000000000000000000000000000000213c00000000 (raw, not a design property)
' [PrintInform] [no-picture] Icon sentinel len=-1 (not set at design time)
' [PrintInform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command1] [event-tail] ff11 413b0000000000000000000000000000000000000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001a = (-1)  ' @0x2
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001e.prop_08 = (0)  ' @0x14
    global_0022.method_4()  ' @0x22
    If ((global_0024 = 1)) = False Then GoTo @0x52  ' 保留標籤：target_mid_stmt；@0x40
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x4e
    If ((global_0024 = 2)) = False Then GoTo @0x64  ' 保留標籤：unreachable_part
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x60
    If ((global_0024 = 3)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    Call PrintInform_Proc4(local_0026)  ' @0x72
    global_0022.method_vt30()  ' @0x7e；vtable offset 0x30 method，名稱未定
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0022.prop_05 = ((global_001e.prop_02 - global_0022.prop_07) / 2)  ' @0x92
    global_0022.prop_06 = ((global_001e.prop_03 - global_0022.prop_08) / 1.6#)  ' @0xb6
    If ((global_0024 = 1)) = False Then GoTo @0x12a  ' 保留標籤：target_mid_stmt；@0xe2
    global_0022.prop_02 = (("Printing " & var_seg11_0028) & "...")  ' @0xf0
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x126
    If ((global_0024 = 2)) = False Then GoTo @0x168  ' 保留標籤：unreachable_part
    global_0022.prop_02 = "Printing History..."  ' @0x138
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x164
    If ((global_0024 = 3)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    global_0022.prop_02 = "Printing Labels..."  ' @0x176
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    global_0022.prop_0b = (0)  ' @0x1ae
End Sub

Sub PrintInform_Proc4(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0x1c4
    global_001a = 0  ' @0x1ca
    local_0032 = 1  ' @0x1d2
    global_003a.prop_12 = global_0036.prop_0e.prop_1a  ' @0x1da
    local_003e = ((var_seg11_003c - global_003a.prop_10) / 2)  ' @0x1f0
    local_0042 = ((var_seg11_0040 - global_003a.prop_11) / 2)  ' @0x210
    local_0048 = (var_seg11_0044 + var_seg11_0046)  ' @0x230
    local_0048 = ((var_seg11_0040 - local_0048) / var_seg11_004a)  ' @0x242
    local_0056 = Escape(global_003a.prop_0b, var_seg11_004c, local_004e, var_seg11_0050, local_0052)  ' @0x25a；間接呼叫 id2 模板命中 desc=0x338
    If ((global_0058 = 1)) = False Then GoTo @0x312  ' 保留標籤：target_mid_stmt；@0x286
    local_005a = FreeFile()  ' @0x294
    Open (var_seg11_005c & var_seg11_005e) For mode_1 As #local_005a  ' @0x29c
    local_0060 = 1  ' @0x2b0
    Do Until ((local_0060 = global_0062))  ' @0x2b8；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
        Input #local_005a, var_seg11_0064  ' @0x2c8
        If (file_eof_id91(local_005a)) Then  ' @0x2da；Exit kind 0x3c（Exit For/Do 依目標推定）
            Exit Do ' kind3c 落點迴圈出口
        End If
        local_0060 = (local_0060 + 1)  ' @0x2ea
    Loop  ' @0x2f8
    If (file_eof_id91(local_005a)) = False Then GoTo Label_030e  ' 保留標籤：external_entry_into_body；@0x2fe
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified
    Label_030e:  ' 保留標籤（結構化證據不足）
    GoTo Label_0384  ' 保留標籤：branch_semantics_unverified；@0x30e
    If ((global_0058 = 2)) = False Then GoTo Label_0384  ' 保留標籤：unreachable_part
    global_0066 = ".DBF"  ' @0x320
    local_005a = FreeFile()  ' @0x334
    Open (var_seg11_005c & var_seg11_005e) For mode_32 As #local_005a  ' @0x33c
    local_0068 = 1  ' @0x350
    Do Until ((local_0068 = global_0062))  ' @0x358；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
        local_0068 = (local_0068 + 1)  ' @0x368
    Loop  ' @0x376
    Label_0384:  ' 保留標籤（結構化證據不足）
    Do
        Label_0384:  ' 保留標籤（結構化證據不足）
        global_003a.prop_12 = global_0036.prop_0e.prop_1a  ' @0x384
        global_003a.prop_15 = 3  ' @0x39a
        For local_006a = 0 To (global_006c - 1)  ' @0x3a8
            For local_004e = 1 To Int(local_0048)  ' @0x3be
                local_006e = (local_006e + 1)  ' @0x3d4
                If ((local_006e >= global_0070)) Then  ' @0x3e2
                    If ((global_0058 <> 0)) Then  ' @0x3f2
                        If ((global_0058 = 1)) = False Then GoTo @0x4de  ' 保留標籤：target_mid_stmt；@0x400
                        local_0072 = 0  ' @0x410
                        Do
                            var_seg11_0074(current_flag, 200)  ' partial @0x420；bare_array_fragment，降 partial（第十三輪 E）；bare 殘留未出現在下句渲染，降 partial（第十二輪 E）
                            For local_007a = 1 To global_007c  ' @0x432
                                Input #file, var_seg11_0074(local_007a)  ' @0x446
                                If (file_eof_id91(local_005a)) Then  ' @0x460
                                    local_007e = 1
                                    GoTo Label_0488  ' 保留標籤：user_goto_or_exit_unknown；@0x472
                                End If
                            Next local_007a  ' @0x47a
                            Label_0488:  ' 保留標籤（結構化證據不足）
                            On Error GoTo @0x1b88  ' @0x488
                            If ((local_007e And (local_0072 = 0))) Then  ' @0x490；Exit kind 0x3c（Exit For/Do 依目標推定）
                                Exit Do ' kind3c 落點迴圈出口
                            End If
                        Loop Until (local_0072)  ' @0x4aa；Loop Until 尾條件 kind31 假跳回頭
                        If ((local_007e And (local_0072 = 0))) Then  ' @0x4b6
                            global_001a = (-1)
                            GoTo Label_1546  ' 保留標籤：user_goto_or_exit_unknown；@0x4d2
                        End If
                        GoTo Label_057e  ' 保留標籤：branch_semantics_unverified；@0x4da
                        If ((global_0058 = 2)) = False Then GoTo Label_057e  ' 保留標籤：unreachable_part
                        local_0072 = 0  ' @0x4ee
                        Do
                            On Error GoTo @0x1c52  ' @0x4fe
                            local_0080 = local_0068  ' @0x506
                            local_0068 = (local_0068 + 1)  ' @0x512
                            If ((local_0068 > var_seg11_0084.field_1a36)) Then  ' @0x522
                                local_007e = 1
                                Exit Do ' kind3c 落點迴圈出口  ' @0x53e；Exit kind 0x3c（Exit For/Do 依目標推定）
                            End If
                        Loop Until (local_0072)  ' @0x546；Loop Until 尾條件 kind31 假跳回頭
                        If ((local_007e And (local_0072 = 0))) Then  ' @0x552
                            global_001a = (-1)
                            GoTo Label_1546  ' 保留標籤：user_goto_or_exit_unknown；@0x56e
                        End If
                    End If
                    Label_057e:  ' 保留標籤（結構化證據不足）
                    local_0086 = Timer()  ' @0x57e
                    If ((global_001a = (-1))) Then  ' @0x586
                        GoTo Label_1546  ' 保留標籤：user_goto_or_exit_unknown
                    End If
                    For local_0088 = global_008a To 1 Step (-1)  ' @0x59a
                        global_003a.prop_02 = QBColor(0)  ' @0x5b0
                        local_0092 = (((var_seg11_008c - local_003e) + ctl_19(local_0088).prop_05) + (local_006a * (var_seg11_008e + var_seg11_0090)))  ' @0x5c0
                        local_0096 = (((var_seg11_0044 - local_0042) + ctl_19(local_0088).prop_06) + ((local_004e - 1) * (var_seg11_004a + var_seg11_0094)))  ' @0x606
                        local_0098 = ctl_19(local_0088).prop_07  ' @0x652
                        local_009a = ctl_19(local_0088).prop_08  ' @0x66e
                        If ((ctl_19(local_0088).prop_08 < 0.02#)) Then  ' @0x68a
                            global_003a.prop_15 = 1  ' @0x6b4
                        End If
                        If ((ctl_19(local_0088).prop_1f = 1)) Then  ' @0x6c8
                            global_003a.Line (local_0092, local_0096), ((local_0092 + local_0098), (local_0096 + local_009a)), ctl_19(local_0088).prop_03 B  ' @0x6ea
                        End If
                        global_003a.Line (local_0092, local_0096), ((local_0092 + local_0098), (local_0096 + local_009a)), QBColor(0) B  ' @0x734
                        global_003a.prop_15 = 3  ' @0x766
                    Next local_0088  ' @0x774
                    For local_0088 = global_009c To 1 Step (-1)  ' @0x780
                        If ((UCase$(Right$(var_seg11_009e(local_0088), 3)) = "WMF")) Then  ' @0x796
                            local_0092 = (((var_seg11_008c - local_003e) + ctl_16(local_0088).prop_05) + (local_006a * (var_seg11_008e + var_seg11_0090)))  ' @0x7be
                            local_0096 = (((var_seg11_0044 - local_0042) + ctl_16(local_0088).prop_06) + ((local_004e - 1) * (var_seg11_004a + var_seg11_0094)))  ' @0x806
                            ctl_16(local_0088).prop_1a = 3  ' @0x854
                            local_0098 = ctl_16(local_0088).prop_18  ' @0x870
                            local_009a = ctl_16(local_0088).prop_19  ' @0x88e
                            global_003a.prop_0c = local_0092  ' @0x8ac
                            global_003a.prop_0d = local_0096  ' @0x8bc
                            global_003a.prop_12 = 3  ' @0x8ce
                            local_0092 = global_003a.prop_0c  ' @0x8de
                            local_0096 = global_003a.prop_0d  ' @0x8ee
                            Call seg6_Proc1(local_0088, local_009a, local_0098, local_0092, local_0096)  ' @0x900
                            ctl_16(local_0088).prop_1a = 1  ' @0x91e
                            global_003a.prop_12 = 5  ' @0x93a
                        Else
                            local_0092 = (((var_seg11_008c - local_003e) + ctl_16(local_0088).prop_05) + (local_006a * (var_seg11_008e + var_seg11_0090)))  ' @0x952
                            local_0096 = (((var_seg11_0044 - local_0042) + ctl_16(local_0088).prop_06) + ((local_004e - 1) * (var_seg11_004a + var_seg11_0094)))  ' @0x99a
                            local_0098 = ctl_16(local_0088).prop_07  ' @0x9e8
                            local_009a = ctl_16(local_0088).prop_08  ' @0xa06
                            local_00a6 = seg4_Proc1(ctl_16(local_0088), local_0092, local_0096, local_0098, local_009a)  ' @0xa24；間接呼叫 id2 模板命中 desc=0x100
                            ctl_16(local_0088).prop_1a = global_0036.prop_0e.prop_1a  ' @0xa88
                            ctl_16(local_0088).prop_1a = 1  ' @0xaac
                            global_003a.prop_12 = 5  ' @0xac8
                        End If
                    Next local_0088  ' @0xadc
                    global_003a.prop_12 = global_0036.prop_0e.prop_1a  ' @0xae8
                    If (global_00a8) Then  ' @0xafe
                        If ((global_00a8 > 0)) Then  ' @0xb08
                            global_003a.Line ((((local_006a * (var_seg11_008e + var_seg11_0090)) + var_seg11_00aa) + (var_seg11_008c - local_003e)), ((((local_004e - 1) * (var_seg11_004a + var_seg11_0094)) + var_seg11_00ac) + (var_seg11_0044 - local_0042))), (((((local_006a * (var_seg11_008e + var_seg11_0090)) + global_0036.prop_0e.prop_07) - var_seg11_00ae) + (var_seg11_008c - local_003e)), (((((local_004e - 1) * (var_seg11_004a + var_seg11_0094)) + global_0036.prop_0e.prop_08) - var_seg11_00b0) + (var_seg11_0044 - local_0042))), QBColor(0) B  ' @0xb18
                        End If
                        If ((global_00a8 > 1)) Then  ' @0xc14
                            global_003a.Line ((((local_006a * (var_seg11_008e + var_seg11_0090)) + var_seg11_00b2) + (var_seg11_008c - local_003e)), ((((local_004e - 1) * (var_seg11_004a + var_seg11_0094)) + var_seg11_00b4) + (var_seg11_0044 - local_0042))), (((((local_006a * (var_seg11_008e + var_seg11_0090)) + global_0036.prop_0e.prop_07) - var_seg11_00b6) + (var_seg11_008c - local_003e)), (((((local_004e - 1) * (var_seg11_004a + var_seg11_0094)) + global_0036.prop_0e.prop_08) - var_seg11_00b8) + (var_seg11_0044 - local_0042))), QBColor(0) B  ' @0xc24
                        End If
                    End If
                    For local_0088 = global_00ba To 1 Step (-1)  ' @0xd24
                        On Error GoTo @0x15e6  ' @0xd3a
                    Next local_0088  ' @0xd40
                    global_003a.prop_12 = global_0036.prop_0e.prop_1a  ' @0xd4c
                    For local_0088 = global_00bc To 1 Step (-1)  ' @0xd62
                        local_00be = ctl_17(local_0088).prop_17  ' @0xd78
                        var_seg11_00c0 = ctl_17(local_0088).prop_0d  ' @0xd94
                        local_00c2 = ctl_17(local_0088).prop_11  ' @0xdb0
                        local_00c4 = ctl_17(local_0088).prop_0f  ' @0xdcc
                        local_00c6 = ctl_17(local_0088).prop_0e  ' @0xde8
                        global_003a.prop_06 = ctl_17(local_0088).prop_12  ' @0xe04
                        global_003a.prop_07 = ctl_17(local_0088).prop_0e  ' @0xe22
                        global_003a.prop_0a = ctl_17(local_0088).prop_11  ' @0xe40
                        global_003a.prop_08 = ctl_17(local_0088).prop_0f  ' @0xe5e
                        global_003a.prop_05 = ctl_17(local_0088).prop_0d  ' @0xe7c
                        global_003a.prop_06 = ctl_17(local_0088).prop_12  ' @0xe9a
                        global_0036.prop_0b = ctl_17(local_0088).prop_12  ' @0xeb8
                        global_0036.prop_0b = ctl_17(local_0088).prop_0e  ' @0xeda
                        global_0036.prop_0b = ctl_17(local_0088).prop_11  ' @0xefc
                        global_0036.prop_0b = ctl_17(local_0088).prop_0f  ' @0xf1e
                        global_0036.prop_0b = ctl_17(local_0088).prop_0d  ' @0xf40
                        global_0036.prop_0b = ctl_17(local_0088).prop_12  ' @0xf62
                        local_00c8 = ((ctl_17(local_0088).prop_08 - global_0036.prop_0b.TextHeight("Test")) / 2)  ' @0xf84
                        local_0092 = (((var_seg11_008c - local_003e) + ctl_17(local_0088).prop_05) + (local_006a * (var_seg11_008e + var_seg11_0090)))  ' @0xfca
                        local_0096 = (((local_00c8 + (var_seg11_0044 - local_0042)) + ctl_17(local_0088).prop_06) + ((local_004e - 1) * (var_seg11_004a + var_seg11_0094)))  ' @0x1010
                        local_00ca = 0  ' @0x1062
                        local_00d2 = (local_0092 + (global_0036.prop_0b.TextWidth(var_seg11_00cc(local_0088)) / 2#))  ' @0x106a
                        local_00d4 = (local_0096 + (global_0036.prop_0b.TextHeight("test") / 2#))  ' @0x1096
                        local_00d6 = (global_0036.prop_0b.TextHeight("test") / 2#)  ' @0x10c6
                        local_00d8 = (global_0036.prop_0b.TextWidth(var_seg11_00cc(local_0088)) / 2#)  ' @0x10ee
                        local_00da = (local_00d6 / local_00d8)  ' @0x1112
                        local_00dc = Atn(local_00da)  ' @0x1122
                        local_00ca = ((180 / (22 / 7#)) * local_00dc)  ' @0x112e
                        If ((ctl_17(local_0088).prop_17 <> (0))) Then  ' @0x1154
                            local_00de = (22 / 7#)  ' @0x1176
                            local_00e0 = (global_0036.prop_0b.TextWidth(var_seg11_00cc(local_0088)) / 2#)  ' @0x1186
                            For local_00e2 = (local_00de * 2#) To 0# Step (-0.0175#)  ' @0x11ac
                                local_00ca = (local_00ca + 1)  ' @0x11d2
                                local_0092 = (local_00d2 + (-(local_00e0 * Cos(local_00e2))))  ' @0x11e2
                                local_0096 = (local_00d4 + (-(local_00e0 * Sin(local_00e2))))  ' @0x1202
                                If ((local_00ca = ctl_17(local_0088).prop_17)) Then  ' @0x1222
                                    GoTo Label_1266  ' 保留標籤：user_goto_or_exit_unknown；@0x1246
                                End If
                            Next local_00e2  ' @0x1254
                        End If
                        Label_1266:  ' 保留標籤（結構化證據不足）
                        global_003a.prop_02 = ctl_17(local_0088).prop_04  ' @0x1266
                        local_00e4 = ctl_17(local_0088).prop_12  ' @0x1284
                        Call seg5_Proc2(0, var_seg11_00cc(local_0088), local_0092, local_0096, local_00e4, local_00c6, local_00c4, local_00c2, var_seg11_00c0, local_00be)  ' @0x12a0
                    Next local_0088  ' @0x12d8
                    If (((((global_00e6 <> 21953) Or (global_00e8 <> 2539)) And (local_004e = 1)) And (local_006a = 0))) Then  ' @0x12e4
                        local_00ea = 1  ' @0x1316
                        global_003a.prop_02 = QBColor(0)  ' @0x131e
                        global_003a.prop_05 = global_0036.prop_0e.prop_0c  ' @0x132e
                        global_003a.prop_06 = 18  ' @0x1344
                        var_seg11_00ec = ((((((((((((((((((((Chr$(86) & Chr$(105)) & Chr$(97)) & Chr$(80)) & Chr$(114)) & Chr$(105)) & Chr$(110)) & Chr$(116)) & Chr$(32)) & Chr$(85)) & Chr$(110)) & Chr$(114)) & Chr$(101)) & Chr$(103)) & Chr$(105)) & Chr$(115)) & Chr$(116)) & Chr$(101)) & Chr$(114)) & Chr$(101)) & Chr$(100))  ' @0x1354
                        global_003a.prop_0c = (((((local_006a * (var_seg11_008e + var_seg11_0090)) + global_0036.prop_0e.prop_07) - var_seg11_00b6) + (var_seg11_008c - local_003e)) - global_003a.TextWidth(var_seg11_00ec))  ' @0x1400
                        global_003a.prop_0d = ((((((local_004e - 1) * (var_seg11_004a + var_seg11_0094)) + global_0036.prop_0e.prop_08) - var_seg11_00b8) + (var_seg11_0044 - local_0042)) - global_003a.TextHeight(var_seg11_00ec))  ' @0x145e
                        global_003a.Print var_seg11_00ec  ' @0x14c2
                        global_003a.prop_02 = QBColor(0)  ' @0x14d2
                    End If
                    local_00ee = (local_00ee + 1)  ' @0x14e6
                    If ((local_00ee = global_00f0)) Then  ' @0x14f4
                        global_001a = (-1)  ' @0x1504
                        GoTo Label_1546  ' 保留標籤：user_goto_or_exit_unknown；@0x150e
                    End If
                    If (local_007e) Then  ' @0x1518
                        global_001a = (-1)  ' @0x1522
                        GoTo Label_1546  ' 保留標籤：user_goto_or_exit_unknown；@0x152c
                    End If
                End If
            Next local_004e  ' @0x153a
            Label_1546:  ' 保留標籤（結構化證據不足）
            If ((global_001a = (-1))) Then  ' @0x1546
                GoTo Label_1566  ' 保留標籤：user_goto_or_exit_unknown
            End If
        Next local_006a  ' @0x155a
        Label_1566:  ' 保留標籤（結構化證據不足）
        If ((global_0058 = 0)) Then  ' @0x1566；Exit kind 0x3c（Exit For/Do 依目標推定）
            Exit Do ' kind3c 落點迴圈出口
        End If
        global_003a.method_18()  ' @0x1578
        DoEvents  ' @0x1596
        If ((global_001a = (-1))) Then  ' @0x159a；Exit kind 0x3c（Exit For/Do 依目標推定）
            Exit Do ' kind3c 落點迴圈出口
        End If
    Loop Until (local_007e)  ' @0x15ae；Loop Until 尾條件 kind31 假跳回頭
    Close #local_005a  ' @0x15b8
    global_003a.method_17()  ' @0x15c2；method_17 推定 PrintForm（Tier B 名稱）
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x15e0
    If ((global_0058 = 1)) = False Then GoTo @0x1728  ' 保留標籤：target_mid_stmt；@0x15ee
    var_seg11_00f8 = var_seg11_00f2(local_0088)  ' @0x15fc
    local_00fa = 0  ' @0x160c
    Do
        local_00fa = InStr((local_00fa + 1), var_seg11_00f8, "<<Field")  ' @0x1618
        If ((local_00fa > 0)) Then  ' @0x1644
            local_00fc = Val(Right$(var_seg11_00f8, (Len(var_seg11_00f8) - (local_00fa + 6))))  ' @0x1652
            local_00fe = 1  ' @0x167a
            If ((local_00fc > 9)) Then  ' @0x1682
                local_00fe = 2  ' @0x1692
                If ((local_00fc > 99)) Then  ' @0x169c
                    local_00fe = 3  ' @0x16ae
                End If
            End If
            var_seg11_00f8 = ((Left$(var_seg11_00f8, (local_00fa - 1)) & var_seg11_0074(local_00fc)) & Right$(var_seg11_00f8, (Len(var_seg11_00f8) - (((local_00fa + 7) + local_00fe) + 1))))  ' @0x16c2
        Else
            Exit Do ' kind3c 落點迴圈出口  ' @0x1714；Exit kind 0x3c（Exit For/Do 依目標推定）
        End If
    Loop  ' @0x171e
    GoTo Label_1a0c  ' 保留標籤：branch_semantics_unverified；@0x1724
    If ((global_0058 = 2)) = False Then GoTo Label_19f8  ' 保留標籤：unreachable_part
    var_seg11_00f8 = var_seg11_00f2(local_0088)  ' @0x1736
    local_00fa = 0  ' @0x1746
    Do
        local_00fa = InStr((local_00fa + 1), var_seg11_00f8, "<<")  ' @0x1752
        If ((local_00fa > 0)) Then  ' @0x177a
            local_0100 = InStr((local_00fa + 1), var_seg11_00f8, ">>")  ' @0x1788
            var_seg11_0102 = Mid$(var_seg11_00f8, (local_00fa + 2), (local_0100 - (local_00fa + 2)))  ' @0x17b0
            local_00fc = 0  ' @0x17da
            For local_007a = 1 To global_007c  ' @0x17e2
                If ((var_seg11_0102 = var_seg11_0104(local_007a))) Then  ' @0x17f6
                    local_00fc = local_007a  ' @0x180e
                    GoTo Label_1832  ' 保留標籤：user_goto_or_exit_unknown；@0x1818
                End If
            Next local_007a  ' @0x1826
            Label_1832:  ' 保留標籤（結構化證據不足）
            If ((local_00fc > 0)) Then  ' @0x1832
                local_010a = 1  ' @0x1842
                For local_007a = 1 To (local_00fc - 1)  ' @0x184c
                    local_010a = (local_010a + Asc(var_seg11_010e(local_007a).field_string_1ad4))  ' @0x1864
                Next local_007a  ' @0x1882
                var_seg11_0114 = Space$(var_seg11_0084.field_1a46)  ' @0x1890
                local_0116 = ((var_seg11_0084.field_1a3e + 2) + ((local_0080 - 1) * var_seg11_0084.field_1a46))  ' @0x18a4
                var_seg11_0114 = var_seg11_0116  ' @0x18d4
                var_seg11_0114 = Mid$(var_seg11_0114, local_010a, Asc(var_seg11_010e(local_00fc).field_string_1ad4))  ' @0x18e8
                var_seg11_0114 = RTrim$(var_seg11_0114)  ' @0x190e
                If ((var_seg11_010e(local_00fc).field_string_1ac0 = "D")) Then  ' @0x191c
                    var_seg11_0118 = ((((Mid$(var_seg11_0114, 5, 2) & "/") & Mid$(var_seg11_0114, 7, 2)) & "/") & Left$(var_seg11_0114, 4))  ' @0x193e
                    var_seg11_0114 = var_seg11_0118  ' @0x1988
                End If
                var_seg11_00f8 = ((Left$(var_seg11_00f8, (local_00fa - 1)) & var_seg11_0114) & Right$(var_seg11_00f8, (Len(var_seg11_00f8) - (local_0100 + 1))))  ' @0x199a
            End If
        Else
            Exit Do ' kind3c 落點迴圈出口  ' @0x19e2；Exit kind 0x3c（Exit For/Do 依目標推定）
        End If
    Loop  ' @0x19ec
    GoTo Label_1a0c  ' 保留標籤：user_goto_or_exit_unknown；@0x19f2
    Label_19f8:  ' 保留標籤（結構化證據不足）
    var_seg11_00f8 = var_seg11_00f2(local_0088)  ' @0x19f8
    Label_1a0c:  ' 保留標籤（結構化證據不足）
    global_003a.prop_05 = ctl_20(local_0088).prop_0c  ' @0x1a0c
    global_003a.prop_02 = ctl_20(local_0088).prop_04  ' @0x1a2a
    global_003a.prop_06 = ctl_20(local_0088).prop_0d  ' @0x1a48
    global_003a.prop_07 = ctl_20(local_0088).prop_0e  ' @0x1a66
    global_003a.prop_08 = ctl_20(local_0088).prop_0f  ' @0x1a84
    global_003a.prop_0a = ctl_20(local_0088).prop_11  ' @0x1aa2
    global_003a.prop_0c = (((var_seg11_008c - local_003e) + ctl_20(local_0088).prop_05) + (local_006a * (var_seg11_008e + var_seg11_0090)))  ' @0x1ac0
    global_003a.prop_0d = (((var_seg11_0044 - local_0042) + ctl_20(local_0088).prop_06) + ((local_004e - 1) * (var_seg11_004a + var_seg11_0094)))  ' @0x1b08
    global_003a.prop_02 = ctl_20(local_0088).prop_04  ' @0x1b56
    global_003a.Print var_seg11_00f8  ' @0x1b74
    local_005a  ' partial @0x1b84；錯誤處理鏈 pop（編譯器生成清理）；bare_var_ident，降 partial（第十三輪 E）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    local_0072 = 1  ' @0x1b90
    If ((global_011a = 0)) Then  ' @0x1b98；錯誤處理鏈 pop（編譯器生成清理）
    End If
    For local_011c = 1 To 3  ' @0x1ba8
        If ((var_seg11_011e(local_011c) <> "")) Then  ' @0x1bb8
            For local_007a = 1 To global_007c  ' @0x1bd4
                If ((var_seg11_0104(local_007a) = var_seg11_011e(local_011c))) Then  ' @0x1be6
                    If ((UCase$(var_seg11_0124(local_011c)) <> UCase$(var_seg11_0074(local_007a)))) Then  ' @0x1c02
                        local_0072 = 0  ' @0x1c22
                    End If
                End If
            Next local_007a  ' @0x1c32
        End If
    Next local_011c  ' @0x1c42
    local_005a  ' partial @0x1c4e；錯誤處理鏈 pop（編譯器生成清理）；bare_var_ident，降 partial（第十三輪 E）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    local_0072 = 1  ' @0x1c5a
    If ((global_011a = 0)) Then  ' @0x1c62；錯誤處理鏈 pop（編譯器生成清理）
    End If
    var_seg11_0074(current_flag, 200)  ' partial @0x1c72；bare_array_fragment，降 partial（第十三輪 E）；bare 殘留未出現在下句渲染，降 partial（第十二輪 E）
    var_seg11_0114 = Space$(var_seg11_0084.field_1a46)  ' @0x1c82
    local_0116 = ((var_seg11_0084.field_1a3e + 2) + ((local_0068 - 1) * var_seg11_0084.field_1a46))  ' @0x1c94
    var_seg11_0114 = var_seg11_0116  ' @0x1cc2
    local_010a = 1  ' @0x1cd4
    For local_007a = 1 To global_007c  ' @0x1cdc
        var_seg11_0074(local_007a) = RTrim$(Mid$(var_seg11_0114, local_010a, Asc(var_seg11_010e(local_007a).field_string_1ad4)))  ' @0x1cee
        If ((var_seg11_010e(local_007a).field_string_1ac0 = "D")) Then  ' @0x1d1a
            var_seg11_0118 = ((((Mid$(var_seg11_0074(local_007a), 5, 2) & "/") & Mid$(var_seg11_0074(local_007a), 7, 2)) & "/") & Left$(var_seg11_0074(local_007a), 4))  ' @0x1d3a
            var_seg11_0074(local_007a) = var_seg11_0118  ' @0x1d94
        End If
        local_010a = (local_010a + Asc(var_seg11_010e(local_007a).field_string_1ad4))  ' @0x1da8
    Next local_007a  ' @0x1dc4
    For local_011c = 1 To 3  ' @0x1dd0
        If ((var_seg11_011e(local_011c) <> "")) Then  ' @0x1de0
            For local_007a = 1 To global_007c  ' @0x1dfc
                If ((var_seg11_0104(local_007a) = var_seg11_011e(local_011c))) Then  ' @0x1e0e
                    If ((UCase$(var_seg11_0124(local_011c)) <> UCase$(var_seg11_0074(local_007a)))) Then  ' @0x1e2a
                        local_0072 = 0  ' @0x1e4a
                    End If
                End If
            Next local_007a  ' @0x1e5a
        End If
    Next local_011c  ' @0x1e6a
    local_005a  ' partial @0x1e76；錯誤處理鏈 pop（編譯器生成清理）；bare_var_ident，降 partial（第十三輪 E）；bare 殘留至程序尾未消費，降 partial（第十一輪 D）
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

